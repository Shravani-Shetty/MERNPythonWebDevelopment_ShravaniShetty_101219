//1
console.log("\n Question 1\n \n")
const student = {
    studentId: 101,
    fullName: "Asiya Tamboli",
    email: "asiya@gmail.com",
    course: "B.Tech CSE",
    marks: [85, 90, 88, 92]
};

console.log("Original object:");
console.log(student);

const json = JSON.stringify(student);

console.log("JSON String:");
console.log(json);

const JavaScript = JSON.parse(json);

console.log("\n JavaScript Object:");
console.log(JavaScript);


//2
console.log("\n \n Question 2\n \n ")

let students = ["Asiya","Shravani","Prachi","Sufiya"]
console.log("original array students: ")
console.log(students)

students.push("Geet")
console.log("after adding one student:")
console.log(students)

students.shift() //remove first element
console.log("after removing first student:")
console.log(students)

let total= students.length
console.log("total number of elements in arrat students:")
console.log(total)

let last = students.pop()
console.log("last element of the array students:")
console.log(last)


//3
console.log("\n \n Question 3\n \n ")

let marks = [35, 67, 82, 49, 90, 58]

let passedMarks = marks.filter(mark => mark >= 50)
console.log("Passed Marks:", passedMarks)

let percentageMarks = marks.map(mark => `${mark}%`)
console.log("Percentage Format:", percentageMarks)

let Above85 = marks.some(mark => mark > 85)
console.log("Any student scored above 85:", Above85)
