const crypto_js = require("crypto-js");

function l(e) {
    for (var n = [], t = Array.of("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"), a = 0; a < e; a++) {
        var c = Math.floor(10 * Math.random());
        n[a] = t[c]
    }
    return n.join("")
}

function md5_encode(text){
    return crypto_js.MD5(text).toString()
}
function s() {
    return parseInt((new Date).getTime() / 1e3)
}
const headers = {};
const n = l(10)
const t = s()

const o = "0/56f5cff3cad14853a44782c2c689ab2a"
const i = "13ade1de1eff43ffb821735f352a4148";

headers["x-user"] = o
headers["x-nonce"] = n
headers["x-date"] = t
function get_headers(page){
    const data = {"pageNo":page,"pageSize":12,"condition":{"nodeId":436}}
    const a = md5_encode(JSON.stringify(data)).toString()
    const c = "".concat("POST", "\n").concat("/v1/web/api/content/list?domainId=12", "\nx-user:").concat(o, "\nx-nonce:").concat(n, "\nx-date:").concat(t, "\nContent-Md5:").concat(a, "\n");
    headers["Content-Md5"] = a
    headers["x-signature"] = crypto_js.HmacSHA1(c, i).toString().toUpperCase();
    return headers
}


// console.log(get_headers(1))