<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SaaS Pricing Plans</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: #f4f6fb;
    color: #222;
    padding: 40px 20px;
}

.container {
    max-width: 1100px;
    margin: auto;
}

.heading {
    text-align: center;
    margin-bottom: 35px;
}

.heading h1 {
    font-size: 36px;
    color: #202c50;
    margin-bottom: 12px;
}

.heading p {
    color: #777;
    line-height: 1.6;
}

.billing {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 15px;
    margin-bottom: 40px;
}

.billing span {
    font-weight: bold;
}

.switch {
    position: relative;
    width: 55px;
    height: 28px;
}

.switch input {
    display: none;
}

.slider {
    position: absolute;
    inset: 0;
    background: #344b85;
    border-radius: 30px;
    cursor: pointer;
    transition: 0.3s;
}

.slider::before {
    content: "";
    position: absolute;
    width: 20px;
    height: 20px;
    background: white;
    border-radius: 50%;
    top: 4px;
    left: 4px;
    transition: 0.3s;
}

.switch input:checked + .slider::before {
    transform: translateX(27px);
}

.save {
    color: #159b65;
    font-size: 13px;
}

.pricing-cards {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 25px;
    align-items: stretch;
}

.card {
    position: relative;
    background: white;
    padding: 35px 25px;
    border-radius: 15px;
    box-shadow: 0 5px 20px rgba(0,0,0,0.07);
    transition: transform 0.3s, box-shadow 0.3s;
    overflow: hidden;
}

.card:hover {
    transform: translateY(-12px);
    box-shadow: 0 15px 30px rgba(0,0,0,0.13);
}

.card h2 {
    color: #344b85;
    margin-bottom: 12px;
}

.description {
    color: #777;
    font-size: 14px;
    min-height: 38px;
    line-height: 1.5;
}

.price {
    font-size: 38px;
    font-weight: bold;
    margin: 22px 0 8px;
    color: #202c50;
}

.price small {
    font-size: 14px;
    color: #777;
    font-weight: normal;
}

.yearly-note {
    color: #159b65;
    font-size: 13px;
    min-height: 17px;
}

.features {
    list-style: none;
    margin: 25px 0;
}

.features li {
    padding: 12px 0;
    border-bottom: 1px solid #eee;
    color: #555;
    font-size: 14px;
}

.features li::before {
    content: "✓ ";
    color: #159b65;
    font-weight: bold;
}

.plan-btn {
    display: block;
    width: 100%;
    padding: 14px;
    border: none;
    background: #344b85;
    color: white;
    border-radius: 8px;
    font-size: 15px;
    font-weight: bold;
    cursor: pointer;
    transition: background 0.3s;
}

.plan-btn:hover {
    background: #202c50;
}

.popular {
    border: 2px solid #344b85;
}

.ribbon {
    position: absolute;
    top: 18px;
    right: -35px;
    background: #344b85;
    color: white;
    padding: 7px 40px;
    transform: rotate(45deg);
    font-size: 11px;
    font-weight: bold;
}

.best-value {
    background: #159b65;
}

.note {
    text-align: center;
    margin-top: 35px;
    color: #777;
    font-size: 13px;
}

@media(max-width: 850px) {
    .pricing-cards {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media(max-width: 600px) {
    body {
        padding: 25px 15px;
    }

    .heading h1 {
        font-size: 28px;
    }

    .pricing-cards {
        grid-template-columns: 1fr;
    }

    .card {
        padding: 30px 22px;
    }
}
</style>
</head>

<body>

<div class="container">

    <div class="heading">
        <h1>Choose Your Plan</h1>
        <p>Simple and transparent pricing for everyone.</p>
    </div>

    <!-- Billing Toggle -->
    <div class="billing">

        <span>Monthly</span>

        <label class="switch">
            <input type="checkbox" id="billingToggle">
            <span class="slider"></span>
        </label>

        <span>Yearly</span>

        <span class="save">Save 20%</span>

    </div>

    <!-- Pricing Cards -->
    <div class="pricing-cards">

        <!-- Basic Plan -->
        <div class="card">

            <h2>Basic</h2>

            <p class="description">
                Perfect for beginners and individuals.
            </p>

            <div class="price">
                ₹<span class="amount" data-month="199" data-year="159">199</span>
                <small class="period">/month</small>
            </div>

            <p class="yearly-note"></p>

            <ul class="features">
                <li>5 Projects</li>
                <li>Basic Analytics</li>
                <li>Email Support</li>
                <li>1 User</li>
            </ul>

            <button class="plan-btn" data-plan="Basic">
                Choose Plan
            </button>

        </div>

        <!-- Pro Plan -->
        <div class="card popular">

            <div class="ribbon">POPULAR</div>

            <h2>Professional</h2>

            <p class="description">
                Best for growing teams and professionals.
            </p>

            <div class="price">
                ₹<span class="amount" data-month="499" data-year="399">499</span>
                <small class="period">/month</small>
            </div>

            <p class="yearly-note"></p>

            <ul class="features">
                <li>Unlimited Projects</li>
                <li>Advanced Analytics</li>
                <li>Priority Support</li>
                <li>5 Users</li>
                <li>Custom Reports</li>
            </ul>

            <button class="plan-btn" data-plan="Professional">
                Choose Plan
            </button>

        </div>

        <!-- Premium Plan -->
        <div class="card">

            <div class="ribbon best-value">BEST VALUE</div>

            <h2>Enterprise</h2>

            <p class="description">
                Complete solution for large organizations.
            </p>

            <div class="price">
                ₹<span class="amount" data-month="999" data-year="799">999</span>
                <small class="period">/month</small>
            </div>

            <p class="yearly-note"></p>

            <ul class="features">
                <li>Unlimited Projects</li>
                <li>Premium Analytics</li>
                <li>24/7 Support</li>
                <li>Unlimited Users</li>
                <li>Advanced Security</li>
            </ul>

            <button class="plan-btn" data-plan="Enterprise">
                Choose Plan
            </button>

        </div>

    </div>

    <p class="note">
        All plans include secure access and regular updates.
    </p>

</div>

<script>

// Get billing toggle
const billingToggle = document.getElementById("billingToggle");

// Get all prices
const amounts = document.querySelectorAll(".amount");

// Get billing periods
const periods = document.querySelectorAll(".period");

// Get yearly notes
const notes = document.querySelectorAll(".yearly-note");

// Monthly / Yearly toggle
billingToggle.addEventListener("change", function() {

    if (billingToggle.checked) {

        // Yearly pricing
        amounts.forEach(function(amount) {

            amount.textContent = amount.dataset.year;

        });

        periods.forEach(function(period) {

            period.textContent = "/month";

        });

        notes.forEach(function(note) {

            note.textContent = "Billed annually";

        });

    } else {

        // Monthly pricing
        amounts.forEach(function(amount) {

            amount.textContent = amount.dataset.month;

        });

        periods.forEach(function(period) {

            period.textContent = "/month";

        });

        notes.forEach(function(note) {

            note.textContent = "";

        });

    }

});

// Choose plan buttons
const buttons = document.querySelectorAll(".plan-btn");

buttons.forEach(function(button) {

    button.addEventListener("click", function() {

        const plan = button.dataset.plan;

        alert("You selected the " + plan + " plan!");

    });

});

</script>

</body>
</html>
