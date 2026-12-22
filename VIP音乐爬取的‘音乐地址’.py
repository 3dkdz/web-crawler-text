import requests
from lxml import etree
import json
import time

cuiurl = 'https://www.gequbao.com/music/111338'

cuiheaders = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36 Edg/152.0.0.0'
}

every_resp = requests.get(url=cuiurl, headers=cuiheaders)

first_data = every_resp.text
# print(every_resp.text)
second_data = first_data.split('play_id\\u0022:\\u0022')[1]
# print(second_data)
last_data = second_data.split('\\u0022,\\u0022mp3_title\\u0022:\\u0022')[0]
# print(last_data)
play_data ={
    'id': last_data
}

new_url = 'https://www.gequbao.com/member/common-play-url'

first_data_music = requests.post(url=new_url,data=play_data,headers=cuiheaders)

second_data_music = json.loads(first_data_music.text)

print(second_data_music)

music_data = second_data_music['data']['url']

print(music_data)

