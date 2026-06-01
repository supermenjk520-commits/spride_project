function async_test(){
    return new Promise(function(resolve,reject){
        let n = '这是回调函数的返回结果...'
        resolve(n)
    })
}

async function get_async_test(){
    let result = await async_test()
    return result
}

get_async_test().then((result) => {
    console.log(result)
})