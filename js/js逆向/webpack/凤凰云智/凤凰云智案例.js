window = global
require('./凤凰云智-mod')

function r(e) {
    return e && e.__esModule ? e : {
        default: e
    }
}

var a = r(window.loader(954746))
var o = r(window.loader(624362))
var i = r(window.loader(896378))
var l = r(window.loader(949284));


const s = {
    daily: o.default,
    zlg_daily: o.default,
    pre: i.default,
    zlg_pre: i.default,
    prod: l.default,
    zlg_prod: l.default
}
a.default.setMaxDigits(130);
const u = new a.default.RSAKeyPair("10001", "",s["prod"]);
console.log(a.default.encryptedString(u, encodeURIComponent("123")));
