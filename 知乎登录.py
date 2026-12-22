import time
import os
from DrissionPage import ChromiumPage
from chaojiying import Chaojiying_Client
from DrissionPage.common import Actions

page = ChromiumPage()
page.get('https://www.zhihu.com')
time.sleep(3)

page.ele('.SignFlow-tab').click()#点击密码登录
page.ele('.SignFlow-accountInput Input-wrapper QZcfWkCJoarhIYxlM_sG').input('15191586958')#账号
time.sleep(2)
page.ele('.Input-wrapper QZcfWkCJoarhIYxlM_sG').input('Cdk20080223')#密码
page.ele('.Button SignFlow-submitButton FEfUrdfMIKpQDJDqkjte Button--primary Button--blue epMJl0lFQuYbC7jrwr_o JmYzaky7MEPMFcJDLNMG').click()#点登录

yz_img = page.ele('.yidun_bg-img')#选中背景图,在有src的一行中寻找
yz_img.save(name='yz_img.png',rename=False)#保存背景图，不改名

hk = page.ele('.yidun_jigsaw')#滑块
chaojiying = Chaojiying_Client('20261003wghtfb2q','Cdk20080223',96001)#调用超级鹰
with open('yz_img.png','rb') as f:
    result = chaojiying.PostPic(f.read(),9901)#读取到里面的滑块坐标'c':'149,113'
    # print(result)
    blank_x = result['pic_str'].split(',')[0]#把横坐标切出来保存

#只需要传入对应的滑块，和缺口的x坐标，就可以直接使用老登的函数了
def drag_slider(drag_ele, blank_distance):
    # offset_x 为微调值，用于补偿识别误差
    # 三目运算符，如果缺口的x小于150的话, 微调值为10，否则，微调值为8
    offset_x = 10 if blank_distance < 150 else 8
    axis_x = blank_distance - offset_x
    print(f'计算得出的实际滑动距离: {axis_x}')

    # 模拟鼠标拖动滑块完成验证
    page.wait(3)  # 等待验证码加载完成
    ac = Actions(page)
    drag_ele.hover()  # 鼠标悬停在滑块上
    ac.hold(drag_ele)  # 按下鼠标
    ac.move(axis_x, 0)  # 水平移动计算出的距离(只需要横向移动)
    ac.release(drag_ele)  # 松开鼠标

try:
    drag_slider(hk,int(blank_x))
    #判断有没有登录成功
    page.ele('.Avatar AppHeader-profileAvatar css-d9tvwx',timeout=3).click()
except:
    print('出错了')




