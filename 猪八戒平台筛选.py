import csv

from DrissionPage import ChromiumPage
import time
import os

keyword = input('请输入需要搜索的内容：')#确定目标内容

bag = f'{keyword}'
if os.path.exists(f'{keyword}'):#判断有没有
    pass
else:os .makedirs(f'{keyword}')

page = ChromiumPage()
page.get('https://www.zbj.com/')#打开猪八戒网址

page.ele('.j-header-kw').input(keyword)#比较正规的写法
page.ele('.btn-search').click()

newPage = page.latest_tab#切新网页
time.sleep(4)

newPage.ele('xpath://div[@class="tabs"]/a[3]').click()#在“任务”一栏中找委托
time.sleep(4)

p = 0

all_data = []

for i in range(15):
    newPage.scroll.to_bottom()#向下滑动
    time.sleep(2)
    cards = newPage.eles('.card-item-single')  # 拿到所有的“小卡片”，我要里面的数据
    for card in cards:
        # print(card)
        title = card.ele('.task-names').text#拿到小卡片里的“题目”
        # print(title)
        money = card.ele('.total-money').text#拿到小卡片里的“金额”
        core_content = card.ele('.depict-refer').text#拿到小卡片里的“核心目的”
        content = card.ele('.contents-text').text#拿到小卡片里的“内容描述”
        status_time_elements = card.eles('xpath:.//div[@class="mark-text"]//span')
        status_time = [ele.text for ele in status_time_elements]#爬下来状态，因为是否完成的class不一样，所以用xpath
        # print(status_time)
        url = card.ele('xpath:./a/@href')
        all_data.append([title,money,core_content,content,status_time,url])
        print(f'已经爬取{p+1}条数据')
        p += 1
    newPage.ele('.el-icon-arrow-right').click()

page.quit()


with open(f'{keyword}.csv', 'w', newline='' ,encoding='utf-8') as f:
    cf = csv.writer(f)
    cf.writerow(['标题','金额','核心内容','内容描述','状态','链接'])
    cf.writerows(all_data)


































