// 导包
const axios = require('axios')

// 设置请求头
const header = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90'
}

//请求地址
const url = 'http://www.cninfo.com.cn/new/disclosure'

// 辅助函数：将对象转为 URLSearchParams
function toFormData(obj) {
    const params = new URLSearchParams()
    for (const key in obj) {
        params.append(key, obj[key])
    }
    return params
}
// 请求参数
const data = {
    "column": "szse_latest",
    "pageNum": "2",
    "pageSize": "30",
    "sortName": "",
    "sortType": "",
    "clusterFlag": "true"
}

axios.post(url, toFormData(data), {headers: header})
    .then(response => {
        console.log(JSON.stringify(response.data, null, 4))
    }).catch(error => {
        console.error('Error:', error)
    });