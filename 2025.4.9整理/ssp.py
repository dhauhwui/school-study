import requests #导入网页获取库
from bs4 import BeautifulSoup #导入网页解析库
import pandas as pd
import openpyxl #插入爬虫所需的库
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36 Edg/129.0.0.0'
} #访问网站个人身份证
# for i in range(10): #网络访问循环1-10页
url = f'https://gubatopic.eastmoney.com/'
r = requests.get(url, headers=headers)
soup = BeautifulSoup(r.text, 'html.parser')
post_list = soup.find_all('li', class_='clearfix')
print(post_list)
s1 = []
s2 = []
s3 = []
s4 = []
s5 = []
for post in post_list: #以text文本样式采集
    r1 = post.find('h2', class_='fl topic_title').text  # 标题
    print(r1)