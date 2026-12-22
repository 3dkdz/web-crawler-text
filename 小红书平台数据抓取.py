from DrissionPage import ChromiumPage
import time
import os
import csv
import pyautogui


goal = input('请输入需要搜索的内容：')#确定目标内容

bag = f'{goal}'
if os.path.exists(f'{goal}'):#判断有没有
    pass
else:os .makedirs(f'{goal}')

page = ChromiumPage()#创建一个新浏览器
page.listen.start('https://so.xiaohongshu.com/api/sns/web/v2/search/notes',method='POST')#重点：监听“爹”（要监听的接口，），发现网页有什么变化，搭配下文listen.wait()，搜一个帖子的名字就找得到
page.get(f'https://www.xiaohongshu.com/search_result_ai?keyword={goal}&source=web_explore_feed')#打开小红书要搜的页面，在这之前写好监听，可以获取第一批数据

#在搜索栏中输入没法按按钮，法一：按回车 法二：开头的page.get()填f'https://www.xiaohongshu.com/search_result_ai?keyword={goal}&source=web_explore_feed'直接打开要搜的页面
time.sleep(4)

all_data = []#重点：储存所有数据的空列表

a = 0
for i in range(3):
    page.scroll.to_bottom()# 向下滑动
    time.sleep(1)
    res = page.listen.wait()#重点：变一次，返回一次监听到的（包括第一次，先写滚动，再写监听）
    # print(res.response.body)#重点：用 变量.response.body检验，“变量3.response.body”本身是一个“字典”
    time.sleep(2)

    data = res.response.body#重点：变4=变量3.response.body
    items = data['data']['items']#重点：items是“关于帖子的列表”“关于帖子的列表”“关于帖子的列表”！
    # print(items)
    for item in items:#item是“每一个帖子的字典”“每一个帖子的字典”“每一个帖子的字典”！
# #print(item)
        try:#用try:   except Eception as e:跳过中间报错的广告
            a += 1
            title = item['note_card']['display_title']
            actor = item['note_card']['user']['nickname']
            like_count = item['note_card']['interact_info']['liked_count']
            comment_count = item['note_card']['interact_info']['comment_count']
            collected_count = item['note_card']['interact_info']['collected_count']
            all_data.append([title, actor, like_count, comment_count, collected_count])
            time.sleep(1)
            print(f'已完成第{a}次数据收集')
        except Exception as e:
            print('程序报错了，错误的原因是', e)

with open(f'{goal}/{goal}小红书帖子数据.csv', 'w', newline='', encoding='utf-8') as f:#用类似xlsx的形式储存数据
    writer = csv.writer(f)
    writer.writerow(['标题','作者','点赞数','评论数','收藏数'])#重点：先于数据打出，当标头
    writer.writerows(all_data)#重点，用writerows打出“几组数据”




