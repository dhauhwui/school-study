import requests
from bs4 import BeautifulSoup
import os
import time
name_cun="tupian"
if not os.path.exists(name_cun):
    os.makedirs(name_cun)
headers = {
'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36 Edg/129.0.0.0'
}#这要改


for i in range(0,51,25):#这里要改一下（0，251，25）
    url = f'https://movie.douban.com/top250?start={i}&filter='
    r = requests.get(url,headers=headers)

    # 解析页面
    soup = BeautifulSoup(r.text,'html.parser')
    print(soup)
    # 找到电影条目
    items= soup.find_all('div',class_='item')
    #print(items)
    time.sleep(0.4)  # 暂停0.4秒

# 遍历每个电影条目获取海报图片链接并下载
    for item in items:
        img_tag = item.find('img')
        if img_tag:
            img_url = img_tag['src']
            img_name = img_url.split('/')[-1]  # 从链接中获取图片文件名
            print(img_url)
        # 下载图片
            img_response = requests.get(img_url)
            cunfang=os.path.join(name_cun,img_name)
            with open(cunfang, 'wb') as f:
                f.write(img_response.content)
                time.sleep(0.2)  # 暂停0.2秒