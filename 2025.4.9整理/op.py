import requests
from lxml import etree
import pandas as pd
url = 'https://gubatopic.eastmoney.com/'
headers = {'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0',
           'referer':
               'https: // gubatopic.eastmoney.com /',
'cookie':
'qgqp_b_id=83869ac89666962ff9b3c24024d1c1f7; HAList=ty-1-000001-%u4E0A%u8BC1%u6307%u6570; isRecommendArr=; st_si=14227252810637; st_pvi=33684938112673; st_sp=2024-09-23%2009%3A53%3A31; st_inirUrl=https%3A%2F%2Fcn.bing.com%2F; st_sn=1; st_psi=20241207205251194-119114100242-0153583015; st_asi=delete'


           }
requests = requests.get(url,headers=headers)
html = requests.text

do = etree.HTML(html)

# x = do.xpath('//li[@class="clearfix"]/div/div/h2/a/text()')#标题
# print(x)
print(html)
# //li[@class="clearfix"]/div/div/h2/a/text()
