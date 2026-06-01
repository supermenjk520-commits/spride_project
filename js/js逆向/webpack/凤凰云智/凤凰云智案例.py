import requests
import json


headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "content-type": "application/json;charset=UTF-8",
    "gray-lease-code": "null",
    "gray-user-id": "null",
    "origin": "https://lark.yuekeyun.com",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://lark.yuekeyun.com/",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "cross-site",
    "sec-fetch-storage-access": "active",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36"
}
cookies = {
    "cbc": "T2gABNMa1m7csZmhVPDCcO55Liy8bfmzhS_lquy7JsADw0seS1DvDfy5MTYrfJpjtQc="
}
url = "https://lark-acl.alibaba.com/idp/loginAccountAndPwd"
params = {
    "access_token": ""
}
data = {
    "loginId": "admin@admin.com",
    "password": "614c1148c2845825b0b379891d35e399374f5491dd141f624d1d041d0de30e06f1ed5b85290de59a8de889bcfaa81bb9126387b9eaa22e01b7935a202c509270988ba879cecdb1686fd3043a2d841c97a355d3b38165cbe6c6008fa7cffafbfd7f1e38fd289366a73e6fac2614e7cd6f9ff21ae8bca77edd7bb9df26a767d7d8",
    "captchaVerifyParam": "eyJjZXJ0aWZ5SWQiOiJCdEZFNU1FSWNCIiwic2NlbmVJZCI6IjFmejIyNHNlIiwiaXNTaWduIjp0cnVlLCJzZWN1cml0eVRva2VuIjoiNm9PbzdlNzJuQTYxdVZMaVpWS2lMUWJUbldrMTNaOWZxSDY1WXAwcTlVVTI5dDRZRXM2MVM4eDlPTVRBa1BnQndMQ0NmRGR2QWRlMjczcXlGNko3Y0s4L0F4T1lJTnhhTDJIVG9zTW9YWkt2WUwveExuVWxOMklPcWsyYTl5MWgifQ==",
    "sceneId": "1fz224se"
}
data = json.dumps(data, separators=(',', ':'))
response = requests.post(url, headers=headers, cookies=cookies, params=params, data=data)

print(response.text)
print(response)