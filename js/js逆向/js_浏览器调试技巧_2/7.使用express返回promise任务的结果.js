var express = require('express');

function promise_task() {
    return new Promise(function (resolve, reject) {
        resolve('这是模拟解密之后的明文数据...')
    })
}


var app = express();

app.get('/', function (req, res) {
    promise_task().then(function (result) {
        res.send(result);
    })
})


app.listen(8000, function() {
    console.log('服务器已经启动，8000端口监听中...');
})