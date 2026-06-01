var axios = require('axios')

// 请求拦截器
axios.interceptors.request.use(function (config) {
    config.headers['User-Agent'] = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.131 Safari/537.36'
    return config;
})


// 响应拦截器
axios.interceptors.response.use(function (response) {
    return response.data;
})

// 辅助函数
function toFormData(obj) {
    const params = new URLSearchParams();
    for (const key in obj) {
        params.append(key, obj[key]);
    }
    return params;
}

// 发送post请求
var data = {
    'column': 'szse_latest',
    'pageNum': '2',
    'pageSize': '30',
    'sortName': '',
    'sortType': '',
    'clusterFlag': 'true',
}

axios.post('http://www.cninfo.com.cn/new/disclosure', toFormData(data)).then(result => console.log('最终数据:', JSON.stringify(result)))




