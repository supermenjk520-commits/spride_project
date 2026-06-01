var express = require('express');

var app = express();

app.use(express.json())
app.use(express.urlencoded({extend: true}))


app.post('/user', function (req, res) {
    console.log(req.body);
    res.send('hello world');
})

app.listen(8000, function() {
    console.log('服务器已经启动，8000端口监听中...');
})
