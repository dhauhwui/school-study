from selenium import webdriver
from selenium.webdriver.edge.options import Options#防止游览器关闭
from selenium.webdriver.common.by import By#元素定位
from bs4 import BeautifulSoup
import pandas as pd
import time
from selenium.webdriver.common.action_chains import ActionChains#鼠标
#防止游览器关闭
options = Options()
options.add_experimental_option('detach',True)
#打开游览器
driver = webdriver.Edge(options=options)
#发送请求
driver.get('https://gubatopic.eastmoney.com/index.html')

time.sleep(4)

#鼠标点击
element = driver.find_element(By.CSS_SELECTOR, "div.loadMore")
i = element.click()
for i in range(1):
    element = driver.find_element(By.CSS_SELECTOR, "div.loadMore")
    i = element.click()
    i
    time.sleep(5)

for i in range(1):
    yuan = driver.page_source
    article = BeautifulSoup(yuan,'html.parser')

    title = article.find_all('h2', class_="fl topic_title")

    brief = article.find_all('div', class_="item_desc")
    print(brief)
    lian = driver.find_elements(By.XPATH, "//h2[@class='fl topic_title']//a")

    view_count = article.find_all('span',class_='red2')
    v = view_count[0:200:2]

    l = view_count[1:200:2]
    s1 = []
    s2 = []
    s3 = []
    s4 = []
    s5 = []


    for q,w,e,r,t in zip(title,brief,lian,v,l):
        lian_l = e.get_attribute("href")

        s1.append(q.text)
        s2.append(w.text)
        s3.append(lian_l)
        s4.append(r.text)
        s5.append(t.text)
    df = pd.DataFrame()
    df['标题'] = s1
    df['内容'] = s2
    df['链接'] = s3
    df['评论'] = s4
    df['浏览'] = s5
    df.to_excel('guba_data.xlsx',index=False)



