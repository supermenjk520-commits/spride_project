// 因为在node中无法直接使用XMLHttpRequest对象, 需要自行下载发包的工具(axios)
// npm install axios

var axios= require('axios')


// 定义请求拦截器
axios.interceptors.request.use(function (config) {
    console.log('请求拦截器被执行...')
    config.headers['User-Agent'] = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.131 Safari/537.36'
    return config;
}, function (error) {
    console.log('拦截失败...');
    return Promise.reject(error);
})


// 定义响应拦截器
axios.interceptors.response.use(function (response) {
    // 将response响应对象中的信息打印出来
    console.log('响应拦截器被执行(success)...');
    return response.data;
}, function (error) {
    console.log('响应拦截器被执行(error)...');
    return Promise.reject(error);
})

// 发送请求
axios.get('http://httpbin.org/get').then(response => console.log(response))
