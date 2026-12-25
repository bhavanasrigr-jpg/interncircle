<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>ShopEase - Mini Store</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #f4f6f9;
            color: #222;
        }

        header {
            background: #172554;
            color: white;
            padding: 22px 8%;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        header h1 {
            font-size: 27px;
        }

        .cart-button {
            background: #38bdf8;
            color: #082f49;
            padding: 12px 18px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
        }

        .hero {
            text-align: center;
            padding: 45px 15px;
            background: #dbeafe;
        }

        .hero h2 {
            font-size: 32px;
            margin-bottom: 12px;
            color: #172554;
        }

        .hero p {
            color: #475569;
        }

        .container {
            max-width: 1100px;
            margin: 35px auto;
            padding: 0 20px;
        }

        .section-title {
            margin-bottom: 25px;
            font-size: 25px;
        }

        .products {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 25px;
        }

        .product-card {
            background: white;
            border-radius: 14px;
            padding: 20px;
            text-align: center;
            box-shadow: 0 4px 15px rgba(0,0,0,0.08);
            transition: 0.3s;
        }

        .product-card:hover {
            transform: translateY(-6px);
        }

        .product-image {
            font-size: 75px;
            padding: 20px;
            background: #eff6ff;
            border-radius: 12px;
            margin-bottom: 18px;
        }

        .product-card h3 {
            margin-bottom: 10px;
        }

        .product-card p {
            color: #64748b;
            margin-bottom: 12px;
        }

        .price {
            font-size: 21px;
            color: #2563eb;
            font-weight: bold;
            margin-bottom: 15px;
        }

        .add-button {
            background: #2563eb;
            color: white;
            border: none;
            padding: 12px 20px;
            border-radius: 8px;
            cursor: pointer;
            width: 100%;
            font-size: 15px;
        }

        .add-button:hover {
            background: #1d4ed8;
        }

        /* CART */

        .cart-section {
            background: white;
            padding: 25px;
            border-radius: 14px;
            margin-top: 40px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.06);
        }

        .cart-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            border-bottom: 1px solid #ddd;
            padding: 15px 0;
        }

        .quantity-controls {
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .quantity-controls button {
            background: #dbeafe;
            border: none;
            padding: 7px 12px;
            cursor: pointer;
            border-radius: 5px;
        }

        .remove-button {
            background: #fee2e2;
            color: #b91c1c;
            border: none;
            padding: 8px 12px;
            border-radius: 5px;
            cursor: pointer;
        }

        .cart-total {
            text-align: right;
            font-size: 23px;
            font-weight: bold;
            margin-top: 22px;
        }

        .checkout-button {
            background: #16a34a;
            color: white;
            border: none;
            padding: 14px 25px;
            border-radius: 8px;
            font-size: 16px;
            cursor: pointer;
            margin-top: 20px;
            float: right;
        }

        .checkout-button:hover {
            background: #15803d;
        }

        .empty-cart {
            color: #64748b;
            padding: 15px 0;
        }

        /* CHECKOUT MODAL */

        dialog {
            border: none;
            border-radius: 15px;
            padding: 30px;
            width: min(90%, 420px);
            margin: auto;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
        }

        dialog::backdrop {
            background: rgba(0,0,0,0.6);
        }

        dialog h2 {
            margin-bottom: 20px;
            color: #172554;
        }

        #checkoutDetails p {
            margin: 12px 0;
        }

        .modal-buttons {
            display: flex;
            gap: 10px;
            margin-top: 25px;
        }

        .modal-buttons button {
            flex: 1;
            padding: 12px;
            border: none;
            border-radius: 7px;
            cursor: pointer;
        }

        .confirm-button {
            background: #16a34a;
            color: white;
        }

        .close-button {
            background: #e2e8f0;
        }

        footer {
            text-align: center;
            padding: 25px;
            margin-top: 50px;
            background: #172554;
            color: white;
        }

        @media(max-width: 750px) {
            .products {
                grid-template-columns: repeat(2, 1fr);
            }
        }

        @media(max-width: 500px) {
            header {
                padding: 18px;
            }

            header h1 {
                font-size: 21px;
            }

            .products {
                grid-template-columns: 1fr;
            }

            .cart-item {
                flex-wrap: wrap;
            }

            .hero h2 {
                font-size: 25px;
            }
        }
    </style>

</head>

<body>

    <header>

        <h1>🛍️ ShopEase</h1>

        <button class="cart-button" onclick="showCart()">
            🛒 Cart (<span id="cartCount">0</span>)
        </button>

    </header>


    <section class="hero">

        <h2>Welcome to ShopEase!</h2>

        <p>Discover amazing products at great prices.</p>

    </section>


    <main class="container">

        <h2 class="section-title">Our Products</h2>

        <div id="products" class="products"></div>


        <section id="cartSection" class="cart-section">

            <h2>Your Shopping Cart 🛒</h2>

            <div id="cartItems"></div>

            <div class="cart-total">
                Total: ₹<span id="totalPrice">0</span>
            </div>

            <button
                class="checkout-button"
                onclick="checkout()">
                Proceed to Checkout
            </button>

            <div style="clear: both;"></div>

        </section>

    </main>


    <!-- CHECKOUT MODAL -->

    <dialog id="checkoutModal">

        <h2>Checkout Preview</h2>

        <div id="checkoutDetails"></div>

        <div class="modal-buttons">

            <button class="confirm-button"
                onclick="confirmOrder()">
                Confirm
            </button>

            <button class="close-button"
                onclick="closeModal()">
                Close
            </button>

        </div>

    </dialog>


    <footer>
        <p>© 2026 ShopEase | Mini E-Commerce Project</p>
    </footer>


    <script>

        // PRODUCT DATA

        const products = [

            {
                id: 1,
                name: "Wireless Headphones",
                description: "High quality wireless sound",
                price: 1499,
                image: "🎧"
            },

            {
                id: 2,
                name: "Smart Watch",
                description: "Track your daily activities",
                price: 2499,
                image: "⌚"
            },

            {
                id: 3,
                name: "Running Shoes",
                description: "Comfortable everyday shoes",
                price: 1999,
                image: "👟"
            },

            {
                id: 4,
                name: "Backpack",
                description: "Stylish everyday backpack",
                price: 899,
                image: "🎒"
            },

            {
                id: 5,
                name: "Camera",
                description: "Capture your best moments",
                price: 3999,
                image: "📷"
            },

            {
                id: 6,
                name: "Sunglasses",
                description: "Classic sunglasses",
                price: 699,
                image: "🕶️"
            }

        ];


        // CART ARRAY

        let cart = [];


        // DISPLAY PRODUCTS DYNAMICALLY

        function displayProducts() {

            const productContainer =
                document.getElementById("products");

            productContainer.innerHTML = "";

            products.forEach(product => {

                const card = document.createElement("div");

                card.className = "product-card";

                card.innerHTML = `

                    <div class="product-image">
                        ${product.image}
                    </div>

                    <h3>${product.name}</h3>

                    <p>${product.description}</p>

                    <div class="price">
                        ₹${product.price}
                    </div>

                    <button
                        class="add-button"
                        onclick="addToCart(${product.id})">

                        Add to Cart

                    </button>

                `;

                productContainer.appendChild(card);

            });

        }


        // ADD PRODUCT TO CART

        function addToCart(id) {

            const product = products.find(
                item => item.id === id
            );

            const existingItem = cart.find(
                item => item.id === id
            );

            if (existingItem) {

                existingItem.quantity++;

            } else {

                cart.push({
                    ...product,
                    quantity: 1
                });

            }

            updateCart();

        }


        // INCREASE QUANTITY

        function increaseQuantity(id) {

            const item = cart.find(
                product => product.id === id
            );

            if (item) {
                item.quantity++;
            }

            updateCart();

        }


        // DECREASE QUANTITY

        function decreaseQuantity(id) {

            const item = cart.find(
                product => product.id === id
            );

            if (item) {

                item.quantity--;

                if (item.quantity <= 0) {

                    removeItem(id);

                    return;

                }

            }

            updateCart();

        }


        // REMOVE PRODUCT

        function removeItem(id) {

            cart = cart.filter(
                item => item.id !== id
            );

            updateCart();

        }


        // UPDATE CART DISPLAY

        function updateCart() {

            const cartItems =
                document.getElementById("cartItems");

            cartItems.innerHTML = "";

            let total = 0;
            let count = 0;

            if (cart.length === 0) {

                cartItems.innerHTML =
                    `<p class="empty-cart">Your cart is empty.</p>`;

            }

            cart.forEach(item => {

                const itemTotal =
                    item.price * item.quantity;

                total += itemTotal;

                count += item.quantity;

                const div = document.createElement("div");

                div.className = "cart-item";

                div.innerHTML = `

                    <div>
                        <strong>${item.image} ${item.name}</strong>
                        <p>₹${item.price} each</p>
                    </div>

                    <div class="quantity-controls">

                        <button
                            onclick="decreaseQuantity(${item.id})">
                            -
                        </button>

                        <span>${item.quantity}</span>

                        <button
                            onclick="increaseQuantity(${item.id})">
                            +
                        </button>

                    </div>

                    <strong>₹${itemTotal}</strong>

                    <button
                        class="remove-button"
                        onclick="removeItem(${item.id})">
                        Remove
                    </button>

                `;

                cartItems.appendChild(div);

            });


            document.getElementById("cartCount")
                .textContent = count;

            document.getElementById("totalPrice")
                .textContent = total.toLocaleString("en-IN");

        }


        // SCROLL TO CART

        function showCart() {

            document.getElementById("cartSection")
                .scrollIntoView({
                    behavior: "smooth"
                });

        }


        // CHECKOUT PREVIEW

        function checkout() {

            if (cart.length === 0) {

                alert("Your cart is empty! Add some products first.");

                return;

            }

            const details =
                document.getElementById("checkoutDetails");

            let total = 0;

            let html = "";

            cart.forEach(item => {

                const itemTotal =
                    item.price * item.quantity;

                total += itemTotal;

                html += `

                    <p>
                        ${item.name} × ${item.quantity}
                        - ₹${itemTotal}
                    </p>

                `;

            });

            html += `
                <hr>
                <h3 style="margin-top:15px;">
                    Total Amount: ₹${total.toLocaleString("en-IN")}
                </h3>
            `;

            details.innerHTML = html;

            document.getElementById("checkoutModal")
                .showModal();

        }


        // CLOSE MODAL

        function closeModal() {

            document.getElementById("checkoutModal")
                .close();

        }


        // CONFIRM ORDER

        function confirmOrder() {

            alert("Order preview confirmed! Thank you for shopping with ShopEase.");

            cart = [];

            updateCart();

            closeModal();

        }


        // INITIALIZE WEBSITE

        displayProducts();

        updateCart();

    </script>

</body>

</html>
