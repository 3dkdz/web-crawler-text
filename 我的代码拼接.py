import requests
from lxml import etree
import json
import time
import random

from 列表作业 import result

cuiurl = 'https://www.gequbao.com/s/%E5%91%A8%E6%9D%B0%E4%BC%A6'

cuiheaders = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36 Edg/152.0.0.0'
}

all_resp = requests.get(url=cuiurl, headers=cuiheaders)

all_tree = etree.HTML(all_resp.content)

list_resp = all_tree.xpath('//a[@class="hover-zoom d-block text-decoration-none"]')

for a in list_resp:
    new_url = a.xpath('./@href')[0]
    every_url = 'https://www.gequbao.com' + new_url
    # print(every_url)
    every_title = a.xpath('./@title')[0]
    # print(every_title)
    print(f'开始下载{every_title}...')

    every_resp = requests.get(url=every_url, headers=cuiheaders)

    first_data = every_resp.text
    # print(every_resp.text)
    second_data = first_data.split('play_id\\u0022:\\u0022')[1]
    # print(second_data)
    last_data = second_data.split('\\u0022,\\u0022mp3_title\\u0022:\\u0022')[0]
    # print(last_data)    #用于检验的代码
    play_data = {
        'id': last_data
    }

    new_url = 'https://www.gequbao.com/member/common-play-url'

    first_data_music = requests.post(url=new_url, data=play_data, headers=cuiheaders)

    seconddata_music = json.loads(first_data_music.text)

    music_data = seconddata_music['data']['url']

    result = requests.get(url=music_data, headers=cuiheaders)

    with open(f'周杰伦歌曲/{every_title}.mp3', 'wb') as f:
        f.write(result.content)
        print(f'歌曲{every_title}下载成功')
    a = random.randint(3,6)
    time.sleep(a)


