<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>CreateAccount - Form Validation</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #172554, #2563eb);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            background: white;
            width: 100%;
            max-width: 450px;
            padding: 35px;
            border-radius: 18px;
            box-shadow: 0 10px 35px rgba(0,0,0,0.2);
        }

        h1 {
            text-align: center;
            color: #172554;
            margin-bottom: 10px;
        }

        .subtitle {
            text-align: center;
            color: #64748b;
            margin-bottom: 28px;
        }

        .form-group {
            margin-bottom: 20px;
        }

        label {
            display: block;
            font-weight: bold;
            margin-bottom: 8px;
            color: #334155;
        }

        input {
            width: 100%;
            padding: 13px;
            border: 1px solid #cbd5e1;
            border-radius: 8px;
            font-size: 15px;
            outline: none;
        }

        input:focus {
            border-color: #2563eb;
            box-shadow: 0 0 0 3px rgba(37,99,235,0.12);
        }

        input.valid {
            border-color: #16a34a;
        }

        input.invalid {
            border-color: #dc2626;
        }

        .error {
            color: #dc2626;
            font-size: 13px;
            margin-top: 6px;
            display: block;
            min-height: 17px;
        }

        .password-wrapper {
            display: flex;
            gap: 8px;
        }

        .password-wrapper input {
            flex: 1;
        }

        .toggle-button {
            background: #dbeafe;
            border: none;
            padding: 0 12px;
            border-radius: 8px;
            cursor: pointer;
            color: #172554;
        }

        .strength-container {
            margin-top: 10px;
        }

        .strength-bar {
            height: 8px;
            background: #e2e8f0;
            border-radius: 10px;
            overflow: hidden;
        }

        .strength-fill {
            height: 100%;
            width: 0;
            transition: 0.3s;
        }

        .strength-text {
            font-size: 13px;
            margin-top: 7px;
            color: #64748b;
        }

        .submit-button {
            width: 100%;
            padding: 14px;
            border: none;
            border-radius: 8px;
            background: #2563eb;
            color: white;
            font-size: 17px;
            font-weight: bold;
            cursor: pointer;
            margin-top: 10px;
        }

        .submit-button:hover {
            background: #1d4ed8;
        }

        .success-message {
            display: none;
            background: #dcfce7;
            color: #166534;
            padding: 15px;
            border-radius: 8px;
            margin-top: 20px;
            text-align: center;
        }

        @media(max-width: 480px) {
            .container {
                padding: 25px 20px;
            }

            h1 {
                font-size: 25px;
            }
        }
    </style>

</head>

<body>

    <main class="container">

        <h1>✨ Create Account</h1>

        <p class="subtitle">
            Fill in your details to get started.
        </p>

        <form id="signupForm" novalidate>

            <!-- NAME -->

            <div class="form-group">

                <label for="name">Full Name</label>

                <input
                    type="text"
                    id="name"
                    placeholder="Enter your full name"
                    autocomplete="name"
                    aria-describedby="nameError"
                    required
                >

                <span
                    class="error"
                    id="nameError"
                    aria-live="polite">
                </span>

            </div>


            <!-- EMAIL -->

            <div class="form-group">

                <label for="email">Email Address</label>

                <input
                    type="email"
                    id="email"
                    placeholder="example@gmail.com"
                    autocomplete="email"
                    aria-describedby="emailError"
                    required
                >

                <span
                    class="error"
                    id="emailError"
                    aria-live="polite">
                </span>

            </div>


            <!-- PASSWORD -->

            <div class="form-group">

                <label for="password">Password</label>

                <div class="password-wrapper">

                    <input
                        type="password"
                        id="password"
                        placeholder="Create a password"
                        autocomplete="new-password"
                        aria-describedby="passwordError strengthText"
                        required
                    >

                    <button
                        type="button"
                        class="toggle-button"
                        onclick="togglePassword('password', this)">
                        Show
                    </button>

                </div>

                <span
                    class="error"
                    id="passwordError"
                    aria-live="polite">
                </span>

                <div class="strength-container">

                    <div class="strength-bar">

                        <div
                            class="strength-fill"
                            id="strengthFill">
                        </div>

                    </div>

                    <p
                        class="strength-text"
                        id="strengthText"
                        aria-live="polite">
                        Password strength
                    </p>

                </div>

            </div>


            <!-- CONFIRM PASSWORD -->

            <div class="form-group">

                <label for="confirmPassword">
                    Confirm Password
                </label>

                <div class="password-wrapper">

                    <input
                        type="password"
                        id="confirmPassword"
                        placeholder="Confirm your password"
                        autocomplete="new-password"
                        aria-describedby="confirmError"
                        required
                    >

                    <button
                        type="button"
                        class="toggle-button"
                        onclick="togglePassword('confirmPassword', this)">
                        Show
                    </button>

                </div>

                <span
                    class="error"
                    id="confirmError"
                    aria-live="polite">
                </span>

            </div>


            <button type="submit" class="submit-button">
                Create Account
            </button>

        </form>


        <div
            class="success-message"
            id="successMessage"
            role="status">

            🎉 Registration form validated successfully!

        </div>

    </main>


    <script>

        const form =
            document.getElementById("signupForm");

        const nameInput =
            document.getElementById("name");

        const emailInput =
            document.getElementById("email");

        const passwordInput =
            document.getElementById("password");

        const confirmInput =
            document.getElementById("confirmPassword");


        // DISPLAY ERROR MESSAGE

        function showError(input, errorId, message) {

            document.getElementById(errorId)
                .textContent = message;

            input.classList.add("invalid");
            input.classList.remove("valid");

            input.setAttribute("aria-invalid", "true");

        }


        // DISPLAY SUCCESS

        function showSuccess(input, errorId) {

            document.getElementById(errorId)
                .textContent = "";

            input.classList.remove("invalid");
            input.classList.add("valid");

            input.setAttribute("aria-invalid", "false");

        }


        // VALIDATE NAME

        function validateName() {

            const name = nameInput.value.trim();

            if (name === "") {

                showError(
                    nameInput,
                    "nameError",
                    "Name is required."
                );

                return false;

            }

            if (name.length < 3) {

                showError(
                    nameInput,
                    "nameError",
                    "Name must contain at least 3 characters."
                );

                return false;

            }

            if (!/^[\p{L}]+(?:[ '-][\p{L}]+)*$/u.test(name)) {

                showError(
                    nameInput,
                    "nameError",
                    "Please enter a valid name."
                );

                return false;

            }

            showSuccess(nameInput, "nameError");

            return true;

        }


        // VALIDATE EMAIL

        function validateEmail() {

            const email = emailInput.value.trim();

            const emailPattern =
                /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

            if (email === "") {

                showError(
                    emailInput,
                    "emailError",
                    "Email is required."
                );

                return false;

            }

            if (!emailPattern.test(email)) {

                showError(
                    emailInput,
                    "emailError",
                    "Please enter a valid email address."
                );

                return false;

            }

            showSuccess(emailInput, "emailError");

            return true;

        }


        // VALIDATE PASSWORD

        function validatePassword() {

            const password = passwordInput.value;

            if (password === "") {

                showError(
                    passwordInput,
                    "passwordError",
                    "Password is required."
                );

                return false;

            }

            if (password.length < 8) {

                showError(
                    passwordInput,
                    "passwordError",
                    "Password must have at least 8 characters."
                );

                return false;

            }

            if (!/[A-Z]/.test(password)) {

                showError(
                    passwordInput,
                    "passwordError",
                    "Include at least one uppercase letter."
                );

                return false;

            }

            if (!/[a-z]/.test(password)) {

                showError(
                    passwordInput,
                    "passwordError",
                    "Include at least one lowercase letter."
                );

                return false;

            }

            if (!/[0-9]/.test(password)) {

                showError(
                    passwordInput,
                    "passwordError",
                    "Include at least one number."
                );

                return false;

            }

            if (!/[^A-Za-z0-9]/.test(password)) {

                showError(
                    passwordInput,
                    "passwordError",
                    "Include at least one special character."
                );

                return false;

            }

            showSuccess(passwordInput, "passwordError");

            return true;

        }


        // VALIDATE CONFIRM PASSWORD

        function validateConfirmPassword() {

            const password = passwordInput.value;

            const confirm = confirmInput.value;

            if (confirm === "") {

                showError(
                    confirmInput,
                    "confirmError",
                    "Please confirm your password."
                );

                return false;

            }

            if (password !== confirm) {

                showError(
                    confirmInput,
                    "confirmError",
                    "Passwords do not match."
                );

                return false;

            }

            showSuccess(confirmInput, "confirmError");

            return true;

        }


        // PASSWORD STRENGTH METER

        function checkStrength() {

            const password = passwordInput.value;

            let score = 0;

            if (password.length >= 8) score++;

            if (/[A-Z]/.test(password)) score++;

            if (/[a-z]/.test(password)) score++;

            if (/[0-9]/.test(password)) score++;

            if (/[^A-Za-z0-9]/.test(password)) score++;

            const fill =
                document.getElementById("strengthFill");

            const text =
                document.getElementById("strengthText");

            const levels = [
                { width: "0%", label: "Password strength" },
                { width: "20%", label: "Very weak" },
                { width: "40%", label: "Weak" },
                { width: "60%", label: "Medium" },
                { width: "80%", label: "Strong" },
                { width: "100%", label: "Very strong" }
            ];

            fill.style.width = levels[score].width;

            text.textContent = levels[score].label;

        }


        // SHOW / HIDE PASSWORD

        function togglePassword(id, button) {

            const input = document.getElementById(id);

            if (input.type === "password") {

                input.type = "text";

                button.textContent = "Hide";

            } else {

                input.type = "password";

                button.textContent = "Show";

            }

        }


        // LIVE VALIDATION

        nameInput.addEventListener("input", validateName);

        emailInput.addEventListener("input", validateEmail);

        passwordInput.addEventListener("input", function() {

            validatePassword();

            checkStrength();

            if (confirmInput.value !== "") {
                validateConfirmPassword();
            }

        });

        confirmInput.addEventListener(
            "input",
            validateConfirmPassword
        );


        // FORM SUBMISSION

        form.addEventListener("submit", function(event) {

            event.preventDefault();

            const validName = validateName();

            const validEmail = validateEmail();

            const validPassword = validatePassword();

            const validConfirm = validateConfirmPassword();

            if (
                validName &&
                validEmail &&
                validPassword &&
                validConfirm
            ) {

                document.getElementById("successMessage")
                    .style.display = "block";

                form.reset();

                [
                    nameInput,
                    emailInput,
                    passwordInput,
                    confirmInput
                ].forEach(input => {

                    input.classList.remove("valid", "invalid");

                    input.removeAttribute("aria-invalid");

                });

                document.querySelectorAll(".error").forEach(error => {
                    error.textContent = "";
                });

                document.getElementById("strengthFill")
                    .style.width = "0%";

                document.getElementById("strengthText")
                    .textContent = "Password strength";

                document.querySelectorAll(".toggle-button")
                    .forEach(button => {
                        button.textContent = "Show";
                    });

            } else {

                document.getElementById("successMessage")
                    .style.display = "none";

                form.querySelector(".invalid")?.focus();

            }

        });

    </script>

</body>

</html>
