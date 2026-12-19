console.log("\n Question 1\n")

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

// Print values and data types
console.log(numberValue, typeof numberValue)
console.log(stringValue, typeof stringValue)
console.log(booleanValue, typeof booleanValue)
console.log(undefinedValue, typeof undefinedValue)
console.log(nullValue, typeof nullValue)
console.log(objectValue, typeof objectValue)
console.log(arrayValue, typeof arrayValue)


console.log("\n Question 2\n")
let num1 = 20
let num2 = 10
console.log("Addition:", num1 + num2)
console.log("Subtraction:", num1 - num2)
console.log("Multiplication:", num1 * num2)
console.log("Division:", num1 / num2)
console.log("Modulus:", num1 % num2)


console.log("\n Question 3 \n")
let fullName = "Asiya Tamboli"
console.log("Full Name:", fullName)
console.log("Length:", fullName.length)
console.log("Uppercase:", fullName.toUpperCase())
console.log("Lowercase:", fullName.toLowerCase())
console.log("First Character:", fullName.charAt(0))


console.log("\n Question 4 \n")
function greet() {
    console.log("Hello, Welcome to JavaScript!")
}
greet()


console.log("\n Question 5 \n")
function add(a, b) {
    return a + b
}

let result = add(10, 20)
console.log("Addition:", result)


console.log("\n Question 6 \n")
function isEven(num) {
    if (num % 2 == 0) {
        return true
    } else {
        return false
    }
}
console.log(isEven(10))
console.log(isEven(7))


console.log("\n Question 7 \n")
function square(num) {
    return num * num
}
console.log(square(5))


console.log("\n Question 8 \n")
function calculateArea(radius = 1) {
    return Math.PI * radius * radius
}

console.log("Area:", calculateArea(5))
console.log("Default Area:", calculateArea())