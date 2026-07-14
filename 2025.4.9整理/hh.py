import requests
from bs4 import BeautifulSoup
import os
import time
#创建存放图片的文件夹
if not os.path.exists("tupian"):
    os.makedirs("tupian")
headers = {
'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36 Edg/129.0.0.0'
}
#访问循环1-10页
for i in range(0,26,25):#这里要改一下（0，251，25）
    url = f'https://movie.douban.com/top250?start={i}&filter='
    r = requests.get(url,headers=headers)

    # 解析页面
    soup = BeautifulSoup(r.text,'html.parser')
    # 找到电影条目
    items= soup.find_all('div',class_='item')#这里可能错了，ip被封了查不到
    print(items)
    time.sleep(0.4)  # 暂停0.4秒

    for item in soup:#获取下载链接
             img_url = item['src']
             img_name = img_url.split('/')[-1]

            # 下载图片保存
            img_response = requests.get(img_url)
            with open("tupian",img_name,'wb') as f:
                    f.write(img_response.content)
                    time.sleep(0.2)#暂停0.2秒

