var express = require('express');


// 创建一个express应用
var app = express();

// 定义api接口
app.get('/user', function (req, res) {
    res.send('这是后端解密的数据');
})


app.listen(8000, function() {
    console.log('服务器已经启动，8000端口监听中...');
})
