// 在执行文件指令之前需要先读取指令
var fs = require('fs')  // node内置的包

// 读取文件中的指令
var wasm_code = fs.readFileSync('Wasm.wasm')


// 执行wasm指令
/*
* instantiate: 将wasm文件内容传入
* instantiateStreaming: 将响应对象response传入(这种使用方式在前端基本基于fetch完成的)
* */
WebAssembly.instantiate(wasm_code).then(res => {
    var instance = res.instance;
    var exports_func = instance.exports;
    // console.log(exports_func);
    console.log(exports_func.encrypt(20, 13011111111));
})


