// function promise_test(){
//     let promise = new Promise(function(resolve,reject){
//         let falg = false
//         if(falg){
//             resolve('回调函数执行成功！')  //必须调用这个方法，promise的状态才能被修改
//         }else{
//             reject('回调函数执行失败..')
//         }
//     })
//     return promise
// }
// //
// let promise_obj = promise_test()
// //   成功执行 then   失败执行 catch
// promise_obj.then(function(res){
//     console.log(res)
// }).catch(function(err){
//     console.log(err)
// })

// promise 延迟函数

function promise_daly(){
    let promise = new Promise(function(resolve,reject){
        console.log('promise 函数开始执行...')
        //定时器执行一次
        setTimeout(function(){
            console.log('执行2秒后结束'),2000
        })
    })
    return promise
}

console.log('开始执行promise_daly 函数')
promise_daly().then(res => console.log(res))
console.log('开始执行promise_daly 函数执行结束...')