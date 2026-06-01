var express = require('express');

var app = express();
app.get('/user', function (req, res) {
    console.log(req.query);
    res.send('hello world');
})


app.listen(8000, function () {
    console.log('服务器已经启动，8000端口监听中...');
})