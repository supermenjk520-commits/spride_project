const crypto_js = require("crypto-js");

const default_ = {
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
        var o = t[i].charCodeAt() % default_.n;
        n += default_.codes[o]
    }
    return n
}
function SHA512_encode(text,key){
    return crypto_js.HmacSHA512(text,key).toString()
}
function get_key() {
    var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : {}
      , t = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase()
      , n = JSON.stringify(e).toLowerCase();
    return SHA512_encode(t + n, o_default(t)).toLowerCase().substr(8, 20)
}
function get_value(){
    var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : {}
      , t = arguments.length > 2 && void 0 !== arguments[2] ? arguments[2] : ""
      , n = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase()
      , i = JSON.stringify(e).toLowerCase();
    return SHA512_encode(n + "pathString" + i + t,o_default(n))

}

// function _default() {
//     var list = ["w", "i", "n", "d", "o", "w", ".", "t", "i", "d"];
//     return eval(list.join(""))
// }
const t = "/api/search/searchmulti"
const headers_info ={}
function get_headers_info(page){
    const data ={
    "searchKey": "小米",
    "pageIndex": page,
    "pageSize": 20
}
    key = get_key(t, data)
    value = get_value(t, data,'af1ca57e59ded88be887027319ddd75a');
    // value = get_value(t, data);
    headers_info["key"] = key
    headers_info["value"] = value
    return headers_info
}

console.log(get_headers_info(1))
