import requests

data = {
    'username': 'admin',
    'password': '123'
}

res = requests.post('http://127.0.0.1:8080',data=data)
print(res.text)