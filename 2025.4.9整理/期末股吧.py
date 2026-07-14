import requests
from bs4 import BeautifulSoup
import pandas as pd

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

url = "https://gubatopic.eastmoney.com/"
response = requests.get(url, headers=headers)
response.encoding = 'utf-8'
html_content = response.text

soup = BeautifulSoup(html_content, 'html.parser')
articles = soup.find_all('div', class_='article-item')

data = []
for article in articles:
    title = article.find('a', class_='title').text.strip()
    brief = article.find('p', class_='brief').text.strip()
    discussion_count = article.find('span', class_='num').text.strip()
    view_count = article.find('span', class_='num').find_next('span', class_='num').text.strip()
    link = article.find('a', class_='title')['href']
    data.append([title, brief, discussion_count, view_count, link])

df = pd.DataFrame(data, columns=['标题', '内容简介', '讨论数', '浏览量', '链接'])
df.to_excel('guba_data.xlsx', index=False)