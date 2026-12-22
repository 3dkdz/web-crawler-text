import pandas as pd
from 数据分析服务 import ai_fenxi_and_report

df = pd.read_csv('各综合类院校历年数据采集.csv',encoding='utf_8_sig')#读取列表
school = df.groupby('学校')
for i in school:
    print(i[0])

name = input('你想去的学校：')#你想去的学校

majors = school.get_group(name)['专业名称'].tolist()#想去的学校专业这一列变成list列表，方便循环
for major in majors:
    print(major)#列出所有专业

newname = input('输入你的专业名称：')

#以下要算学校数据平均值
schooldata = school.get_group(name)#拿到学校数据
majordata = schooldata[schooldata['专业名称']==newname]#拿到与学生专业一样的数据专列
average_score = majordata['总分'].mean()
print(f'{name}的{newname}历年平均分数线：{average_score:.1f}分')
fenshu = float(input('请您输入您的预估分数:'))

jieguo = ai_fenxi_and_report(name,newname,fenshu)
