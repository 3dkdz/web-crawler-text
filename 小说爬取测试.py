
import requests
import time
from lxml import etree

url = 'https://www.kepub.net/book/31316'

headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0'
}

resp = requests.get(url=url, headers=headers)

list_one = etree.HTML(resp.text)

# print(list_one)

urls = list_one.xpath('//ul[@class="chapter-list"]/li/a/@href')#urls是一个列表


for url in urls:
    new_url = 'https://www.kepub.net'+url
    # print(new_url)验证是否爬到了小说页面
    new_resp = requests.get(url=new_url, headers=headers)
    #爬到想要的东西
    new_data = etree.HTML(new_resp.text)

    title = new_data.xpath('//span/text()')[0]
    # print(title)①我只要标题，标题就个span，不用管后面那俩style,id②我new_data解析的页面是正文里的，只能爬这个页面顶上的标题
    content = new_data.xpath('//div[@id="content"]/text()')
    # print(content)
    for hang in content:
        with open(f'《飘》/{title}.txt','a',encoding='utf-8') as f:
            f.write(hang+ '\n')
    time.sleep(2)



#总流程：引用requests,etree → 爬网页每份资料的目录 → 解析为HTML（用etree，解析爬到的资料的.text）→ xpath提取每一章的“正文网址” → 循环赋予到变量中，并拼出真正文网址 → 重复爬取它（原本是列表）→ 解析为HTML，用xpath筛选和提取题目和正文 → 因为本质上正文是“一行一行”的列表 → 用“hang”来作变量，接取爬下来的正文（因为HTML已经解析了，我们要里面的文字而不是“还要爬取的”网址，所以直接给变量就行） → 用with open保持，'w'变成'a'，以及hang后有'\n'





