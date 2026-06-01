// 首先需要知道webpack的核心作用是调用前端的各个功能模块

// webpack的基本结构（结构有两种: 数组结构 / 对象结构）

/*
* !(function (形参){加载器})([模块1, 模块2])
*
* !(function (形参){加载器})({"1": 模块1, "2": 模块2})
* */


/*
!(function (e) {
    var t = {};  // 缓存模块
    // 模块加载器
    function n(r) {

        if (t[r]) {
            return t[r].exports;  // 判断对象t中是否存在t[r]值, 如果存在则导出
        }

        // 将第一次执行的模块载入到缓存池中
        var o = t[r] = {
            i: r,
            l: false,
            exports: {}
        };

        e[r].call(o.exports, o, o.exports, n);
        o.l = true;
        return o.exports;
    }

    // 调用加载器
    n(1);
})([
    function () {
        console.log('模块1');
    },
    function () {
        console.log('模块2');
    }
])*/


/*!(function (func_list){
    function inner_func(index) {
        func_list[index].call()
    }

    inner_func(1)

})([
    function () {
        console.log('模块1');
    },
    function () {
        console.log('模块2');
    }
])*/


/*!(function (func_object){
    function inner_func(key) {
        func_object[key].call()
    }

    inner_func('2')

})({
    '1': function () {
        console.log('模块1');
    },
    '2': function () {
        console.log('模块2');
    }
})*/
