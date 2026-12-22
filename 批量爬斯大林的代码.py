import requests
import re
from moviepy import VideoFileClip
import os
plan_url_list = [

'https://www.bilibili.com/video/BV1ikGw6vEZr?spm_id_from=333.788.videopod.sections&vd_source=ff15f726f105ce4bdf949c8b37c50b70'

]


#https://www.bilibili.com/video/BV1CbwKzyEY9?spm_id_from=333.788.videopod.sections&vd_source=ff15f726f105ce4bdf949c8b37c50b70

a = 2

for plan_url in plan_url_list:
    cuiheaders = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 Edg/153.0.0.0",
        "referer": "https://www.bilibili.com/",
        "cookie" : 'buvid4=5606AE3C-8018-9A4B-5A25-6687688E30C154880-024012110-nACDFscWg26IYiTAHJuYP9sxGyS6UDkWYS4Q8Kxd5oa0SpOmRwdqUUxynZqZmA97; DedeUserID=1665782590; DedeUserID__ckMd5=84819e0df535fc5c; theme-tip-show=SHOWED; LIVE_BUVID=AUTO6117714159559102; _uuid=95F54C10D-7DE1-EED2-C87F-CADC10965FC5491251infoc; buvid3=F6B6F0FA-4170-8BF2-7205-4B6F4523F04B03912infoc; b_nut=1781150703; rpdid=0zbfAI3lKO|kihGeLlM|1pa|3w1WxwJ1; PVID=1; buvid_fp=ff7484925c9dd7b584dc14694969cdd3; theme-switch-show=SHOWED; user_site=CN; default_sites=%5B%22CN%22%2C%22OVERSEAS%22%5D; hit-dyn-v2=1; home_feed_column=5; CURRENT_QUALITY=80; browser_resolution=1699-935; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3OTcyNTQ1NTMsImlhdCI6MTc5Njk5NTI5MywicGx0IjotMX0.PmX-Pbcfl2BVSGoiAS4cdpR-ZokwFNDQOQw3GoXBfxc; bili_ticket_expires=1797254493; SESSDATA=1a5ca500%2C1812722143%2C6e851%2Ac2CjDF3CJryHjRGFW-ecBZyCHjqVV5ahk-yo0SDR6JxfISol3FznNFWN95vKBasczpxQwSVkZsU2JqRHJqeUJaVy1hTUxNQ0tEN29mdXBIQ0hlNkhUUGxqM05uSUszSXJCSm5FWmZoQlZoYnlhT19FT0pramV3dWdud1NPWTZiN1VoVXlCZnpKRWhRIIEC; bili_jct=18c8ceb846ef91d81da716a141899ed1; sid=5flh9oei; bsource=search_bing; bmg_af_switch=1; bmg_src_def_domain=i2.hdslb.com; bmg_af_sc={"none":{"on":1,"def":"i2.hdslb.com"},"sgp":{"on":1,"def":"i2-sgp.hdslb.com"}}; DATE=1790259098648; assva6=U2FsdGVkX19PCPARuWmZ28P/YVc1HZevwLAgtgIyWrw=; assva5=U2FsdGVkX1+fPTEhsfymD0DzhbhpdKnjp/TsXa69URyjNQadHGXGpezHJ8fMB4i6mfl58WLv7188nTNfPjSeMw==; crystal=U2FsdGVkX1+lA2B2NpGseN7dGLRsnLEOPBUF34yqm7STQai5MBvJMlEc99a3XzKSB8OGVHmWLFTHWSptJBWawozy0F0hP2D5yOgwkgyS0R4/UhaXKKYw4IyCbLAJkdbbwoxhflkolGs8q9It+aruVE+bdsS5mrtWrCZ/PDH66jCkYy6kifro40ICPLEKxL2DVpcmOV/ptB9edpufpDwsGVJaYguTtVF5x1AT6qMnTH19x0y3urh4lzILsDaGk6G1K3C6sjkg1AQ2h+2X6vi2YrbNEyZkPcZmDsGofNHOjlr5QueQ6hD1Su+oWdSwewyF9As3hCH+tppfeH9nXRbX2JGo/MnVmDHuXw/R9NJE3Xxb8ZHaldUBgQ/kDsrdRozKWe24CQqsWxBH5e4tyU87JAL2IzbNjmDLqo7DT0Z5f8WATw8ayH/oZ3fv1DPtJkHeOWejad/dPrKGiFf2UnsVTxriMBJw1bg1BZasfx78Y4o=; vmce9xdq=U2FsdGVkX1826NcMPZWifZ83wJD1tu47/8mY73OCxqJ7pcb3w6BKL6ieE3HXRi4/ArZRPGemgW6Xt/DOwczs6nfHkFHx8GErECkBpnyTT8DShs/pW/CHSzEutXYQUIp+0fcPWvmIQh4lnLEqE+Tv2m/0dgEXL16d0rfK2/aOpga70uz26rzfzMFkzlKBoNQ+plDtjNOs6cFFGvnZ8qA7NlPWwH90j4akRx2zy+4MTZGxZtIHY9ITQuGHAuwOi96fdG4Gg23YRsuHSmKODUUVZQ==; bp_t_offset_1665782590=1281632113870766080; CURRENT_FNVAL=4048; umcr9xle=U2FsdGVkX19mJnumkbez0HBMOwWaWMyXQl45tWow7zk2iXeZ7CMLsXiut3PDMC2V; cmci9xde=U2FsdGVkX18r9B0GtIXih2Bkob+WwhwqAZqk2ka+qu7xhPGkoED6hSlLi3bfcVFFAMn+AYwEl7egqcFIW+sNlA==; pmck9xge=U2FsdGVkX18vX9ySXX1MTfe2r2/OzhOziu3qssZC2IU=; b_lsid=610A5FD1_1A273F99BBD'

    }
    frist_resp = requests.get(url=plan_url, headers=cuiheaders)

    # print(frist_resp.text)#检验是否爬拍下来

    rule = r'"baseUrl":"(.+?)"'#正则，把一定格式的字符串拿出。其中，(.+?)代指不明确有多少个字符
    result = re.findall(rule, frist_resp.text)
    # print(result)
    # for son_result in result:p
    #     print(son_result)

    videourl = result[0]
    # 音频地址
    audiourl = result[-1]

    # 有了地址 下载就可以了
    videofile = requests.get(url=videourl, headers=cuiheaders)
    with open('国家政策分哪些等级？普通人如何看懂政策？video.mp4', 'wb') as f:
        print('正在下载视频文件......')
        f.write(videofile.content)

    # 有了地址 下载就可以了
    audiofile = requests.get(url=audiourl, headers=cuiheaders)
    with open('国家政策分哪些等级？普通人如何看懂政策？audio.mp3', 'wb') as f:
        print('正在下载音频文件......')
        f.write(audiofile.content)
    print('音、视频已经下载完毕，正在合并...')
    video = VideoFileClip(f'国家政策分哪些等级？普通人如何看懂政策？video.mp4')
    rea_video = video.write_videofile('国家政策分哪些等级？普通人如何看懂政策？.mp4', audio='国家政策分哪些等级？普通人如何看懂政策？audio.mp3')
    print('视频合并完成，保存到对应文件夹...')

    print('视频下载完成')
    a += 1


