<!DOCTYPE html>
<html>
<head>
<title>School Admin Dashboard</title>
<style>
body{
  font-family: Arial;
}
section{
  display:none;
  padding:20px;
}
.active{
  display:block;
}
button{
  padding:8px 15px;
  margin:5px;
}
nav button{
  background:#0a3d62;
  color:white;
  border:none;
  border-radius:5px;
}
</style>
</head>

<body>

<!-- 🔐 ADMIN LOGIN -->
<section id="login" class="active">
  <h2>🔐 Admin Login</h2>
  <input type="text" id="user" placeholder="Username"><br><br>
  <input type="password" id="pass" placeholder="Password"><br><br>
  <button onclick="login()">Login</button>
</section>

<!-- 📊 DASHBOARD -->
<section id="dashboard">
  <h2>📊 Admin Dashboard</h2>

  <nav>
    <button onclick="show('about')">About</button>
    <button onclick="show('admission')">Admission</button>
    <button onclick="show('result')">Result</button>
    <button onclick="show('marksheet')">Marksheet</button>
    <button onclick="show('notice')">Notice</button>
    <button onclick="show('contact')">Contact</button>
    <button onclick="logout()">Logout</button>
  </nav>

  <p>Welcome Admin 👋</p>
</section>

<!-- ABOUT -->
<section id="about">
  <h2>ℹ️ About School</h2>
  <p>This is a private school website.</p>
  <button onclick="show('dashboard')">⬅ Back</button>
</section>

<!-- ADMISSION -->
<section id="admission">
  <h2>📝 Admission Form</h2>
  Name: <input type="text"><br><br>
  Class: <input type="text"><br><br>
  <button>Submit</button><br><br>
  <button onclick="show('dashboard')">⬅ Back</button>
</section>

<!-- RESULT -->
<section id="result">
  <h2>📘 Student Result</h2>
  Roll No: <input type="text" id="roll"><br><br>
  <button onclick="checkResult()">Check</button>

  <p id="output"></p>

  <button onclick="show('dashboard')">⬅ Back</button>
</section>

<!-- MARKSHEET -->
<section id="marksheet">
  <h2>📄 Marksheet</h2>
  <p>Download student marksheet here.</p>
  <button onclick="show('dashboard')">⬅ Back</button>
</section>

<!-- NOTICE -->
<section id="notice">
  <h2>📢 Notice Board</h2>
  <ul>
    <li>School reopens Monday</li>
    <li>Exam starts next month</li>
  </ul>
  <button onclick="show('dashboard')">⬅ Back</button>
</section>

<!-- CONTACT -->
<section id="contact">
  <h2>📞 Contact</h2>
  <p>Phone: 9876543210</p>
  <p>Email: school@gmail.com</p>
  <button onclick="show('dashboard')">⬅ Back</button>
</section>

<script>
// LOGIN
function login(){
  let u = document.getElementById("user").value;
  let p = document.getElementById("pass").value;

  if(u==="mohan" && p==="1234"){
    show("dashboard");
  }else{
    alert("❌ गलत Username या Password");
  }
}

// SHOW SECTION
function show(id){
  let sections = document.querySelectorAll("section");
  sections.forEach(s => s.classList.remove("active"));
  document.getElementById(id).classList.add("active");
}

// LOGOUT
function logout(){
  show("login");
}

// RESULT CHECK (DEMO)
function checkResult(){
  let roll = document.getElementById("roll").value;
  if(roll=="101"){
    document.getElementById("output").innerText =
      "Rohit | Class 10 | PASS | Total 225";
  }else{
    document.getElementById("output").innerText =
      "Result not found";
  }
}
</script>

</body>
</html>
