import requests
from bs4 import BeautifulSoup
import os
import time
#创建存放图片的文件夹
if not os.path.exists("tupian"):
    os.makedirs("tupian")

#访问循环1-10页
for i in range(0,251,25):
    url = f'https://movie.douban.com/top250?start={i}&filter='
    r = requests.get(url)
    # 解析页面
    soup = BeautifulSoup(r.text,'html.parser')
    # 找到电影条目
    post_list = soup.find_all('img',class_='pic')
    time.sleep(2)  # 暂停2秒

    # for index,ppp in enumerate(post_list):
    #     img_url=ppp['src']
    # # for item in post_list:#获取下载链接
    # #     img_tag = item.find('img')
    # #     if img_tag:
    # #         img_url = img_tag['src']
    # #         img_name = img_url.split('/')[-1]
    #
    #         # 下载图片保存
    #         img_response = requests.get(img_url)
    #         with open(os.path.join("tupian",img_url),'wb') as f:
    #             f.write(img_response.content)
    #             time.sleep(0.2)#暂停0.2秒