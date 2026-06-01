B.a = function (A, g, I, B, Q, C) {
    try {
        var E = L(A, w.__wbindgen_export_0, w.__wbindgen_export_1)
            , D = h
            , i = L(g, w.__wbindgen_export_0, w.__wbindgen_export_1)
            , o = h
            , Y = L(I, w.__wbindgen_export_0, w.__wbindgen_export_1)
            , N = h
            , J = L(B, w.__wbindgen_export_0, w.__wbindgen_export_1)
            , k = h
            , K = L(Q, w.__wbindgen_export_0, w.__wbindgen_export_1)
            , y = h;
        return G(w.a(E, D, i, o, Y, N, J, k, K, y, function (A) {
            if (1 == H)
                throw new Error("out of js stack");
            return M[--H] = A,
                H
        }(C)))
    } finally {
        M[H++] = void 0
    }
}