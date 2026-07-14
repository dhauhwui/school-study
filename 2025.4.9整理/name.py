import requests #导入网页获取库
from bs4 import BeautifulSoup #导入网页解析库
import pandas as pd
import openpyxl #插入爬虫所需的库
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36 Edg/129.0.0.0'
} #访问网站个人身份证
for i in range(10): #网络访问循环1-10页
    url = f'https://gubatopic.eastmoney.com/'
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, 'html.parser')
    post_list = soup.find_all('li', class_='clearfix')
    s1 = []
    s2 = []
    s3 = []
    s4 = []
    s5 = []
    for post in post_list: #以text文本样式采集
        r1 = post.find('h2', class_='fl topic_title').text  # 标题
        r2 = post.find('span', class_='l2 a2').text  # 评论
        r3 = post.find('span', class_='l3 a3').text  #
        r4 = post.find('span', class_='l4 a4').text
        r5 = post.find('span', class_='l5 a5').text
        s1.append(r1)
        s2.append(r2)
        s3.append(r3)
        s4.append(r4)
        s5.append(r5)
    # 数据存储
    df = pd.DataFrame()
    df['阅读'] = s1
    df['评论'] = s2
    df['标题'] = s3
    df['作者'] = s4
    df['时间'] = s5
    df.to_excel(f'第{i}页数据.xlsx')


import requests #导入网页获取库
from bs4 import BeautifulSoup #导入网页解析库
import pandas as pd
import openpyxl #插入爬虫所需的库
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36 Edg/129.0.0.0'
} #访问网站个人身份证
for i in range(10): #网络访问循环1-10页
    url = f'https://guba.eastmoney.com/o/list,zssh000001_{i}.html'
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, 'html.parser')
    post_list = soup.find_all('div', class_='articleh')
    s1 = []
    s2 = []
    s3 = []
    s4 = []
    s5 = []
    for post in post_list: #以text文本样式采集
        r1 = post.find('span', class_='l1 a1').text  # 阅读
        r2 = post.find('span', class_='l2 a2').text  # 评论
        r3 = post.find('span', class_='l3 a3').text
        r4 = post.find('span', class_='l4 a4').text
        r5 = post.find('span', class_='l5 a5').text
        s1.append(r1)
        s2.append(r2)
        s3.append(r3)
        s4.append(r4)
        s5.append(r5)
    # 数据存储
    df = pd.DataFrame()
    df['阅读'] = s1
    df['评论'] = s2
    df['标题'] = s3
    df['作者'] = s4
    df['时间'] = s5
    df.to_excel(f'第{i}页数据.xlsx')


