!(function (attr) {
    function inner_func() {
        console.log(attr)
    }

    inner_func();

})([function () { console.log(1) }, function () { console.log(2) }])