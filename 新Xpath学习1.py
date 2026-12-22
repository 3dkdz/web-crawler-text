from lxml import etree

import requests

url1 = 'https://www.gov.cn/yaowen/liebiao/202608/content_7078996.htm'

headers1 = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0"
}
#1以上为爬取准备
response = requests.get(url = url1, headers= headers1)

tree = etree.HTML(response.text)#解析HTML

# if response.status_code == 200:
#     print(response.status_code)
#2以上为爬取过程与解析

tupian = tree.xpath('//div[@class="trs_editor_view TRS_UEDITOR trs_paper_default trs_web"]//img/@src')
print(tupian)

a = 0
for tupianed in tupian:
    a += 1
    # 去掉开头的 ./
    img_suffix = tupianed.lstrip('./')
    zanshi = 'http://www.gov.cn/yaowen/liebiao/202608/'+img_suffix
    response2 = requests.get(url = zanshi, headers= headers1)
    print(response.status_code)
    with open(f'保存图片测试/图片{a}.png','wb') as f:#易错：1漏写.png 2漏写wb 3图片应用content
        f.write(response2.content)
#3以上为筛选与保存，易错：网址不对：务必看清图片或是其他的网址，爬完先检验








    # with open(f'保存图片测试/{a}.png', 'wb') as f:
    #     f.write(resp.content)



