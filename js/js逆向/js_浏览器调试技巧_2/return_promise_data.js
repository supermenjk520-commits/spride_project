function promise_task() {
    return new Promise(function (resolve, reject) {
        resolve('这是模拟解密之后的明文数据...')
    })
}


promise_task().then(res => console.log(res));