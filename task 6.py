<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>DailyBytes - Modern Blog</title>

    <style>

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #f8fafc;
            color: #1e293b;
            line-height: 1.7;
        }

        /* HEADER */

        header {
            background: #172554;
            color: white;
            padding: 20px 8%;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .logo {
            font-size: 27px;
            font-weight: bold;
        }

        nav {
            display: flex;
            gap: 25px;
        }

        nav a {
            color: white;
            text-decoration: none;
            font-size: 15px;
        }

        nav a:hover {
            color: #38bdf8;
        }

        /* HERO */

        .hero {
            background: linear-gradient(120deg, #dbeafe, #e0f2fe);
            padding: 55px 20px;
            text-align: center;
        }

        .hero h1 {
            font-size: 38px;
            color: #172554;
            margin-bottom: 10px;
        }

        .hero p {
            color: #475569;
            font-size: 17px;
        }

        /* MAIN CONTAINER */

        .container {
            max-width: 1150px;
            margin: 40px auto;
            padding: 0 20px;
        }

        .section-title {
            margin-bottom: 25px;
            font-size: 26px;
        }

        /* FEATURED ARTICLE */

        .featured {
            display: grid;
            grid-template-columns: 1.2fr 1fr;
            gap: 30px;
            background: white;
            border-radius: 15px;
            overflow: hidden;
            margin-bottom: 45px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.06);
        }

        .featured-image {
            background: #dbeafe;
            min-height: 300px;
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 100px;
        }

        .featured-content {
            padding: 35px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }

        .category {
            color: #2563eb;
            font-size: 13px;
            font-weight: bold;
            text-transform: uppercase;
            margin-bottom: 12px;
        }

        .featured-content h2 {
            font-size: 28px;
            margin-bottom: 15px;
            line-height: 1.3;
        }

        .featured-content p {
            color: #64748b;
            margin-bottom: 20px;
        }

        /* BUTTON */

        .read-button {
            display: inline-block;
            background: #2563eb;
            color: white;
            border: none;
            padding: 11px 20px;
            border-radius: 7px;
            cursor: pointer;
            width: fit-content;
            font-size: 15px;
        }

        .read-button:hover {
            background: #1d4ed8;
        }

        /* BLOG GRID */

        .blog-layout {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 35px;
        }

        .articles {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 25px;
        }

        .article-card {
            background: white;
            border-radius: 13px;
            overflow: hidden;
            box-shadow: 0 4px 12px rgba(0,0,0,0.06);
            transition: 0.3s;
        }

        .article-card:hover {
            transform: translateY(-5px);
        }

        .article-image {
            height: 170px;
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 65px;
            background: #e0f2fe;
        }

        .article-content {
            padding: 20px;
        }

        .article-content h3 {
            font-size: 19px;
            margin: 8px 0;
            line-height: 1.4;
        }

        .article-content p {
            color: #64748b;
            font-size: 14px;
            margin-bottom: 15px;
        }

        .date {
            font-size: 12px;
            color: #94a3b8;
        }

        /* SIDEBAR */

        .sidebar {
            background: white;
            padding: 25px;
            border-radius: 13px;
            height: fit-content;
            box-shadow: 0 4px 12px rgba(0,0,0,0.05);
        }

        .sidebar h3 {
            margin-bottom: 18px;
            font-size: 21px;
        }

        .sidebar ul {
            list-style: none;
        }

        .sidebar li {
            padding: 12px 0;
            border-bottom: 1px solid #e2e8f0;
        }

        .sidebar a {
            text-decoration: none;
            color: #475569;
        }

        .sidebar a:hover {
            color: #2563eb;
        }

        /* ARTICLE PAGE */

        #articlePage {
            display: none;
        }

        .article-detail {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 35px;
        }

        .article-main {
            background: white;
            padding: 35px;
            border-radius: 13px;
        }

        .article-main h1 {
            font-size: 32px;
            line-height: 1.3;
            margin: 15px 0;
        }

        .article-main h2 {
            margin: 25px 0 10px;
        }

        .article-main p {
            margin-bottom: 18px;
            color: #475569;
            max-width: 70ch;
        }

        .article-cover {
            background: #dbeafe;
            height: 250px;
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 90px;
            border-radius: 10px;
            margin: 20px 0;
        }

        .back-button {
            background: #172554;
            color: white;
            border: none;
            padding: 12px 20px;
            border-radius: 7px;
            cursor: pointer;
            margin-bottom: 20px;
        }

        /* FOOTER */

        footer {
            background: #172554;
            color: white;
            text-align: center;
            padding: 25px;
            margin-top: 55px;
        }

        /* RESPONSIVE DESIGN */

        @media(max-width: 850px) {

            .featured {
                grid-template-columns: 1fr;
            }

            .blog-layout,
            .article-detail {
                grid-template-columns: 1fr;
            }

        }

        @media(max-width: 600px) {

            header {
                flex-direction: column;
                gap: 15px;
                padding: 18px;
            }

            nav {
                gap: 15px;
                flex-wrap: wrap;
                justify-content: center;
            }

            .hero h1 {
                font-size: 28px;
            }

            .articles {
                grid-template-columns: 1fr;
            }

            .featured-content {
                padding: 22px;
            }

            .featured-content h2 {
                font-size: 23px;
            }

            .article-main {
                padding: 20px;
            }

            .article-main h1 {
                font-size: 25px;
            }

        }

    </style>

</head>

<body>

    <!-- HEADER -->

    <header>

        <div class="logo">📰 DailyBytes</div>

        <nav>
            <a href="#" onclick="showHome()">Home</a>
            <a href="#articles" onclick="showHome()">Articles</a>
            <a href="#categories" onclick="showHome()">Categories</a>
        </nav>

    </header>


    <!-- HOME PAGE -->

    <div id="homePage">

        <section class="hero">

            <h1>Ideas That Inspire</h1>

            <p>
                Explore technology, lifestyle, education
                and the latest trends.
            </p>

        </section>


        <main class="container">

            <!-- FEATURED ARTICLE -->

            <h2 class="section-title">Featured Story</h2>

            <section class="featured">

                <div class="featured-image">
                    💻
                </div>

                <div class="featured-content">

                    <span class="category">Technology</span>

                    <h2>
                        The Future of Artificial Intelligence
                    </h2>

                    <p>
                        Discover how artificial intelligence
                        is changing the world and creating
                        new opportunities.
                    </p>

                    <button class="read-button"
                        onclick="openArticle(0)">
                        Read Full Article →
                    </button>

                </div>

            </section>


            <!-- BLOG ARTICLES -->

            <h2 class="section-title" id="articles">
                Latest Articles
            </h2>


            <div class="blog-layout">

                <div class="articles" id="articleGrid"></div>


                <!-- SIDEBAR -->

                <aside class="sidebar" id="categories">

                    <h3>Categories</h3>

                    <ul>

                        <li>
                            <a href="#articles">💻 Technology</a>
                        </li>

                        <li>
                            <a href="#articles">📚 Education</a>
                        </li>

                        <li>
                            <a href="#articles">🌍 Lifestyle</a>
                        </li>

                        <li>
                            <a href="#articles">🚀 Innovation</a>
                        </li>

                    </ul>

                    <br>

                    <h3>About DailyBytes</h3>

                    <p>
                        DailyBytes shares useful knowledge,
                        inspiring ideas and interesting
                        stories from around the world.
                    </p>

                </aside>

            </div>

        </main>

    </div>


    <!-- ARTICLE DETAIL PAGE -->

    <div id="articlePage">

        <main class="container">

            <button class="back-button"
                onclick="showHome()">
                ← Back to Home
            </button>

            <div class="article-detail">

                <article class="article-main">

                    <span class="category"
                        id="detailCategory"></span>

                    <h1 id="detailTitle"></h1>

                    <span class="date"
                        id="detailDate"></span>

                    <div class="article-cover"
                        id="detailImage"></div>

                    <div id="detailContent"></div>

                </article>


                <aside class="sidebar">

                    <h3>Related Topics</h3>

                    <ul>
                        <li>Technology Trends</li>
                        <li>Learning Resources</li>
                        <li>Digital Innovation</li>
                        <li>Future Careers</li>
                    </ul>

                </aside>

            </div>

        </main>

    </div>


    <!-- FOOTER -->

    <footer>

        <p>© 2026 DailyBytes. All Rights Reserved.</p>

        <p>Designed with HTML, CSS and JavaScript.</p>

    </footer>


    <script>

        // ARTICLE DATA

        const articles = [

            {
                title: "The Future of Artificial Intelligence",
                category: "Technology",
                date: "December 25, 2026",
                image: "🤖",
                description:
                    "Artificial intelligence is transforming modern industries and everyday life.",
                content: `
                    <h2>Introduction</h2>

                    <p>
                    Artificial Intelligence is one of the most
                    important technologies of our generation.
                    It helps computers perform tasks that
                    normally require human intelligence.
                    </p>

                    <h2>Applications of AI</h2>

                    <p>
                    AI is used in healthcare, education,
                    transportation, banking and software
                    development. It helps organizations
                    analyze information and automate tasks.
                    </p>

                    <h2>Future Opportunities</h2>

                    <p>
                    AI is creating new career opportunities
                    in machine learning, data science,
                    robotics and software engineering.
                    Learning programming and problem-solving
                    can help students explore these fields.
                    </p>
                `
            },

            {
                title: "10 Tips to Improve Your Coding Skills",
                category: "Education",
                date: "December 20, 2026",
                image: "👩‍💻",
                description:
                    "Learn practical ways to become a better programmer.",
                content: `
                    <h2>Practise Every Day</h2>

                    <p>
                    Consistent programming practice helps
                    improve logical thinking and coding skills.
                    </p>

                    <h2>Build Projects</h2>

                    <p>
                    Create small applications and gradually
                    move towards more complex projects.
                    </p>

                    <h2>Learn From Mistakes</h2>

                    <p>
                    Debugging is an important part of
                    programming. Understand errors instead
                    of simply copying solutions.
                    </p>
                `
            },

            {
                title: "How Technology Shapes Our Lifestyle",
                category: "Lifestyle",
                date: "December 18, 2026",
                image: "📱",
                description:
                    "Explore how technology influences daily activities.",
                content: `
                    <h2>Technology in Daily Life</h2>

                    <p>
                    Technology has changed communication,
                    education, shopping and entertainment.
                    </p>

                    <h2>Digital Communication</h2>

                    <p>
                    People can communicate and collaborate
                    across the world using digital platforms.
                    </p>
                `
            },

            {
                title: "The Importance of Learning New Skills",
                category: "Education",
                date: "December 15, 2026",
                image: "📚",
                description:
                    "Why continuous learning matters in today's world.",
                content: `
                    <h2>Continuous Learning</h2>

                    <p>
                    Learning new skills helps people adapt
                    to changing technologies and career needs.
                    </p>

                    <h2>Practical Learning</h2>

                    <p>
                    Applying knowledge through projects
                    improves understanding and confidence.
                    </p>
                `
            },

            {
                title: "Amazing Innovations Changing the World",
                category: "Innovation",
                date: "December 12, 2026",
                image: "🚀",
                description:
                    "Discover innovations shaping our future.",
                content: `
                    <h2>Modern Innovations</h2>

                    <p>
                    Robotics, renewable energy and
                    artificial intelligence are changing
                    how people live and work.
                    </p>

                    <h2>Looking Ahead</h2>

                    <p>
                    New inventions can help solve important
                    challenges and create opportunities.
                    </p>
                `
            }

        ];


        // DISPLAY ARTICLE CARDS

        function displayArticles() {

            const grid =
                document.getElementById("articleGrid");

            grid.innerHTML = "";

            articles.slice(1).forEach((article, index) => {

                const card = document.createElement("div");

                card.className = "article-card";

                card.innerHTML = `

                    <div class="article-image">
                        ${article.image}
                    </div>

                    <div class="article-content">

                        <span class="category">
                            ${article.category}
                        </span>

                        <h3>${article.title}</h3>

                        <span class="date">
                            ${article.date}
                        </span>

                        <p>${article.description}</p>

                        <button class="read-button"
                            onclick="openArticle(${index + 1})">

                            Read More →

                        </button>

                    </div>

                `;

                grid.appendChild(card);

            });

        }


        // OPEN ARTICLE PAGE

        function openArticle(index) {

            const article = articles[index];

            document.getElementById("homePage")
                .style.display = "none";

            document.getElementById("articlePage")
                .style.display = "block";

            document.getElementById("detailCategory")
                .textContent = article.category;

            document.getElementById("detailTitle")
                .textContent = article.title;

            document.getElementById("detailDate")
                .textContent = article.date;

            document.getElementById("detailImage")
                .textContent = article.image;

            document.getElementById("detailContent")
                .innerHTML = article.content;

            window.scrollTo(0, 0);

        }


        // RETURN TO HOME

        function showHome() {

            document.getElementById("articlePage")
                .style.display = "none";

            document.getElementById("homePage")
                .style.display = "block";

            window.scrollTo(0, 0);

        }


        // INITIALIZE WEBSITE

        displayArticles();

    </script>

</body>

</html>
