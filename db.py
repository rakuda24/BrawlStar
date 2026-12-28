import sqlite3

brawl=sqlite3.connect("brawl.db")

brawl.execute("""
create table if not exists matches (
    match_id text primary key,
    battle_time text,
    map_id integer
)
""")
brawl.execute("""
create table if not exists picks (
    match_id text,
    brawler_id integer,
    team integer,
    won integer
)
""")

brawl.commit()
brawl.close()