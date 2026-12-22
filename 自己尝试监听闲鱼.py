from DrissionPage import ChromiumPage
import csv,time
import random
import jsonpath

a = input('请输入要搜索的内容：')

page = ChromiumPage()
page.listen.start('https://h5api.m.goofish.com/h5/mtop.taobao.idlemtopsearch.pc.search/1.0/',method="POST")#监听
page.get(f'https://www.goofish.com/search?q={a}&spm=a21ybx.search.searchInput.0')#开网址
time.sleep(3)

page.scroll.to_bottom()#下滑
time.sleep(random.randint(1,3))
res = page.listen.wait()#拿到数据

resdata = res.response.body#真实数据
# print(resdata)#检验，找到“价格('soldPrice')，地点("area")，标题("title")”

exContents = jsonpath.jsonpath(resdata,'$..exContent')#上面三个都在这个列表里
# print(exContents)

all_data = []#准备保存用的空列表

b = 0
for exContent in exContents:
    time.sleep(random.randint(1, 3))
    try:#可能会报错，加个try防止干扰
        b += 1
        area = exContent['area']
        price = exContent['detailParams']['soldPrice']
        title = exContent['detailParams']['title']

        all_data.append([area,price,title])#写入数据
        print (f'已写入{b}条数据')
    except Exception as e:
        print(e)

with open(f'{a}数据汇总.csv','w',newline='',encoding='utf-8') as f:
    cf = csv.writer(f)
    cf.writerow(['地区','价格','标题'])
    cf.writerows(all_data)















