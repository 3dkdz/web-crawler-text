import requests
from lxml import etree
import json
import time

cuiurl = 'https://www.gequbao.com/s/mili'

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
    every_resp = requests.get(url=every_url, headers=cuiheaders)
    every_tree = etree.HTML(every_resp.content)



