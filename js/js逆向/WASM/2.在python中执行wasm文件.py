import pywasm  # pip install pywasm==1.0.8


vm = pywasm.load("./Wasm.wasm")
sign = vm.exec('encrypt', [20, 13011111111])
print(sign)