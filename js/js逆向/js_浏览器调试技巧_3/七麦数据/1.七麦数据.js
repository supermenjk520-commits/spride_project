const R = global

function o_(n) {
    t = "",
    ["66", "72", "6f", "6d", "43", "68", "61", "72", "43", "6f", "64", "65"]["forEach"](function(n) {
        t += R["unescape"]("%u00" + n)
    });
    var t, e = t;
    return R["String"][e](n)
}
function h_(n, t) {
    t = t || u();
    for (var e = (n = n["split"](""))["length"],
             r = t["length"], a = "charCodeAt", i = 0; i < e; i++)
        n[i] = o_(n[i][a](0) ^ t[(i + 10) % r][a](0));
    return n["join"]("")
}
function p_(t) {
    t = R["encodeURIComponent"](t)["replace"](/%([0-9A-F]{2})/g, function(n, t) {
        return o_("0x" + t)
    });
    try {
        return R["btoa"](t)
    } catch (n) {
        return R[W5][K5](t)[U5](Z5)
    }
}

function get_analysis(page){
    a = [
    3,
    "2026-04-19",
    "2026-04-19",
    "2026-04-19",
    "cn",
    "36",
    4,
    page
    ]
    const r = +new R["Date"] - (5347 || 0) - 1661224081041
    a = a["sort"]()["join"](""),
    a = p_(a),
    a = (a += "@#" + "/rank/offline") + ("@#" + r) + ("@#" + 3)
    d = "xyz517cda96efgh";
    return p_(h_(a, d))
}

console.log(get_analysis(1))