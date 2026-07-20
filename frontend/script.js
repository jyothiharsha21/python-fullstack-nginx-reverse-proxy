const API="/api/employees";

async function loadEmployees(){

const response=await fetch(API);

const data=await response.json();

let rows="";

data.forEach(emp=>{

rows+=`
<tr>

<td>${emp.id}</td>

<td>${emp.name}</td>

<td>${emp.email}</td>

</tr>
`;

});

document.getElementById("employees").innerHTML=rows;

}

async function addEmployee(){

const name=document.getElementById("name").value;

const email=document.getElementById("email").value;

await fetch(API,{

method:"POST",

headers:{

"Content-Type":"application/json"

},

body:JSON.stringify({

name:name,

email:email

})

});

loadEmployees();

}

loadEmployees();
