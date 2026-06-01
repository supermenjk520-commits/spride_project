var js_encrypt = require("jsencrypt")
var crypto_js = require("crypto-js")

function b(A, e, t) {
    return e in A ? Object.defineProperty(A, e, {
        value: t,
        enumerable: !0,
        configurable: !0,
        writable: !0
    }) : A[e] = t,
    A
}
function v(A, e) {
    var t = Object.keys(A);
    if (Object.getOwnPropertySymbols) {
        var n = Object.getOwnPropertySymbols(A);
        e && (n = n.filter((function(e) {
            return Object.getOwnPropertyDescriptor(A, e).enumerable
        }
        ))),
        t.push.apply(t, n)
    }
    return t
}

function md5_encode(text){
    return crypto_js.MD5(text).toString()
}
function encryptLong(text,A) {
    var e = text.getKey()
    t = (e.n.bitLength() + 7 >> 3) - 11;
    try {
        var n = ""
          , r = "";
        if (A.length > t)
            return n = A.match(/.{1,50}/g),
            n.forEach((function(A) {
                var t = e.encrypt(A);
                r += t
            }
            )),
            w(r);
        var a = e.encrypt(A)
          , s = w(a);
        return s
    } catch (i) {
        return i
}
}

function w(A) {
    var e, t, n = "", r = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", a = "=";
    for (e = 0; e + 3 <= A.length; e += 3)
        t = parseInt(A.substring(e, e + 3), 16),
        n += r.charAt(t >> 6) + r.charAt(63 & t);
    e + 1 == A.length ? (t = parseInt(A.substring(e, e + 1), 16),
    n += r.charAt(t << 2)) : e + 2 == A.length && (t = parseInt(A.substring(e, e + 2), 16),
    n += r.charAt(t >> 2) + r.charAt((3 & t) << 4));
    while ((3 & n.length) > 0)
        n += a;
    return n
}
function m(A) {
    for (var e = 1; e < arguments.length; e++) {
        var t = null != arguments[e] ? arguments[e] : {};
        e % 2 ? v(Object(t), !0).forEach((function(e) {
            b(A, e, t[e])
        }
        )) : Object.getOwnPropertyDescriptors ? Object.defineProperties(A, Object.getOwnPropertyDescriptors(t)) : v(Object(t)).forEach((function(e) {
            Object.defineProperty(A, e, Object.getOwnPropertyDescriptor(t, e))
        }
        ))
    }
    return A
}
function get_data(public_key,page){
    var e = {
    "bz": "01",
    "xxzy": "",
    "fbdw": "",
    "pageIndex": page
    }
    // 密钥
    // "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCT5vPbJGiRsxpZGKIo6TFfGySvIqoGV/nFWD749mvd1On6cTuq0Rg2RK4ee36Nc6lHBW7ARw6gdD0/c62ZMI3T6NvyBpzd7fo5jAYt5zLTEfYh5TV+d1IyEQ8xzBZBbFHEjHmyCqKWbzpzlOmVA5aYM4LQqg+sXJvVw4NEKwfwtQIDAQAB"
    var t = new js_encrypt()
    // console.log(t.__promisify__())
    t.setPublicKey(public_key)
    var a = m(m({}, e), {}, {
        sign: md5_encode(JSON.stringify(e)),
        timeStamp: +new Date
    })
    return encryptLong(t,JSON.stringify(a))
}

// console.log(get_data('MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCT5vPbJGiRsxpZGKIo6TFfGySvIqoGV/nFWD749mvd1On6cTuq0Rg2RK4ee36Nc6lHBW7ARw6gdD0/c62ZMI3T6NvyBpzd7fo5jAYt5zLTEfYh5TV+d1IyEQ8xzBZBbFHEjHmyCqKWbzpzlOmVA5aYM4LQqg+sXJvVw4NEKwfwtQIDAQAB',1));