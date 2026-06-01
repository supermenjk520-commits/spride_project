let _constructor = constructor
Function.prototype.constructor = function(){
    if(arguments[0] === 'debugger'){
        return null
    }
    return _constructor(arguments[0])
}