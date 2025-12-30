// document.addEventListener("DOMContentLoaded", function() {
//     const addEmpBtn = document.getElementById("addEmpBtn");
//     const empForm = document.getElementById("empForm");

//     addEmpBtn.addEventListener("click", function(e) {
//         e.preventDefault();

//         const newEmp = {
//             name: document.getElementById("empName").value,
//             email: document.getElementById("empEmail").value,
//             salary: document.getElementById("empSal").value
//         };

//         console.log("New Employee:", newEmp);

//         // Optional: store in localStorage
//         let allEmps = JSON.parse(localStorage.getItem("emps")) || [];
//         allEmps.push(newEmp);
//         localStorage.setItem("emps", JSON.stringify(allEmps));

//         empForm.reset();
//         alert("Employee added successfully!");
//     });
// });
