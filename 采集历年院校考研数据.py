import pandas
import requests
import time
import random
import pandas as pd
from DrissionPage import ChromiumPage

url = 'https://api.kaoyan.cn/goapi/apikycx/pc'
headers = {
    "user_agent":'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36 Edg/155.0.0.0',
    "referer":'https://www.kaoyan.cn/'
}

all_data=[]

for i in range(1,4):
    data = {'page': i,
            'size': 20,
            'province_id': "",
            'type': "5000",
            'feature': "",
            'school_name': "",
            'uri': "v1/school/lists"
             }
    school = requests.post(url, headers=headers, json=data)
    # print(school)
    realschool = school.json()
    # print(school)
    datalist = realschool['data']["list"]#拿取全部学校的列表
    # print(datalist)
    for one in datalist:#先看一个学校
        id = one["school_id"]
        thename = one["school_name"]
        print(id,thename)
        for year in range(2022,2027):#看历年分数线
            newurl = 'https://api.kaoyan.cn/pc/school/schoolScore'
            newheaders = {"user_agent":'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36 Edg/155.0.0.0',
                    "referer":'https://www.kaoyan.cn/'
            }
            newdata = {
                'school_id': id,
                'year': year,
                'degree_type': ""
            }
            all_new_data = requests.post(newurl, headers=newheaders, json=newdata)
            new_data = all_new_data.json()
            all = new_data["data"]
            print(f'已得到{year}年数据')

            for x in all:
                datalist = {
                        '年份' : year,
                        '学校' : thename,
                        '院系' : x["depart_name"],#院系
                        '专业名称' : x['name'],#专业名称
                        '政治' : x["politics"],#政治
                        '英语' : x["english"],#英语
                        '专业课1' :x["special_one"],#专业课1
                        '专业课2' :x["special_two"],#专业课2
                        '总分' : x["total"]#总分
                }

                print(datalist)
                all_data.append(datalist)
df = pandas.DataFrame(all_data)
df.to_csv("各综合类院校历年数据采集.csv",index=False)















