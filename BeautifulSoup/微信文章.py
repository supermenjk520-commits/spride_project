import requests
import csv
from bs4 import BeautifulSoup
url = 'https://weixin.sogou.com/weixin?_sug_type_=1&type=2&query=python'

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
req = requests.get(url,headers=headers).text
# print(req)
respon = BeautifulSoup(req,'lxml')
name_str = respon.find_all('div', class_="txt-box")
# print(len(name_str))


    
# 保存到csv
with open('微信文章.csv','a',encoding='utf-8') as f:
    # 创建一个csv对象
    f_csv = csv.DictWriter(f, ['title', 'text'])
    # 写入一行作为标题
    f_csv.writeheader()
    for i in name_str:
        list = {}
        # 返回一个列表
        title = i.select('h3')[0].get_text()
        text = i.select('p')[0].get_text()
        list['title'] = title
        list['text'] = text
        # 写入内容
        f_csv.writerow(list)
