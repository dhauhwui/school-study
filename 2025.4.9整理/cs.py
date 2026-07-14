import requests
from bs4 import BeautifulSoup
import os

#if not os.path.exists("tupian"):
  #  os.makedirs("tupian")
# for i in range(0,26): #访问循环1-10页
url = 'https://gubatopic.eastmoney.com/'
heards ={'user-agent':
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0'

           }
r = requests.get(url,headers=heards)
soup = BeautifulSoup(r.text, 'html.parser')
post_list = soup.find_all('li', class_='clearfix')
print(post_list)