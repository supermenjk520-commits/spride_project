// 测试地址: https://www.91118.com/Passport/Account/Login
/*
!(function () {
    let open = window.XMLHttpRequest.prototype.open;
    window.XMLHttpRequest.prototype.open = function (method, url) {
        if (url.indexOf('LoginPost') !== -1) {
            debugger;
        }
        return open.apply(this, arguments);
    };
})();
*/


/* js调用函数的方式如下 */
/*function run_task() {
    console.log('this指向:', this)
    console.log('run_task...')
}*/

// run_task()
// (0, run_task)();  // 逗号表达式可以改变this的指向
// run_task.call();  // call方法可以改变this的指向
// run_task.apply();  // apply方法可以改变this的指向


/*
window = global
window.name = '顾安'

var stu_info = {
    name: '张三',
    age: 18,
    my_func: function () {
        console.log('this指向:', this)
        console.log(`姓名: ${this.name}`)
    }
};
*/

// stu_info.my_func();
// (0, stu_info.my_func)();  // this指向的是window对象
// stu_info.my_func.call(stu_info);  // call可以指定this指向
// stu_info.my_func.apply(stu_info);


function my_func(a, b, c) {
    console.log(arguments);
    console.log(a, b, c);
}

// my_func.call(null, 1, 2, 3)  // 如果call无需传递this指向则传递null
my_func.apply(null, [1, 2, 3])  // apply只能传递两个参数, 如果调用的函数中存在多个形参, 则第二个参数设置为数组, 将需要传递的参数放入到数组中
