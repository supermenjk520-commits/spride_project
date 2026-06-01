// 自执行函数
// (function(){
//     console.log('这是一个自执行函数1...')
// })()
//
// !function(){
//     console.log('这是一个自执行函数2...')
// }()




//闭包 函数
let inner_fun
(function(){
    function _inner_fun(){
        console.log('这是一个闭包中的内部函数...')
    }
    inner_fun = _inner_fun
})()

inner_fun()

//对象
function student(name,age){
    this.name = name
    this.age = age
    this.info = function(){
        console.log(`姓名:${this.name} 年龄:${this.age}`)
    }
}
//  谁调用info  this就指向谁 !!
let su1 = new student('kk',18)
let su2 = new student('jack',20)
console.log(su1.name)
su1.info()
su2.info()
console.log('-'.repeat(30))

//箭头函数
let my_func = res => console.log(`你好`)

my_func()
let arr = [1,2,3,4]
arr.forEach(res => console.log(res))
