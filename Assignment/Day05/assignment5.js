
let numberValue = 100
let stringValue = "Hello JavaScript"
let booleanValue = true
let undefinedValue
let nullValue = null
let objectValue = {
    name: "Asiya",
    age: 21
};
let arrayValue = [10, 20, 30, 40];


console.log(numberValue, typeof numberValue)
console.log(stringValue, typeof stringValue)
console.log(booleanValue, typeof booleanValue)
console.log(undefinedValue, typeof undefinedValue)
console.log(nullValue, typeof nullValue)
console.log(objectValue, typeof objectValue)
console.log(arrayValue, typeof arrayValue)


let num1 = 20
let num2 = 10
console.log("Addition:", num1 + num2)
console.log("Subtraction:", num1 - num2)
console.log("Multiplication:", num1 * num2)
console.log("Division:", num1 / num2)
console.log("Modulus:", num1 % num2)


let fullName = "Asiya Tamboli"
console.log("Full Name:", fullName)
console.log("Length:", fullName.length)
console.log("Uppercase:", fullName.toUpperCase())
console.log("Lowercase:", fullName.toLowerCase())
console.log("First Character:", fullName.charAt(0))



function greet() {
    console.log("Hello, Welcome to JavaScript!")
}
greet()



function add(a, b) {
    return a + b
}

let result = add(10, 20)
console.log("Addition:", result)



function isEven(num) {
    if (num % 2 == 0) {
        return true
    } else {
        return false
    }
}
console.log(isEven(10))
console.log(isEven(7))



function square(num) {
    return num * num
}
console.log(square(5))



function calculateArea(radius = 1) {
    return Math.PI * radius * radius
}

console.log("Area:", calculateArea(5))
console.log("Default Area:", calculateArea())