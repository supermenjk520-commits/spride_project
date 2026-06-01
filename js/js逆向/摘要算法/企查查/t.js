var crypto_js = require('crypto-js')


function get_hmac(text, key) {
    // var text = '柏汌'
    // var key = '12345'
    // toString 把数据转换成字符串
    return crypto_js.HmacSHA512(text, key);
}

function a_default(e, t) {
    return get_hmac(e, t).toString()
};


var a_a = {
    "n": 20,
    "codes": {
        "0": "W",
        "1": "l",
        "2": "k",
        "3": "B",
        "4": "Q",
        "5": "g",
        "6": "f",
        "7": "i",
        "8": "i",
        "9": "r",
        "10": "v",
        "11": "6",
        "12": "A",
        "13": "K",
        "14": "N",
        "15": "k",
        "16": "4",
        "17": "L",
        "18": "1",
        "19": "8"
    }
}


function o_default() {
    for (var e = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase(), t = e + e, n = "", i = 0; i < t.length; ++i) {
        var o = t[i].charCodeAt() % a_a.n;
        n += a_a.codes[o]
    }
    return n
}


function get_data() {
    var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : {}
        , t = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase()
        , n = JSON.stringify(e).toLowerCase();
    return a_default(t + n, o_default(t)).toLowerCase().substr(8, 20)
}


function r_default() {
    var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : {}
        , t = arguments.length > 2 && void 0 !== arguments[2] ? arguments[2] : ""
        , n = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase()
        , i = JSON.stringify(e).toLowerCase();
    return a_default(n + "pathString" + i + t, o_default(n))
}

function get_hader(page) {
    var data = {
        "searchKey": "小米",
        "pageIndex": page,
        "pageSize": 20
    }
    var t = "/api/search/searchmulti"

    var i = get_data(t, data)
// console.log(i)
    var u = r_default(t, data, 'af1ca57e59ded88be887027319ddd75a');
    headers = {}
    headers['key'] = i
    headers['val'] = u
    return headers
}
console.log(get_hader(1))


