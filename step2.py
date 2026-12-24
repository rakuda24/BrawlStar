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
res=requests.get(url, headers=headers, timeout=10)

#中身を取り出す
data=res.json()

#見やすく加工する
#print(json.dumps(data, indent=2, ensure_ascii=False))

#データを取り出す
my_team=None
battle=data["items"][2]
teams = battle["battle"]["teams"]
for team_number, team in enumerate(teams):
    for player in team:
        if player_tag == player["tag"]:
            my_team=team_number
print(my_team)

#マップの名前
map_name=battle["event"]["map"]
print(map_name)

#勝敗
result=battle["battle"]["result"]
print(result)

#勝利したチーム
win=None
if result=="victory":
    win=my_team
elif result=="defeat":
    if my_team==1:
        win=0
    else:
        win=1
print(win)
