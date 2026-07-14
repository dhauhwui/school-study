from selenium import webdriver
from selenium.webdriver.edge.options import Options#防止游览器关闭
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By#元素定位
import pandas as pd
import time

#打开游览器\
#防止游览器关闭
options = Options()
options.add_experimental_option('detach',True)
driver = webdriver.Edge(options=options)
#发送请求
driver.get('https://gubatopic.eastmoney.com/index.html')

time.sleep(4)

#鼠标点击
#
for i in range(1):
    element = driver.find_element(By.CSS_SELECTOR, "div.loadMore")
    i = element.click()
    time.sleep(2)

for i in range(1):
    yuan = driver.page_source
    article = BeautifulSoup(yuan,'html.parser')

    title = article.find_all('h2', class_="fl topic_title")
    print(title)
    brief = article.find_all('div', class_="item_desc")

    lian = driver.find_elements(By.XPATH, "//h2[@class='fl topic_title']//a")

    view_count = article.find_all('span',class_='red2')
    v = view_count[0:200:2]
    link = article.find_all('div', class_="red2")
    l = link[1:200:2]
    s1 = []
    s2 = []
    s3 = []
    s4 = []
    s5 = []
    for z,x,c,vv,ll in zip(title,brief,lian,v,l):
        lian_l = c.get_attribute("href")

        s1.append(z.text)
        s2.append(x.text)
        s3.append(lian_l)
        s4.append(vv.text)
        s5.append(ll.text)
    df = pd.DataFrame()
    df['标题'] = s1
    df['内容'] = s2
    df['链接'] = s3
    df['评论'] = s4
    df['浏览'] = s5
    df.to_excel('guba_data.xlsx')


