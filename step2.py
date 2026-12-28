# グローバルIPを調べる
# Invoke-RestMethod https://api.ipify.org

import os
from dotenv import load_dotenv
from urllib.parse import quote
import requests
import json

#env読み取り
load_dotenv(".env")
api_key=os.getenv("BRAWL_API_KEY")
player_tag="#"+os.getenv("PLAYER_TAG")

#URLで使用できる形に直す
encode_tag=quote(player_tag)

#urlに埋め込み
url=f"https://api.brawlstars.com/v1/players/{encode_tag}/battlelog"

#キーを渡すための辞書を作成
headers={"Authorization":"Bearer "+api_key}

#リクエスト
try:
    res=requests.get(url, headers=headers, timeout=10)
except requests.exceptions.RequestException:
    print("通信できません")
    raise SystemExit

#中身を取り出す
data=res.json()

#失敗したら理由を表示して終了
if res.status_code != 200:
    print("取得に失敗:",res.status_code,data["reason"])
    raise SystemExit

#def関数にまとめる   
def parse_battle(battle,player_tag):

    #データを取り出す・勝ったチームを求める
    my_team=None
    teams = battle["battle"]["teams"]
    for team_number, team in enumerate(teams):
        for player in team:
            if player_tag == player["tag"]:
                my_team=team_number

    #マップの名前・番号も取っておく
    map_id=battle["event"]["id"]
    map_name=battle["event"]["map"]

    #勝敗
    result=battle["battle"]["result"]

    #勝利したチーム
    win=None
    if result=="victory":
        win=my_team
    elif result=="defeat":
        if my_team==1:
            win=0
        else:
            win=1

    #データベースに送るためのデータ作成
    picks=[]
    tags=[]
    for team_number, team in enumerate(teams):
        for player in team:
            if team_number == win:
                won=1
            else:
                won=0
            pick={"brawler_id": player["brawler"]["id"],"team": team_number,"won":won}
            picks.append(pick) 
            tags.append(player["tag"])

    #playerのidを用いて試合の識別番号を作る
    #上でtagsにプレイヤーのタグがまとめてあるのでそれを加工する
    tags=sorted(tags)   
    tags_text="_".join(tags)
    match_id=f"{battle['battleTime']}_{tags_text}"

    #辞書にして返す
    parse={
        "match_id":match_id,
        "battle_time":battle["battleTime"],
        "map_id":map_id,
        "picks":picks
    }
    return parse

#送られてきたデータすべてをparse_battleに送る
matches=[]
for match in data["items"]:
    if match["battle"]["type"]=="soloRanked" and match["battle"]["result"] in ["victory","defeat"]:
        result=parse_battle(match,player_tag)
        matches.append(result)
print(len(matches))