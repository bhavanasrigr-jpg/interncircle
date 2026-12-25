<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>PixelGallery - Image Gallery</title>

    <style>

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #f1f5f9;
            color: #1e293b;
        }

        header {
            background: #172554;
            color: white;
            text-align: center;
            padding: 35px 15px;
        }

        header h1 {
            font-size: 35px;
            margin-bottom: 10px;
        }

        header p {
            color: #bfdbfe;
        }

        .container {
            max-width: 1150px;
            margin: 40px auto;
            padding: 0 20px;
        }

        .section-title {
            text-align: center;
            font-size: 28px;
            margin-bottom: 25px;
        }

        /* FILTER BUTTONS */

        .filters {
            display: flex;
            justify-content: center;
            flex-wrap: wrap;
            gap: 12px;
            margin-bottom: 35px;
        }

        .filter-btn {
            padding: 11px 22px;
            border: none;
            border-radius: 25px;
            background: white;
            color: #334155;
            font-size: 15px;
            cursor: pointer;
            transition: 0.3s;
        }

        .filter-btn:hover,
        .filter-btn.active {
            background: #2563eb;
            color: white;
        }

        /* IMAGE GRID */

        .gallery {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 22px;
        }

        .gallery-item {
            position: relative;
            overflow: hidden;
            border-radius: 14px;
            background: white;
            box-shadow: 0 4px 15px rgba(0,0,0,0.08);
            cursor: pointer;
        }

        .gallery-item img {
            width: 100%;
            height: 240px;
            object-fit: cover;
            display: block;
            transition: transform 0.4s;
        }

        .gallery-item:hover img {
            transform: scale(1.08);
        }

        .image-info {
            padding: 15px;
        }

        .image-info h3 {
            margin-bottom: 6px;
        }

        .image-info p {
            color: #64748b;
            font-size: 14px;
        }

        /* LIGHTBOX */

        dialog {
            border: none;
            border-radius: 15px;
            padding: 20px;
            width: min(90%, 750px);
            max-width: 750px;
            margin: auto;
            background: white;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
        }

        dialog::backdrop {
            background: rgba(0,0,0,0.85);
        }

        .lightbox-content {
            text-align: center;
        }

        .lightbox-content img {
            width: 100%;
            max-height: 65vh;
            object-fit: contain;
            border-radius: 10px;
        }

        .lightbox-content h2 {
            margin: 15px 0 5px;
        }

        .lightbox-content p {
            color: #64748b;
        }

        .lightbox-controls {
            display: flex;
            justify-content: center;
            flex-wrap: wrap;
            gap: 12px;
            margin-top: 20px;
        }

        .lightbox-controls button {
            padding: 11px 20px;
            border: none;
            border-radius: 7px;
            background: #2563eb;
            color: white;
            cursor: pointer;
            font-size: 15px;
        }

        .lightbox-controls button:hover {
            background: #1d4ed8;
        }

        .close-btn {
            background: #dc2626 !important;
        }

        footer {
            background: #172554;
            color: white;
            text-align: center;
            padding: 25px;
            margin-top: 50px;
        }

        /* RESPONSIVE */

        @media(max-width: 800px) {

            .gallery {
                grid-template-columns: repeat(2, 1fr);
            }

        }

        @media(max-width: 550px) {

            header h1 {
                font-size: 27px;
            }

            .gallery {
                grid-template-columns: 1fr;
            }

            .gallery-item img {
                height: 230px;
            }

            .section-title {
                font-size: 23px;
            }

        }

    </style>

</head>

<body>

    <!-- HEADER -->

    <header>

        <h1>📸 PixelGallery</h1>

        <p>Explore beautiful moments through photography.</p>

    </header>


    <main class="container">

        <h2 class="section-title">Explore Our Gallery</h2>


        <!-- CATEGORY FILTERS -->

        <div class="filters">

            <button class="filter-btn active"
                data-category="all">
                All
            </button>

            <button class="filter-btn"
                data-category="nature">
                Nature
            </button>

            <button class="filter-btn"
                data-category="architecture">
                Architecture
            </button>

            <button class="filter-btn"
                data-category="animals">
                Animals
            </button>

            <button class="filter-btn"
                data-category="technology">
                Technology
            </button>

        </div>


        <!-- GALLERY -->

        <div class="gallery" id="gallery"></div>

    </main>


    <!-- LIGHTBOX DIALOG -->

    <dialog id="lightbox">

        <div class="lightbox-content">

            <img id="lightboxImage"
                src=""
                alt="Selected gallery image">

            <h2 id="lightboxTitle"></h2>

            <p id="lightboxDescription"></p>

            <div class="lightbox-controls">

                <button onclick="previousImage()">
                    ← Previous
                </button>

                <button onclick="nextImage()">
                    Next →
                </button>

                <button class="close-btn"
                    onclick="closeLightbox()">
                    Close ✕
                </button>

            </div>

        </div>

    </dialog>


    <!-- FOOTER -->

    <footer>

        <p>© 2026 PixelGallery | Image Gallery Project</p>

    </footer>


    <script>

        // IMAGE DATA

        const images = [

            {
                title: "Beautiful Mountains",
                category: "nature",
                description: "A beautiful mountain landscape.",
                url: "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=900"
            },

            {
                title: "Green Forest",
                category: "nature",
                description: "Peaceful green forest scenery.",
                url: "https://images.unsplash.com/photo-1448375240586-882707db888b?w=900"
            },

            {
                title: "Ocean View",
                category: "nature",
                description: "Beautiful blue ocean.",
                url: "https://images.unsplash.com/photo-1500375592092-40eb2168fd21?w=900"
            },

            {
                title: "Modern Building",
                category: "architecture",
                description: "Modern architectural design.",
                url: "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=900"
            },

            {
                title: "City Architecture",
                category: "architecture",
                description: "Beautiful city buildings.",
                url: "https://images.unsplash.com/photo-1511818966892-d7d671e672a2?w=900"
            },

            {
                title: "Classic Architecture",
                category: "architecture",
                description: "Beautiful architectural details.",
                url: "https://images.unsplash.com/photo-1519608487953-e999c86e7455?w=900"
            },

            {
                title: "Cute Dog",
                category: "animals",
                description: "An adorable dog.",
                url: "https://images.unsplash.com/photo-1552053831-71594a27632d?w=900"
            },

            {
                title: "Beautiful Cat",
                category: "animals",
                description: "A beautiful cat portrait.",
                url: "https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?w=900"
            },

            {
                title: "Wildlife",
                category: "animals",
                description: "A beautiful wildlife photograph.",
                url: "https://images.unsplash.com/photo-1549366021-9f761d450615?w=900"
            },

            {
                title: "Computer Setup",
                category: "technology",
                description: "A modern computer workspace.",
                url: "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=900"
            },

            {
                title: "Laptop Workspace",
                category: "technology",
                description: "A productive technology setup.",
                url: "https://images.unsplash.com/photo-1519389950473-47ba0277781c?w=900"
            },

            {
                title: "Digital Innovation",
                category: "technology",
                description: "Modern digital technology.",
                url: "https://images.unsplash.com/photo-1518770660439-4636190af475?w=900"
            }

        ];


        // CURRENT FILTERED IMAGES

        let filteredImages = [...images];

        let currentIndex = 0;


        // DISPLAY GALLERY

        function displayGallery() {

            const gallery =
                document.getElementById("gallery");

            gallery.innerHTML = "";

            filteredImages.forEach((image, index) => {

                const item =
                    document.createElement("div");

                item.className = "gallery-item";

                item.innerHTML = `

                    <img
                        src="${image.url}"
                        alt="${image.title}"
                        loading="lazy"
                    >

                    <div class="image-info">

                        <h3>${image.title}</h3>

                        <p>${image.description}</p>

                    </div>

                `;

                item.addEventListener("click", function() {

                    openLightbox(index);

                });

                gallery.appendChild(item);

            });

        }


        // FILTER IMAGES

        const filterButtons =
            document.querySelectorAll(".filter-btn");

        filterButtons.forEach(button => {

            button.addEventListener("click", function() {

                const category =
                    this.dataset.category;

                filterButtons.forEach(btn => {
                    btn.classList.remove("active");
                });

                this.classList.add("active");

                if (category === "all") {

                    filteredImages = [...images];

                } else {

                    filteredImages = images.filter(
                        image => image.category === category
                    );

                }

                displayGallery();

            });

        });


        // OPEN LIGHTBOX

        function openLightbox(index) {

            currentIndex = index;

            updateLightbox();

            document.getElementById("lightbox")
                .showModal();

        }


        // UPDATE LIGHTBOX

        function updateLightbox() {

            const image = filteredImages[currentIndex];

            document.getElementById("lightboxImage")
                .src = image.url;

            document.getElementById("lightboxTitle")
                .textContent = image.title;

            document.getElementById("lightboxDescription")
                .textContent = image.description;

        }


        // NEXT IMAGE

        function nextImage() {

            currentIndex++;

            if (currentIndex >= filteredImages.length) {

                currentIndex = 0;

            }

            updateLightbox();

        }


        // PREVIOUS IMAGE

        function previousImage() {

            currentIndex--;

            if (currentIndex < 0) {

                currentIndex = filteredImages.length - 1;

            }

            updateLightbox();

        }


        // CLOSE LIGHTBOX

        function closeLightbox() {

            document.getElementById("lightbox")
                .close();

        }


        // KEYBOARD CONTROLS

        document.addEventListener("keydown", function(event) {

            const dialog =
                document.getElementById("lightbox");

            if (!dialog.open) return;

            if (event.key === "ArrowRight") {

                nextImage();

            }

            if (event.key === "ArrowLeft") {

                previousImage();

            }

            if (event.key === "Escape") {

                closeLightbox();

            }

        });


        // INITIALIZE GALLERY

        displayGallery();

    </script>

</body>

</html>
