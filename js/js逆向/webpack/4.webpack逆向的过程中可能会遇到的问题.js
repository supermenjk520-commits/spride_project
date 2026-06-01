!(function (func_object){
    function inner_func(key) {
        console.log('调用模块key:', key)
        func_object[key].call()
    }

    // inner_func('3')  // 初始化操作
    window.abc = inner_func
})({
    '1': function () {
        console.log('密码加/解密');
    },
    '2': function () {
        console.log('环境检测');
    },
    '3': function () {
        if (location === undefined) {
            console.log('node环境');
        } else {
            console.log('浏览器环境');
        }
    }
})


// 1. 如何在自执行函数外部调用加载器函数 (全局挂载)
// 2. 加载器初始化的问题 (找到初始化调用位置直接注释)
// 3. 如果调用的模块未加载如何解决 (设置模块打印日志)