// function test(attr) {
//     console.log('参数:', attr);
// }
//
// test(123);


// 如果一个js文件中存在多个自执行函数 那么需要使用感叹号完成函数之间的分割
/*!(function (attr) {
    console.log('参数:', attr);
})('123')


!(function (attr) {
    console.log('参数:', attr);
})(123)*/


/*
!(function (attr) {
    console.log('参数:', attr);
})([1, 2, 3])*/


/*!(function (attr) {
    console.log('参数:', attr);
    attr[0]();
})([
    function () { console.log('1') },
    function () { console.log('2')},
    function () { console.log('3') }
]);*/

// 将函数中的参数挂载到全局
/*var my_attr;
!(function (attr) {
    console.log('参数:', attr);
    my_attr = attr;
    // attr['2']()
})({
    '1': function () { console.log('1') },
    '2': function () { console.log('2')},
    '3': function () { console.log('3') }
});


my_attr['2']()*/
