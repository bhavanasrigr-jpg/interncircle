<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>My To-Do List</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: #eef1f8;
    min-height: 100vh;
    padding: 30px 15px;
}

.container {
    max-width: 550px;
    width: 100%;
    margin: 50px auto;
    background: white;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 5px 20px rgba(0,0,0,0.1);
}

h1 {
    text-align: center;
    color: #344b85;
    margin-bottom: 10px;
}

.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 25px;
}

.input-box {
    display: flex;
    gap: 10px;
}

input[type="text"] {
    flex: 1;
    min-width: 0;
    padding: 13px;
    border: 1px solid #ccc;
    border-radius: 7px;
    font-size: 16px;
}

button {
    padding: 12px 17px;
    border: none;
    border-radius: 7px;
    cursor: pointer;
    color: white;
    background: #344b85;
    font-size: 14px;
}

button:hover {
    opacity: 0.85;
}

#taskList {
    list-style: none;
    margin-top: 25px;
}

.task {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 13px;
    margin-bottom: 10px;
    background: #f1f3f9;
    border-radius: 7px;
}

.task span {
    flex: 1;
    overflow-wrap: anywhere;
}

.task input {
    width: 18px;
    height: 18px;
    cursor: pointer;
}

.completed {
    text-decoration: line-through;
    color: gray;
}

.delete {
    background: #e74c3c;
}

#message {
    margin-top: 15px;
    text-align: center;
    color: #344b85;
}

.stats {
    margin-top: 20px;
    padding: 12px;
    background: #eef1f8;
    border-radius: 7px;
    text-align: center;
    color: #344b85;
}

.clear-btn {
    display: block;
    margin: 15px auto 0;
    background: #555;
}

@media(max-width: 450px) {
    .container {
        padding: 20px;
    }

    .input-box {
        flex-direction: column;
    }

    .input-box button {
        width: 100%;
    }
}
</style>
</head>

<body>

<div class="container">

    <h1>My To-Do List 📝</h1>

    <p class="subtitle">Organize your day and complete your tasks!</p>

    <div class="input-box">

        <input
            type="text"
            id="taskInput"
            placeholder="Enter your task..."
            maxlength="120"
        >

        <button id="addBtn">Add Task +</button>

    </div>

    <p id="message" aria-live="polite"></p>

    <ul id="taskList"></ul>

    <div class="stats">
        <p id="taskCount">Total Tasks: 0</p>
        <p id="completedCount">Completed: 0</p>
    </div>

    <button class="clear-btn" id="clearBtn">
        Clear Completed Tasks
    </button>

</div>

<script>

// Get HTML elements
const taskInput = document.getElementById("taskInput");
const addBtn = document.getElementById("addBtn");
const taskList = document.getElementById("taskList");
const message = document.getElementById("message");
const taskCount = document.getElementById("taskCount");
const completedCount = document.getElementById("completedCount");
const clearBtn = document.getElementById("clearBtn");

// Load tasks from LocalStorage
let tasks = [];

try {
    const savedTasks = JSON.parse(
        localStorage.getItem("myTasks") || "[]"
    );

    if (Array.isArray(savedTasks)) {
        tasks = savedTasks.filter(task =>
            task &&
            typeof task.text === "string" &&
            typeof task.completed === "boolean"
        );
    }
} catch (error) {
    message.textContent = "Could not load saved tasks.";
}

// Save tasks in LocalStorage
function saveTasks() {
    try {
        localStorage.setItem(
            "myTasks",
            JSON.stringify(tasks)
        );
        return true;
    } catch (error) {
        message.textContent = "Unable to save tasks.";
        return false;
    }
}

// Display tasks
function displayTasks() {

    taskList.innerHTML = "";

    tasks.forEach(function(task, index) {

        // Create list item
        const li = document.createElement("li");
        li.className = "task";

        // Create checkbox
        const checkbox = document.createElement("input");
        checkbox.type = "checkbox";
        checkbox.checked = task.completed;

        // Create task text
        const span = document.createElement("span");
        span.textContent = task.text;

        if (task.completed) {
            span.classList.add("completed");
        }

        // Checkbox event
        checkbox.addEventListener("change", function() {

            tasks[index].completed = checkbox.checked;

            saveTasks();
            displayTasks();

        });

        // Create delete button
        const deleteBtn = document.createElement("button");
        deleteBtn.textContent = "Delete";
        deleteBtn.className = "delete";

        // Delete event
        deleteBtn.addEventListener("click", function() {

            tasks.splice(index, 1);

            saveTasks();
            displayTasks();

            message.textContent = "Task deleted successfully!";

        });

        // Add elements to list
        li.appendChild(checkbox);
        li.appendChild(span);
        li.appendChild(deleteBtn);

        taskList.appendChild(li);

    });

    // Update task count
    const completed = tasks.filter(task => task.completed).length;

    taskCount.textContent = "Total Tasks: " + tasks.length;

    completedCount.textContent = "Completed: " + completed;

}

// Add new task
function addTask() {

    const text = taskInput.value.trim();

    if (text === "") {

        message.textContent = "Please enter a task!";

        return;
    }

    if (tasks.length >= 500) {
        message.textContent = "Task limit reached.";
        return;
    }

    // Add task to array
    tasks.push({
        text: text,
        completed: false
    });

    // Save and display
    saveTasks();
    displayTasks();

    taskInput.value = "";

    message.textContent = "Task added successfully!";

    taskInput.focus();

}

// Add button click event
addBtn.addEventListener("click", addTask);

// Enter key event
taskInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {

        addTask();

    }

});

// Clear completed tasks
clearBtn.addEventListener("click", function() {

    tasks = tasks.filter(task => !task.completed);

    saveTasks();
    displayTasks();

    message.textContent = "Completed tasks cleared!";

});

// Display saved tasks when page loads
displayTasks();

</script>

</body>
</html>
