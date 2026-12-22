import requests
import re
from moviepy import VideoFileClip
import os
plan_url_list = [



    'https://www.bilibili.com/video/BV1CbwKzyEY9/?spm_id_from=333.788.videopod.sections&vd_source=ff15f726f105ce4bdf949c8b37c50b70'


]

cookie_list = [
    'buvid4=5606AE3C-8018-9A4B-5A25-6687688E30C154880-024012110-nACDFscWg26IYiTAHJuYP9sxGyS6UDkWYS4Q8Kxd5oa0SpOmRwdqUUxynZqZmA97; DedeUserID=1665782590; DedeUserID__ckMd5=84819e0df535fc5c; theme-tip-show=SHOWED; theme-avatar-tip-show=SHOWED; hit-dyn-v2=1; LIVE_BUVID=AUTO6117714159559102; _uuid=95F54C10D-7DE1-EED2-C87F-CADC10965FC5491251infoc; buvid3=F6B6F0FA-4170-8BF2-7205-4B6F4523F04B03912infoc; b_nut=1781150703; rpdid=0zbfAI3lKO|kihGeLlM|1pa|3w1WxwJ1; PVID=1; buvid_fp=ff7484925c9dd7b584dc14694969cdd3; home_feed_column=5; browser_resolution=1699-935; theme-switch-show=SHOWED; CURRENT_QUALITY=80; SESSDATA=8a518d44%2C1804741097%2Cb0bef%2A92CjBmzR6wDrrkV2O8ahn-bamjX_RR74yjhTmvKrLbG6y6IXupqmdumh-G7OWhZSavJzgSVjhBMFppWlVtTzVhT3JrbkJJYWRuUklPaGJnVS1sMGhDa0RFMlg4SXhQVUwxN3FlQ3NzYUFOQUhhMWJtSUtndTZsM0gzOXQwU2otNHdPRzh5d1NYdDVRIIEC; bili_jct=35c38785097e37233abf34645cdc7221; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3ODk0ODU0MTcsImlhdCI6MTc4OTIyNjE1NywicGx0IjotMX0.rygsC8FKDmzdFjw_MNT6KzD8S8BysogOxsKAyh1GuP4; bili_ticket_expires=1789485357; bsource=search_bing; bp_t_offset_1665782590=1247775487971819520; sid=5on4lwf6; CURRENT_FNVAL=4048; b_lsid=51D21DB8_1A09E1D0CDF'

]

referer_list = [
    'https://www.bilibili.com/video/BV1CbwKzyEY9/?spm_id_from=333.788.videopod.sections&vd_source=ff15f726f105ce4bdf949c8b37c50b70'

]

a = 7

for plan_url,cookie,referer in zip(plan_url_list,cookie_list,referer_list):
    cuiheaders = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 Edg/153.0.0.0",
        "referer": referer,
        "cookie": cookie
    }
    frist_resp = requests.get(url=plan_url, headers=cuiheaders)

    # print(frist_resp.text)#检验是否爬拍下来

    rule = r'"baseUrl":"(.+?)"'#正则，把一定格式的字符串拿出。其中，(.+?)代指不明确有多少个字符
    result = re.findall(rule, frist_resp.text)
    # print(result)
    # for son_result in result:
    #     print(son_result)

    videourl = result[0]
    # 音频地址
    audiourl = result[-1]

    # 有了地址 下载就可以了
    videofile = requests.get(url=videourl, headers=cuiheaders)
    with open(f'斯大林传{a}video.mp4', 'wb') as f:
        print('正在下载视频文件......')
        f.write(videofile.content)

    # 有了地址 下载就可以了
    audiofile = requests.get(url=audiourl, headers=cuiheaders)
    with open(f'斯大林传{a}audio.mp3', 'wb') as f:
        print('正在下载音频文件......')
        f.write(audiofile.content)
    print('音、视频已经下载完毕，正在合并...')
    video = VideoFileClip(f'斯大林传{a}video.mp4')
    rea_video = video.write_videofile(f'斯大林传{a}.mp4', audio=f'斯大林传{a}audio.mp3')
    print('视频合并完成，正在清除多余文件，保存到对应文件夹...')


    print('视频下载完成')
    a += 1









