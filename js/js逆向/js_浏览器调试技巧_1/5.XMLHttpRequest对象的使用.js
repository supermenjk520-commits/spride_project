// 1.创建xhr对象
// var xhr = new XMLHttpRequest();

// 2.创建请求对象
// xhr.open()

// 3.发送请求
// xhr.send()

// 4.监听请求状态
/*
xhr.onreadystatechange = function () {
    // 在这个函数执行体中输出响应信息
    console.log(xhr.response);
}
*/


var xhr = new XMLHttpRequest();

xhr.open('post', 'http://www.cninfo.com.cn/new/disclosure', true)

xhr.setRequestHeader('accept', 'application/json;charset=UTF-8')

xhr.send('column=szse_latest&pageNum=2&pageSize=30&sortName=&sortType=&clusterFlag=true')

xhr.onreadystatechange = function () {
    console.log(xhr.response)
}