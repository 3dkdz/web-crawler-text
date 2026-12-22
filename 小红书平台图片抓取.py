from DrissionPage import ChromiumPage
import os, time
import requests

# 1. 创建专门保存图片的文件夹
img_folder = '大蓝书图片'
if not os.path.exists(img_folder):
    os.makedirs(img_folder)

kw = input('请输入您要搜索的小红书内容:')

# 2. 创建浏览器对象并开启监听
page = ChromiumPage()
page.listen.start("https://so.xiaohongshu.com/api/sns/web/v2/search/notes", method='POST')
page.get(f"https://www.xiaohongshu.com/search_result_ai?keyword={kw}&source=web_explore_feed")

time.sleep(3)


# 3. 定义一个专门用于下载图片的函数
def download_image(url, save_path):
    try:
        # 必须带上 Referer，否则小红书图片链接会返回 403 拒绝访问
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Referer': 'https://www.xiaohongshu.com/'
        }
        res = requests.get(url, headers=headers, timeout=10)
        if res.status_code == 200:
            with open(save_path, 'wb') as f:
                f.write(res.content)
            print(f"  成功保存: {save_path}")
        else:
            print(f"  下载失败，状态码: {res.status_code}")
    except Exception as e:
        print(f"  下载出错: {e}")


# 4. 开始滚动页面并抓取图片
for i in range(20):
    print(f'--- 滚动第 {i + 1} 次 ---')
    page.scroll.to_bottom()
    time.sleep(1)  # 等待页面加载和接口返回

    try:
        res = page.listen.wait()  # 拦截接口返回的数据
        result = res.response.body
        items = result['data']['items']  # 拿到帖子列表

        for item in items:
            try:
                # 拿到帖子 id，用来给图片命名，防止重名
                note_id = item['id']

                # 定位到图片列表点或宿舍 WiFi），再启动 AstrBot
                image_list = item['note_card'].get('image_list', [])

                # 遍历这个帖子里的所有图片
                for index, img in enumerate(image_list):

                    # ===== 开始提取图片链接 =====
                    img_url = img.get('url_default')  # 优先取外层默认链接

                    # 如果外层没有，就去深层 info_list 里找（应对你截图里的复杂结构）
                    if not img_url and 'info_list' in img:
                        for info in img['info_list']:
                            if info.get('image_scene') == 'WB_DFT':  # 优先取默认高清图
                                img_url = info.get('url')
                                break
                        if not img_url and len(img['info_list']) > 0:
                            img_url = img['info_list'][0].get('url')  # 实在没有就随便取一个
                    # ============================

                    # 如果成功拿到了链接，就开始下载
                    if img_url:
                        # 给图片命名：帖子id_序号.jpg
                        img_name = f"{note_id}_{index + 1}.jpg"
                        save_path = os.path.join(img_folder, img_name)

                        # 调用下载函数
                        download_image(img_url, save_path)

                        # 礼貌爬取，休息 0.5 秒，防止被封
                        time.sleep(0.5)

            except Exception as e:
                # 单个帖子出错不中断整体程序
                continue

    except Exception as e:
        print(f"获取数据失败: {e}")

print("全部抓取完成！")