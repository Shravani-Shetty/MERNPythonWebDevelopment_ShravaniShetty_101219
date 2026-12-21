
console.log("DOM Operations");

// Q3: getElementById()

let heading = document.getElementById("mainHeading");

console.log("Q3 Main Heading:", heading);


// Q4: getElementsByClassName()

let courses = document.getElementsByClassName("course");

console.log("Q4 Course Rows:", courses);


// Q5: getElementsByTagName()

let rows = document.getElementsByTagName("tr");

console.log("Q5 All Table Rows:", rows);


// Q6: querySelector()

let main = document.querySelector("#mainHeading");

let firstCourse = document.querySelector(".course");

let table = document.querySelector("table");

console.log("Q6 Main Heading:", main);

console.log("Q6 First Course Row:", firstCourse);

console.log("Q6 Course Table:", table);


// Q7: innerText

heading.innerText = "Sunbeam Academic Management System";


// Q8: innerHTML

let subheading = document.getElementById("subHeading");

subheading.innerHTML = "<b>Available Courses at Sunbeam Infotech</b>";
