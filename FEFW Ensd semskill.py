<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Student Feedback Form</title>
    <style>
        body {
            font-family: Arial;
            margin: 40px;
        }
        form {
            width: 350px;
            padding: 20px;
            border: 1px solid #ccc;
            border-radius: 8px;
        }
        input, select, textarea {
            width: 100%;
            margin-top: 8px;
            margin-bottom: 15px;
            padding: 8px;
        }
        #success {
            color: green;
            font-weight: bold;
        }
    </style>
</head>
<body>

<h2>Student Feedback Form</h2>

<form id="feedbackForm">
    <label>Name:</label>
    <input type="text" id="name">

    <label>Course:</label>
    <input type="text" id="course">

    <label>Rating (1–5):</label>
    <select id="rating">
        <option value="">Select Rating</option>
        <option>1</option>
        <option>2</option>
        <option>3</option>
        <option>4</option>
        <option>5</option>
    </select>

    <label>Comments:</label>
    <textarea id="comments"></textarea>

    <label>Upload File:</label>
    <input type="file" id="fileUpload">

    <button type="submit">Submit</button>
</form>

<p id="success"></p>

<script>
    document.getElementById("feedbackForm").addEventListener("submit", function(event){
        event.preventDefault();

        // Get input values
        let name = document.getElementById("name").value;
        let course = document.getElementById("course").value;
        let rating = document.getElementById("rating").value;
        let comments = document.getElementById("comments").value;
        let file = document.getElementById("fileUpload").files[0];

        // Validation
        if(name === "" || course === "" || rating === "" || comments === ""){
            alert("Please fill all the fields");
            return;
        }

        // Log to console
        console.log("Name:", name);
        console.log("Course:", course);
        console.log("Rating:", rating);
        console.log("Comments:", comments);
        console.log("Uploaded File:", file ? file.name : "No file uploaded");

        // Success message
        document.getElementById("success").innerText = "Feedback submitted successfully!";
    });
</script>

</body>
</html>
