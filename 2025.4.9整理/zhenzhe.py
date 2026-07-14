#正则

import requests
import re
import os
import time

name_cun="douban"
if not os.path.exists(name_cun):
    os.makedirs(name_cun)
headers = {
'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36 Edg/129.0.0.0'
}

for i in range(0,251,25):#这里要改一下（0，251，25）
    url = f'https://movie.douban.com/top250?start={i}&filter='
    r=requests.get(url,headers=headers)
    p=r.text

    link=re.compile('src="(.*?)".*?<div class="info">.*?',re.S)
    links = link.findall(p)
    links=str(links)

    tts = re.compile(r"([^']*)")
    ttts = tts.findall(links)

    ttts=ttts[6:107:4]

    for u in ttts:
        print(u)
        img_name=u.split('/')[-1]
        img_response = requests.get(u)

        time.sleep(0.1)
        cunfang = os.path.join(name_cun,img_name)
        with open(cunfang, 'wb') as f:
            f.write(img_response.content)
            time.sleep(0.1)



