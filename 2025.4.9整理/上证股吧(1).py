import requests
import pandas as pd
import openpyxl

url = 'https://neris.csrc.gov.cn/falvfagui/classifyController/indexData'
headers = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36 Edg/129.0.0.0'
}
big_data = []
for x in range(1, 4):
    data = {
        'pageNo': f'{x}',
        'tab': 1
    }

    r = requests.post(url, data=data, headers=headers)
    #print(r.json())
    json_data = r.json()
    print(json_data.text)
#     page_list = json_data['pageUtil']['pageList']
#     for i in page_list:
#         wen = i['secFutrsLawName']
#         hao = i['fileno']
#         dan = i['lawPubOrgName']
#         shi = i['secFutrsLawVersion']
#         hou_href = i['secFutrsLawId']
#         href = 'https://neris.csrc.gov.cn/falvfagui/rdqsHeader/mainbody?navbarId=2&secFutrsLawId='+hou_href
#         data = [wen, hao, dan, shi, href]
#         big_data.append(data)
# df = pd.DataFrame(big_data, columns=['文件', '文号', '单位', '时间', '链接'])
# df.to_excel('嘻嘻哈哈.xlsx')
