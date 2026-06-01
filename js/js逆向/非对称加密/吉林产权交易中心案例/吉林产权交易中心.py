import requests
import os
import execjs

headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Content-Type": "text/xml;charset=UTF-8",
    "Origin": "https://www.ccprec.com",
    "Pragma": "no-cache",
    "Referer": "https://www.ccprec.com/projectSecPage/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}
url = "https://www.ccprec.com/honsanCloudAct"

path = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(path,'吉林产权交易中心.js'), 'r', encoding='utf-8') as f:
    js_code = f.read()
ctx = execjs.compile(js_code)

for page in range(1,6):
    data = ctx.call('get_payload',page)
    # print(data)
    # data = '004ak9t7ct57r5l0sdws9khcv4g724a6v694s4f7q6f6r617c7l8b5n4h7r666k6667714d6t7m4w559j6w7u6o5x638n7q7q7h7k7z957j7e7l6j6l5k3z5z5s6h4s667n745y569g83829f6k9d6p677v7a3x7q4u5i4l7o7h727z675w6i5k7l7l8j756y9a6w5n8d7x8a6c917p9g89647m83557u4y5q4s787j586b7s4e6m457d8p8h8f65977r6x8u5z6q5m6z6s69535k4s7b3q7o5o7y8b649g6y8y8r6m894a718w6v7a677i6t4679766q6t60667r6k5o4t72648x7p5r6g7a617l5o7c62757o698w856e5t627v3x6c7z696r9a6g9g6i6g7b8o7k816d727u925p7f6p6j6i534k5m5x734s687o7b5l59875y6d7v6g9d6p7b635e4r7a4d5v4t7b7c7v7j5v6p655n6k5j6v5c76905a4d785v6f4y805z86703z676q7a9m4j834r7b977d677h686k5n618u8o6n4k7u6p5i6v666a587t6f694v7d6k8g5p8i6z807y5p7j7h737f4v723z5n804r5c625s8j5g8i9b8586627w9d7q5x668q46957j5o4p907k8n7g907w6u7j628q886h7j7q9b5p7o986k6u9f6r9a6n777d8w7y7u5i5u6h7e627c626j6l5k3z5z5s7y6x7k8z74615n7d6b6d834s835b5h6a5b487h617q679a6w7i8e5d6e7057666e6i5h65795n4a'.encode('unicode_escape')
    response = requests.post(url, headers=headers, data=data)
    # print(response.text)
    result = ctx.call('get_data', response.text)
    print(result)
    # print(response)