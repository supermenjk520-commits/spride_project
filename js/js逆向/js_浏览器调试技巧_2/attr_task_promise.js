function attr_task_promise_func(number_1, number_2) {
    return new Promise(function (resolve, reject) {
        resolve(number_1 + number_2);
    })
}


// 从命令行中获取python传递的实参
var args = process.argv.slice(2)  // 将命令行中的前两个参数去除

var number_1 = parseInt(args[0])
var number_2 = parseInt(args[1])

attr_task_promise_func(number_1, number_2).then(res => console.log(res))
// attr_task_promise_func(number_1, number_2).then(res => console.log(res))
