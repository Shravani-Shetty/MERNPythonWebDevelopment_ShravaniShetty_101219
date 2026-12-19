const students = [
    {
        id: 1,
        name: "Rahul Patil",
        email: "rahul@gmail.com",
        course: "MERN Stack",
        marks: 85,
        city: "Pune",
        isActive: true
    },
    {
        id: 2,
        name: "Priya Sharma",
        email: "priya@gmail.com",
        course: "Java",
        marks: 92,
        city: "Mumbai",
        isActive: true
    },
    {
        id: 3,
        name: "Amit Deshmukh",
        email: "amit@gmail.com",
        course: "Python",
        marks: 68,
        city: "Pune",
        isActive: false
    },
    {
        id: 4,
        name: "Sneha Joshi",
        email: "sneha@gmail.com",
        course: "MERN Stack",
        marks: 75,
        city: "Nashik",
        isActive: true
    },
    {
        id: 5,
        name: "Rohan Shinde",
        email: "rohan@gmail.com",
        course: "Java",
        marks: 55,
        city: "Mumbai",
        isActive: true
    },
    {
        id: 6,
        name: "Neha Pawar",
        email: "neha@gmail.com",
        course: "Python",
        marks: 88,
        city: "Pune",
        isActive: true
    }
]

console.log("Q1. All Student Records")
console.log(students)


console.log("Q2. Student Name, Email and Course")

const studentDetails = students.map(student => {
    return {
        name: student.name,
        email: student.email,
        course: student.course
    }
})

console.log(studentDetails)


console.log("Q3. MERN Stack Students")

const mernStudents = students.filter(student => {
    return student.course === "MERN Stack"
})

console.log(mernStudents)


console.log("Q4. Students Scoring More Than 75")

const highScorers = students.filter(student => {
    return student.marks > 75
})

console.log(highScorers)


console.log("Q5. Find Student with ID 3")

const student = students.find(student => {
    return student.id === 3
})

console.log(student)


console.log("Q6. Students Sorted by Marks in Descending Order")

const sortedStudents = students.sort((a, b) => {
    return b.marks - a.marks
})

console.log(sortedStudents)


console.log("Q7. Student Names in Uppercase")

const upperNames = students.map(student => {
    return student.name.toUpperCase()
})

console.log(upperNames)
