from selenium import webdriver
from selenium.webdriver.edge.options import Options#防止游览器关闭
from selenium.webdriver.common.by import By#元素定位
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
for i in range(5):
    element = driver.find_element(By.CSS_SELECTOR, "div.loadMore")
    i = element.click()
    i
    time.sleep(5)
#标题
biao = driver.find_elements("xpath","//h2[@class='fl topic_title']//a")
#fa = driver.find_element("xpath","//h2//a")

#内容
neirou = driver.find_elements(By.XPATH,"//div[@class='item_desc']")
#链接
lian = driver.find_elements(By.XPATH,"//h2[@class='fl topic_title']//a")
# for a in lian:
#     lian_l=a.get_attribute("href")
#     print(lian_l)
# #评论
ping = driver.find_elements(By.XPATH,"//p[@class='f12 item_view']//span")
pings = ping[0:20:2]
# for d in pings:
#     print(d.text)
# #浏览
lan = driver.find_elements(By.XPATH,"//p[@class='f12 item_view']//span")
lans = lan[1:21:2]


for i in range(1):
    s1 = []
    s2 = []
    s3 = []
    s4 = []
    s5 = []
    for q,w,e,r,t in zip(biao,neirou,lian,pings,lans):
        lian_l = e.get_attribute("href")
        print(q.text,w.text,lian_l,"评论数"+r.text,"浏览"+t.text)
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
    df.to_excel('股吧.xlsx')



