var student_info = {
    name: "张三",
    age: 18
}


var temp = student_info.name;

// defineProperty 需要填入三个参数: 你要监控的对象 你要监控的对象的内置属性/方法 默认的set与get方法
Object.defineProperty(student_info, 'name', {
    set: function (new_name) {
        console.log('name被修改了:', new_name);
        temp = new_name;
        debugger;
        return temp;
    },
    get: function () {
        console.log('name被访问了...');
        return temp;
    }
})

console.log(student_info.name)  // 一旦执行获取操作, 就会触发get方法
student_info.name = '李四'
console.log(student_info.name)
