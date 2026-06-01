// 1.导入express
const express = require('express');

// 2.创建web服务器
const app = express();

// 3.get请求：req是请求对象，res是响应对象
// app.get('/user',function(req,res){
//     //调用express提供的res.send()方法,向客户端发送响应数据JOSN
//     res.send('hello')
// });

//post请求
app.use(express.json)
app.use(express.urlencoded({extended:true}))

app.post('/user',function(req,res){
    console.log(req.body)
    res.send('hello')
})
//4.启动web服务器
app.listen(8080,function(){
    console.log('express server running at http://127.0.0.1:8080')
})