"""
Builds comprehensive career data (25 careers) and interview questions for CareerVoice AI.
"""
import json
from pathlib import Path

careers = [
    {
        "id": "ai-engineer",
        "name": "AI Engineer",
        "category": "Artificial Intelligence & Data",
        "aliases": ["ai engineer", "ai developer", "artificial intelligence engineer", "ai", "genai engineer", "llm engineer", "ai specialist"],
        "description": "Designs, builds, and deploys intelligent algorithms, generative AI models, and machine learning pipelines that solve complex enterprise and consumer problems.",
        "responsibilities": [
            "Develop, fine-tune, and evaluate deep learning and generative AI models",
            "Build scalable inference APIs and integrate AI models into production applications",
            "Design retrieval-augmented generation (RAG) pipelines and vector search systems",
            "Optimize neural network latency, throughput, and memory consumption",
            "Collaborate with data engineers and product teams to define AI safety and validation metrics"
        ],
        "skills": ["Python", "PyTorch", "TensorFlow", "Generative AI", "LangChain", "Vector Databases", "MLOps", "Transformers"],
        "technical_skills": {
            "beginner": ["Python fundamentals", "Linear Algebra & Statistics", "Data Structures", "NumPy & Pandas", "Git & GitHub"],
            "intermediate": ["Scikit-Learn", "PyTorch / TensorFlow", "Neural Networks", "FastAPI model serving", "Vector Databases (Chroma/Pinecone)"],
            "advanced": ["LLM Fine-tuning (LoRA/QLoRA)", "RAG Architecture", "Model Quantization & TensorRT", "Distributed Training", "MLOps & CI/CD Pipelines"]
        },
        "soft_skills": ["Critical Thinking", "Problem Decomposition", "Research Agility", "Ethical Responsibility", "Cross-disciplinary Communication"],
        "tools": ["PyTorch", "Hugging Face", "LangChain", "Docker", "Weights & Biases", "Ollama", "vLLM", "PostgreSQL/pgvector"],
        "education": "Bachelor's or Master's in Computer Science, Data Science, AI, or Mathematics. Hands-on GitHub projects and portfolio are equally valued.",
        "certifications": ["AWS Certified Machine Learning - Specialty", "DeepLearning.AI Deep Learning Specialization", "TensorFlow Developer Certificate"],
        "projects": {
            "beginner": [
                {"title": "Handwritten Digit Classifier", "description": "Build an image classification model using MNIST dataset and PyTorch with 98%+ test accuracy."},
                {"title": "Sentiment Analysis Dashboard", "description": "Analyze customer reviews using TF-IDF and Logistic Regression with a Streamlit interface."}
            ],
            "intermediate": [
                {"title": "RAG Document Assistant", "description": "Implement a full retrieval-augmented generation system over enterprise PDFs using LangChain and pgvector."},
                {"title": "Object Detection Pipeline", "description": "Train and deploy a YOLOv8 model for real-time video stream detection via FastAPI."}
            ],
            "advanced": [
                {"title": "Domain-Specific LLM Fine-Tuner", "description": "Fine-tune an open-source LLM (Llama 3) with LoRA on legal/medical data with continuous eval benchmarks."},
                {"title": "Multi-Agent Workflow Orchestrator", "description": "Build an autonomous collaborative agent swarm with dynamic tool calling and memory graph persistence."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Programming & Math Foundations", "description": "Master Python, OOP, Linear Algebra, Multivariable Calculus, and Probability.", "duration": "6-8 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Data Manipulation & Exploratory Analysis", "description": "Work with NumPy, Pandas, Matplotlib, Seaborn, and clean real-world noisy datasets.", "duration": "4-6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Classical Machine Learning", "description": "Implement supervised/unsupervised learning, cross-validation, feature engineering, and Scikit-Learn.", "duration": "6-8 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Deep Learning & Neural Networks", "description": "Build CNNs, RNNs, and Transformers from scratch in PyTorch.", "duration": "8-10 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Generative AI, LLMs & RAG", "description": "Master Hugging Face, prompt engineering, vector embeddings, RAG pipelines, and agent frameworks.", "duration": "8-10 Weeks"},
            {"phase": "Phase 6", "level": "Advanced", "title": "MLOps, Deployment & Monitoring", "description": "Package models in Docker, deploy to cloud with FastAPI/Triton, track drift with Prometheus.", "duration": "6-8 Weeks"}
        ],
        "job_titles": ["Associate AI Engineer", "AI/ML Developer", "Senior AI Engineer", "Lead AI Architect", "Staff AI Scientist"],
        "career_progression": ["Junior AI Engineer (0-2 yrs)", "Mid-level AI Engineer (2-5 yrs)", "Senior AI Engineer (5-8 yrs)", "Lead AI Architect / Principal Engineer (8+ yrs)"],
        "salary": {
            "range_inr": "₹8 LPA – ₹38 LPA",
            "range_usd": "$95,000 – $210,000",
            "experience_breakdown": {
                "entry": "₹8–14 LPA ($90k–$115k)",
                "mid": "₹15–26 LPA ($120k–$160k)",
                "senior": "₹27–42+ LPA ($165k–$225k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Exceptional growth expected (35%+ CAGR through 2030) as generative AI and automated decision workflows enter every major industry.",
        "related_careers": ["Machine Learning Engineer", "Data Scientist", "NLP Engineer", "Computer Vision Engineer"],
        "faqs": [
            {"question": "Do I need a PhD to be an AI Engineer?", "answer": "No. While research scientist roles often require advanced degrees, AI Engineering focuses on implementation, optimization, and product integration where real projects and code prevail."},
            {"question": "How is AI Engineering different from Data Science?", "answer": "Data Scientists focus heavily on hypothesis testing, business insights, and exploratory modeling, while AI Engineers focus on software architecture, low-latency deployment, model fine-tuning, and scalable inference."}
        ]
    },
    {
        "id": "machine-learning-engineer",
        "name": "Machine Learning Engineer",
        "category": "Artificial Intelligence & Data",
        "aliases": ["machine learning engineer", "ml engineer", "mle", "ml developer", "ml"],
        "description": "Bridges the gap between data science prototypes and production software systems by building robust, repeatable training and inference pipelines.",
        "responsibilities": [
            "Transform data science prototypes into production-ready software components",
            "Design and maintain automated ETL and feature engineering pipelines",
            "Implement automated model retraining, A/B testing, and performance monitoring",
            "Optimize model inference speeds and resource utilization across cloud instances"
        ],
        "skills": ["Python", "Scikit-Learn", "PyTorch", "Kubeflow", "MLflow", "Docker", "SQL", "Feature Stores"],
        "technical_skills": {
            "beginner": ["Python", "Object-Oriented Programming", "Git", "Linear Algebra", "Pandas & NumPy"],
            "intermediate": ["Scikit-Learn", "XGBoost / LightGBM", "Model Evaluation & Cross-Validation", "Docker", "FastAPI"],
            "advanced": ["Kubeflow / Airflow Pipelines", "MLflow tracking", "Triton Inference Server", "Distributed Model Training", "CI/CD for ML (CT/CD)"]
        },
        "soft_skills": ["Analytical Rigor", "Engineering Discipline", "Collaborative Problem Solving", "Systems Thinking"],
        "tools": ["MLflow", "Kubeflow", "Docker", "DVC", "Airflow", "Scikit-Learn", "AWS SageMaker", "Postgres"],
        "education": "Bachelor's in Computer Science, Data Science, Electrical Engineering, or equivalent practical project experience.",
        "certifications": ["AWS Certified Machine Learning - Specialty", "Google Professional Machine Learning Engineer"],
        "projects": {
            "beginner": [
                {"title": "Customer Churn Prediction", "description": "Predict telco customer churn using Logistic Regression and Random Forest with complete EDA."},
                {"title": "House Price Regression", "description": "Build an end-to-end regression pipeline with feature transformation and cross-validation."}
            ],
            "intermediate": [
                {"title": "Production Fraud Detection API", "description": "Serve an XGBoost fraud detection model containerized in Docker with sub-50ms latency."},
                {"title": "Automated ML Pipeline with MLflow", "description": "Implement experiment tracking and model registry for hyperparameter tuning runs."}
            ],
            "advanced": [
                {"title": "Full-Scale Real-Time Recommender", "description": "Build a two-tower recommendation system with FAISS indexing and Kafka event streaming."},
                {"title": "Continuous Training Pipeline with Kubeflow", "description": "Set up automated drift detection and retraining triggered by data distribution shifts."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Software Engineering & Math", "description": "Python, algorithms, data structures, linear algebra, and calculus.", "duration": "6 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Data Engineering Fundamentals", "description": "SQL, data wrangling, feature engineering, and pipeline automation.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Machine Learning Algorithms", "description": "Supervised, unsupervised, ensemble methods, and metric evaluation.", "duration": "8 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Model Serving & APIs", "description": "Containerizing models, REST/gRPC endpoints, and batch inference.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "MLOps & Pipeline Orchestration", "description": "Airflow/Kubeflow, model registries, drift monitoring, and feature stores.", "duration": "8 Weeks"}
        ],
        "job_titles": ["Junior ML Engineer", "Machine Learning Engineer", "Senior ML Engineer", "Staff MLE", "MLOps Architect"],
        "career_progression": ["Associate MLE (0-2 yrs)", "Machine Learning Engineer (2-5 yrs)", "Senior MLE (5-8 yrs)", "Principal MLE / MLOps Lead (8+ yrs)"],
        "salary": {
            "range_inr": "₹7 LPA – ₹36 LPA",
            "range_usd": "$90,000 – $200,000",
            "experience_breakdown": {
                "entry": "₹7–13 LPA ($85k–$110k)",
                "mid": "₹14–25 LPA ($115k–$155k)",
                "senior": "₹26–40+ LPA ($160k–$215k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "High sustained demand across e-commerce, fintech, healthcare, and industrial automation.",
        "related_careers": ["AI Engineer", "Data Scientist", "Data Engineer", "DevOps Engineer"],
        "faqs": [
            {"question": "What is the difference between an MLE and a Data Scientist?", "answer": "Data Scientists spend more time discovering business patterns and formulating models, whereas ML Engineers emphasize software engineering, pipeline reliability, scalability, and automated deployment."}
        ]
    },
    {
        "id": "data-scientist",
        "name": "Data Scientist",
        "category": "Artificial Intelligence & Data",
        "aliases": ["data scientist", "data science", "ds", "analytics scientist", "data scientist analyst"],
        "description": "Combines domain expertise, advanced statistical analysis, and machine learning to uncover hidden patterns and guide strategic business decisions.",
        "responsibilities": [
            "Formulate business questions into statistical hypotheses and analytical frameworks",
            "Perform in-depth exploratory data analysis and build predictive models",
            "Design and analyze A/B tests and randomized controlled trials",
            "Communicate complex technical findings to executive stakeholders through storytelling"
        ],
        "skills": ["Python", "R", "SQL", "Statistics", "Machine Learning", "Data Visualization", "A/B Testing", "Pandas"],
        "technical_skills": {
            "beginner": ["Python & Jupyter", "SQL Queries & Aggregations", "Descriptive Statistics", "Pandas & Matplotlib", "Data Cleaning"],
            "intermediate": ["Inferential Statistics & Hypothesis Testing", "Scikit-Learn", "A/B Testing Design", "Feature Selection", "Tableau/PowerBI"],
            "advanced": ["Causal Inference", "Time Series Forecasting (Prophet/ARIMA)", "Bayesian Modeling", "Advanced NLP/ML", "Big Data (PySpark)"]
        },
        "soft_skills": ["Data Storytelling", "Business Acumen", "Curiosity", "Stakeholder Communication", "Intuitive Problem Framing"],
        "tools": ["Jupyter", "SQL", "Tableau", "Pandas", "Scikit-Learn", "PySpark", "Power BI", "Statsmodels"],
        "education": "Degree in Computer Science, Statistics, Mathematics, Economics, or Data Science. Proven case studies and analysis notebooks count heavily.",
        "certifications": ["IBM Data Science Professional Certificate", "Google Advanced Data Analytics Certificate"],
        "projects": {
            "beginner": [
                {"title": "Exploratory Sales Analysis", "description": "Identify seasonal purchase trends and customer cohorts using a comprehensive retail dataset."},
                {"title": "Loan Default Probability Model", "description": "Predict credit risk using logistic regression with ROC-AUC evaluation and cost-benefit trade-offs."}
            ],
            "intermediate": [
                {"title": "Multi-Variant A/B Test Simulator", "description": "Design an experiment platform that computes sample sizes, p-values, and statistical power."},
                {"title": "Store Revenue Time-Series Forecast", "description": "Forecast 12-month store revenues using SARIMA and Prophet with holiday adjustments."}
            ],
            "advanced": [
                {"title": "Causal Impact Marketing Analysis", "description": "Measure incremental ROI of marketing campaigns using synthetic controls and causal inference."},
                {"title": "Scalable Customer Segmentation with PySpark", "description": "Cluster millions of customer records using PySpark MLlib and RFM analysis."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Math, Statistics & SQL", "description": "Probability distributions, hypothesis tests, and advanced SQL querying.", "duration": "6 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Python Data Wrangling", "description": "Pandas, NumPy, data cleaning, and data storytelling visual libraries.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Statistical Learning & ML", "description": "Supervised, unsupervised, regularization, and model validation techniques.", "duration": "8 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "A/B Testing & Business Analytics", "description": "Experimentation principles, metrics definition, and dashboard design.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Big Data & Advanced Analytics", "description": "PySpark, causal inference, time-series forecasting, and cloud data warehouses.", "duration": "8 Weeks"}
        ],
        "job_titles": ["Junior Data Scientist", "Data Scientist", "Senior Data Scientist", "Lead Data Scientist", "Chief Data Scientist"],
        "career_progression": ["Associate Data Scientist (0-2 yrs)", "Data Scientist (2-5 yrs)", "Senior Data Scientist (5-8 yrs)", "Lead / Principal Data Scientist (8+ yrs)"],
        "salary": {
            "range_inr": "₹7 LPA – ₹32 LPA",
            "range_usd": "$88,000 – $190,000",
            "experience_breakdown": {
                "entry": "₹7–12 LPA ($80k–$105k)",
                "mid": "₹13–24 LPA ($110k–$150k)",
                "senior": "₹25–38+ LPA ($155k–$200k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Strong demand as businesses seek actionable intelligence from rapidly growing corporate and user data repositories.",
        "related_careers": ["Data Analyst", "Machine Learning Engineer", "Business Analyst", "Data Engineer"],
        "faqs": [
            {"question": "Is SQL or Python more important for Data Science?", "answer": "Both are indispensable. SQL extracts and joins data from production databases, while Python performs the statistical modeling, machine learning, and visualization."}
        ]
    },
    {
        "id": "data-analyst",
        "name": "Data Analyst",
        "category": "Artificial Intelligence & Data",
        "aliases": ["data analyst", "da", "bi analyst", "business intelligence analyst", "reporting analyst"],
        "description": "Inspects, cleans, and models data to discover actionable insights, create visual dashboards, and empower operational decision-making.",
        "responsibilities": [
            "Query relational databases and data warehouses to extract key operational metrics",
            "Design and maintain interactive dashboards in Tableau, Power BI, or Looker",
            "Conduct ad-hoc diagnostic analysis to explain sudden performance dips or surges",
            "Cleanse and validate incoming data feeds to ensure data integrity"
        ],
        "skills": ["SQL", "Excel", "Power BI", "Tableau", "Python", "Data Cleaning", "Data Storytelling", "KPI Tracking"],
        "technical_skills": {
            "beginner": ["Advanced Excel (VLOOKUP, XLOOKUP, Pivot Tables)", "Basic SQL (SELECT, WHERE, GROUP BY, ORDER BY)", "Data Cleaning Principles", "Basic Charting"],
            "intermediate": ["Intermediate SQL (JOINs, Window Functions, CTEs)", "Power BI / Tableau Dashboarding", "Python (Pandas, Matplotlib)", "Data Modeling (Star Schema)"],
            "advanced": ["Advanced SQL Optimization", "Automated ETL Scripting", "Statistical Significance Testing", "Data Governance & Data Quality Audits"]
        },
        "soft_skills": ["Attention to Detail", "Communication", "Curiosity", "Business Alignment", "Active Listening"],
        "tools": ["Excel", "SQL Server / PostgreSQL", "Power BI", "Tableau", "Python", "Snowflake", "Looker"],
        "education": "Degree in Business, Information Systems, Mathematics, Economics, or Computer Science. Strong dashboard portfolio often carries significant weight.",
        "certifications": ["Google Data Analytics Professional Certificate", "Microsoft Certified: Power BI Data Analyst Associate"],
        "projects": {
            "beginner": [
                {"title": "Financial KPI Dashboard in Excel", "description": "Interactive corporate performance sheet with dynamic drop-downs and conditional formatting."},
                {"title": "Movie Industry Trends Analysis", "description": "Analyze IMDb data using SQL and build exploratory visualizations on genres and box office revenues."}
            ],
            "intermediate": [
                {"title": "E-Commerce Customer Retention Dashboard", "description": "Build an executive Power BI report tracking monthly recurring revenue, churn, and cohort metrics."},
                {"title": "Supply Chain Bottleneck Analysis", "description": "Analyze fulfillment lead times and supplier delays using SQL window functions."}
            ],
            "advanced": [
                {"title": "Automated Cloud Metric Pipeline", "description": "Python script extracting CRM records daily, loading into Snowflake, and feeding live Tableau reports."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Spreadsheets & Business Fundamentals", "description": "Formulas, pivot tables, data hygiene, and core business metrics.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Relational Databases & SQL", "description": "Data normalization, complex joins, subqueries, and window functions.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "BI Tools & Dashboard Craft", "description": "Power BI or Tableau, DAX calculations, UI layout, and user experience for reports.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Python for Data Analysis", "description": "Pandas, automated report generation, and exploratory scripting.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Junior Data Analyst", "Data Analyst", "Senior Data Analyst", "BI Specialist", "Analytics Manager"],
        "career_progression": ["Junior Data Analyst (0-2 yrs)", "Data Analyst (2-4 yrs)", "Senior Data Analyst (4-7 yrs)", "Analytics Manager / Lead BI Engineer (7+ yrs)"],
        "salary": {
            "range_inr": "₹4.5 LPA – ₹18 LPA",
            "range_usd": "$65,000 – $125,000",
            "experience_breakdown": {
                "entry": "₹4.5–7.5 LPA ($60k–$80k)",
                "mid": "₹8–13 LPA ($85k–$110k)",
                "senior": "₹14–20+ LPA ($115k–$140k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Consistently high demand across banking, retail, healthcare, logistics, and tech startups.",
        "related_careers": ["Data Scientist", "Business Analyst", "Data Engineer", "Product Manager"],
        "faqs": [
            {"question": "How quickly can I transition into a Data Analyst role?", "answer": "With disciplined practice in SQL, Excel, and Power BI/Tableau, many candidates successfully transition within 3 to 6 months with 2-3 polished portfolio projects."}
        ]
    },
    {
        "id": "software-engineer",
        "name": "Software Engineer",
        "category": "Software & Web Development",
        "aliases": ["software engineer", "swe", "software developer", "programmer", "developer", "coding", "software dev"],
        "description": "Applies rigorous computer science principles to design, develop, test, debug, and maintain scalable software applications and systems.",
        "responsibilities": [
            "Write clean, maintainable, modular, and well-tested code",
            "Participate in architecture reviews, code reviews, and technical design discussions",
            "Debug production incidents, profile bottlenecks, and optimize system performance",
            "Collaborate with product managers and QA engineers across agile sprint cycles"
        ],
        "skills": ["Data Structures", "Algorithms", "Python", "Java", "C++", "System Design", "Git", "Clean Code"],
        "technical_skills": {
            "beginner": ["Core Programming (Python/Java/C++)", "Git Version Control", "Basic Data Structures (Arrays, Lists, Maps)", "Unit Testing Basics"],
            "intermediate": ["Algorithms (Sorting, Searching, Dynamic Programming)", "Object-Oriented Design & Design Patterns", "Relational Databases & SQL", "RESTful API Integration"],
            "advanced": ["Distributed System Design", "Microservices Architecture", "Concurrency & Multithreading", "Performance Profiling & Caching (Redis)"]
        },
        "soft_skills": ["Problem Solving", "Collaboration", "Code Empathy", "Time Management", "Constructive Feedback"],
        "tools": ["Git", "VS Code / IntelliJ", "Docker", "Postman", "Linux", "Jira", "GitHub Actions"],
        "education": "Bachelor's degree in Computer Science, IT, or equivalent demonstrable coding mastery through open-source contributions or technical interviews.",
        "certifications": ["AWS Certified Developer - Associate", "Meta Back-End Developer Professional Certificate"],
        "projects": {
            "beginner": [
                {"title": "CLI Task & Habit Manager", "description": "Console tool with persistent SQLite storage, color-coded priority alerts, and unit tests."},
                {"title": "Simple Key-Value Store", "description": "In-memory key-value dictionary with basic serialization to disk and TTL expiration."}
            ],
            "intermediate": [
                {"title": "Distributed Rate Limiter", "description": "Token bucket rate limiter using Redis and FastAPI to protect backend endpoints from DDoS."},
                {"title": "Real-time Notification Service", "description": "Event-driven microservice using WebSockets and message queue to broadcast user alerts."}
            ],
            "advanced": [
                {"title": "High-Throughput URL Shortener", "description": "Scalable URL service handling 10k requests/sec with consistent hashing, Redis cache, and analytics."},
                {"title": "Mini Git Version Control System", "description": "Implement content-addressable storage, blob hashing, trees, and commit histories in Python/Go."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Core Programming & Computer Science", "description": "Syntax, variables, recursion, memory management, and debugging.", "duration": "6 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Data Structures & Algorithms", "description": "Trees, graphs, dynamic programming, sorting, and algorithmic complexity (Big O).", "duration": "8 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Databases & Web APIs", "description": "SQL, relational modeling, building REST APIs, and authentication (JWT).", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Testing, Tooling & DevOps", "description": "Automated unit/integration tests, Docker, CI/CD, and Linux fundamentals.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "High-Level System Design", "description": "Load balancers, caching, database sharding, asynchronous queues, and CAP theorem.", "duration": "8 Weeks"}
        ],
        "job_titles": ["Associate Software Engineer", "Software Development Engineer (SDE I)", "SDE II", "Senior Software Engineer (SDE III)", "Staff Engineer / Architect"],
        "career_progression": ["SDE I (0-2 yrs)", "SDE II (2-5 yrs)", "Senior SDE (5-8 yrs)", "Staff / Principal Engineer (8+ yrs)"],
        "salary": {
            "range_inr": "₹6 LPA – ₹32 LPA",
            "range_usd": "$90,000 – $195,000",
            "experience_breakdown": {
                "entry": "₹6–12 LPA ($85k–$115k)",
                "mid": "₹13–24 LPA ($120k–$160k)",
                "senior": "₹25–40+ LPA ($165k–$220k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Perpetual demand as every global industry relies on software infrastructure, consumer apps, and automation.",
        "related_careers": ["Full Stack Developer", "Backend Developer", "DevOps Engineer", "Cloud Engineer"],
        "faqs": [
            {"question": "How important is LeetCode for software engineering?", "answer": "For tier-1 tech firms and product companies, data structures and algorithms practice is standard during technical screening. For smaller startups and agencies, practical project architecture and code quality carry more weight."}
        ]
    },
    {
        "id": "full-stack-developer",
        "name": "Full Stack Developer",
        "category": "Software & Web Development",
        "aliases": ["full stack developer", "full stack", "fullstack", "full-stack developer", "fullstack dev"],
        "description": "Architects and constructs both the client-facing user interface and server-side logic, database schemas, and API integrations of modern web applications.",
        "responsibilities": [
            "Build responsive, modern UI components with React/Vue/Next.js",
            "Design, implement, and secure server-side REST and GraphQL APIs",
            "Architect database schemas (PostgreSQL, MongoDB) and write performant queries",
            "Manage end-to-end deployment, containerization, and monitoring"
        ],
        "skills": ["JavaScript", "TypeScript", "React", "Node.js", "Python", "SQL", "Tailwind CSS", "REST APIs"],
        "technical_skills": {
            "beginner": ["HTML5 semantic markup", "Modern CSS & Flexbox/Grid", "JavaScript ES6+", "Git & GitHub basics"],
            "intermediate": ["TypeScript", "React (Hooks, Context, State)", "Node.js / Express or FastAPI", "PostgreSQL / MongoDB", "Tailwind CSS"],
            "advanced": ["Full-Stack Frameworks (Next.js)", "Authentication (OAuth2/JWT/Sessions)", "WebSockets / Real-time", "Docker & Cloud Deployments", "CI/CD & Testing (Jest/Playwright)"]
        },
        "soft_skills": ["Versatility", "Ownership", "Product Intuition", "Resourcefulness", "Empathy for End-Users"],
        "tools": ["VS Code", "React", "Next.js", "Tailwind CSS", "Node.js", "PostgreSQL", "Docker", "Vite"],
        "education": "Degree in Computer Science or self-taught / coding bootcamp graduate with full-stack deployed web applications.",
        "certifications": ["Meta Front-End & Back-End Developer Certificates", "AWS Certified Cloud Practitioner"],
        "projects": {
            "beginner": [
                {"title": "Personal Portfolio & Blog", "description": "Responsive personal site with dark mode, markdown blog posts, and contact form handling."},
                {"title": "Recipe Explorer App", "description": "Search meals using an external API with favorite bookmarking and responsive grid layout."}
            ],
            "intermediate": [
                {"title": "Full-Stack Project Management Board", "description": "Trello clone with drag-and-drop cards, user login, PostgreSQL backend, and real-time board updates."},
                {"title": "E-Commerce Storefront with Stripe", "description": "Product catalog, shopping cart, checkout flow with Stripe webhooks, and order history."}
            ],
            "advanced": [
                {"title": "Multi-Tenant SaaS Application", "description": "Subscription SaaS with team workspaces, role-based access control, analytics dashboard, and automated billing."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Web Foundations", "description": "HTML5, CSS3, modern JavaScript (ES6+), and responsive design principles.", "duration": "6 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Frontend React Ecosystem", "description": "React components, hooks, state management, Tailwind CSS, and Vite tooling.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Server & Database Architecture", "description": "Node.js/FastAPI, RESTful APIs, relational databases (PostgreSQL), and ORMs.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Full-Stack Integration & Auth", "description": "Next.js, authentication protocols, serverless functions, and state hydration.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "DevOps, Security & Scale", "description": "Dockerizing apps, cloud deployment (Vercel/AWS), caching, and end-to-end testing.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Junior Full Stack Developer", "Full Stack Engineer", "Senior Full Stack Engineer", "Full Stack Tech Lead", "Director of Engineering"],
        "career_progression": ["Junior Full Stack (0-2 yrs)", "Full Stack Developer (2-5 yrs)", "Senior Full Stack (5-8 yrs)", "Full Stack Architect / Lead (8+ yrs)"],
        "salary": {
            "range_inr": "₹5.5 LPA – ₹28 LPA",
            "range_usd": "$85,000 – $175,000",
            "experience_breakdown": {
                "entry": "₹5.5–10 LPA ($75k–$100k)",
                "mid": "₹11–20 LPA ($105k–$145k)",
                "senior": "₹21–32+ LPA ($150k–$190k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Tremendous demand, particularly in early-stage startups and dynamic product teams where agility and end-to-end execution are prized.",
        "related_careers": ["Frontend Developer", "Backend Developer", "Software Engineer", "Web Developer"],
        "faqs": [
            {"question": "Should I master frontend or backend first?", "answer": "Start with frontend fundamentals (HTML, CSS, JS, React) to get immediate visual feedback on your work, then expand into server logic and databases."}
        ]
    },
    {
        "id": "frontend-developer",
        "name": "Frontend Developer",
        "category": "Software & Web Development",
        "aliases": ["frontend developer", "front end developer", "front-end developer", "frontend", "ui developer", "client engineer", "react developer"],
        "description": "Specializes in building captivating, fast, accessible, and intuitive user interfaces that run flawlessly across modern web browsers and devices.",
        "responsibilities": [
            "Implement pixel-perfect, accessible user interfaces following design systems",
            "Optimize web applications for peak Core Web Vitals performance and responsiveness",
            "Manage client-side state, cache synchronization, and real-time UI updates",
            "Ensure cross-browser compatibility and strict adherence to W3C accessibility guidelines (WCAG)"
        ],
        "skills": ["JavaScript", "TypeScript", "React", "HTML5", "CSS3", "Tailwind CSS", "Next.js", "Web Performance"],
        "technical_skills": {
            "beginner": ["Semantic HTML", "Modern CSS (Flexbox, Grid, Media Queries)", "JavaScript ES6+", "DOM Manipulation", "Browser DevTools"],
            "intermediate": ["TypeScript", "React (Component lifecycle, custom hooks)", "Tailwind CSS", "REST / GraphQL fetching", "State Management (Zustand/Redux)"],
            "advanced": ["Micro-frontends / Monorepos", "Web Performance Optimization (SSR, SSG, Code Splitting)", "Animation Libraries (Framer Motion)", "Accessibility (ARIA, Keyboard Nav)", "Testing (Vitest, Playwright)"]
        },
        "soft_skills": ["Visual Craft", "User Empathy", "Design Sensibility", "Attention to Micro-Interactions", "Communication with Designers"],
        "tools": ["VS Code", "Chrome DevTools", "Figma", "Tailwind CSS", "React", "Vite", "Framer Motion", "Playwright"],
        "education": "Computer Science degree, graphic/interactive design degree, or self-directed project portfolio.",
        "certifications": ["Meta Front-End Developer Professional Certificate", "W3Cx Frontend Web Developer"],
        "projects": {
            "beginner": [
                {"title": "Responsive Product Landing Page", "description": "High-converting single-page landing site with accessible hamburger menu and theme toggle."},
                {"title": "Interactive Quiz App", "description": "Dynamic multi-step quiz with immediate feedback, score tracking, and local storage state."}
            ],
            "intermediate": [
                {"title": "Crypto & Stock Market Dashboard", "description": "Live financial dashboard using WebSocket tickers, interactive charts, and search filtering."},
                {"title": "Component Design System", "description": "Reusable UI library (Buttons, Modals, Inputs, Tooltips) documented in Storybook with full keyboard support."}
            ],
            "advanced": [
                {"title": "Collaborative Canvas Drawing App", "description": "Real-time whiteboard using HTML5 Canvas, WebSockets, undo/redo stacks, and SVG export."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Web Core & Styling", "description": "HTML5, modern CSS layouts, responsive design, and CSS variables.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "JavaScript Deep Dive", "description": "Asynchronous JS, Promises, Fetch API, closures, and DOM events.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "React & Modern UI Frameworks", "description": "React fundamentals, hooks, TypeScript, and Tailwind CSS utility styling.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "State, Routing & Data Fetching", "description": "React Router, TanStack Query, caching, and form validation libraries.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Performance, A11y & Motion", "description": "Lighthouse audits, WCAG compliance, Framer Motion transitions, and automated testing.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Junior Frontend Developer", "Frontend Engineer", "Senior Frontend Engineer", "UI Architecture Lead", "Principal Frontend Architect"],
        "career_progression": ["Associate Frontend Developer (0-2 yrs)", "Frontend Developer (2-5 yrs)", "Senior Frontend Engineer (5-8 yrs)", "Staff / UI Architect (8+ yrs)"],
        "salary": {
            "range_inr": "₹5 LPA – ₹26 LPA",
            "range_usd": "$80,000 – $165,000",
            "experience_breakdown": {
                "entry": "₹5–9.5 LPA ($70k–$95k)",
                "mid": "₹10–18 LPA ($100k–$135k)",
                "senior": "₹19–30+ LPA ($140k–$180k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "High sustained demand as consumer expectations for sleek, instantaneous web interfaces continue to accelerate.",
        "related_careers": ["UI/UX Designer", "Full Stack Developer", "Web Developer", "Mobile App Developer"],
        "faqs": [
            {"question": "Is TypeScript required for modern frontend roles?", "answer": "Yes. Most production React and Next.js teams require TypeScript to prevent runtime errors and ensure code maintainability across teams."}
        ]
    },
    {
        "id": "backend-developer",
        "name": "Backend Developer",
        "category": "Software & Web Development",
        "aliases": ["backend developer", "back end developer", "back-end developer", "backend", "api developer", "server developer"],
        "description": "Constructs the invisible server-side engine: designing secure databases, building high-throughput APIs, and orchestrating business logic and integrations.",
        "responsibilities": [
            "Architect and expose reliable, documented RESTful and GraphQL APIs",
            "Design normalized and denormalized database schemas and optimize queries",
            "Implement bulletproof user authentication, authorization, and rate limiting",
            "Manage background job workers, message queues, and cache layers"
        ],
        "skills": ["Python", "Node.js", "Java", "Go", "PostgreSQL", "Redis", "Docker", "REST APIs"],
        "technical_skills": {
            "beginner": ["Backend Language (Python/Node/Java/Go)", "HTTP Protocol & Status Codes", "Basic SQL (CRUD operations)", "Git Version Control"],
            "intermediate": ["FastAPI / Express / Spring Boot", "Relational Database Design (PostgreSQL)", "Authentication (JWT, OAuth2, Password Hashing)", "Redis Caching", "Docker Basics"],
            "advanced": ["Message Queues (RabbitMQ/Kafka)", "Microservices Architecture", "Database Sharding & Replication", "Observability (Prometheus, OpenTelemetry)", "Load Balancing & Security (CORS, CSRF, TLS)"]
        },
        "soft_skills": ["Architectural Thinking", "Security Consciousness", "Attention to Reliability", "Collaborative Mindset"],
        "tools": ["PostgreSQL", "Docker", "Redis", "Postman", "Linux", "FastAPI", "Kafka", "Datadog"],
        "education": "Degree in Computer Science, Information Technology, or demonstrable backend API portfolio with database schema designs.",
        "certifications": ["AWS Certified Developer - Associate", "MongoDB Certified Developer Associate"],
        "projects": {
            "beginner": [
                {"title": "Bookstore Inventory API", "description": "CRUD API with SQLite, input validation with Pydantic, and Swagger documentation."},
                {"title": "User Authentication Microservice", "description": "JWT-based signup/login system with password salting/hashing and email token verification."}
            ],
            "intermediate": [
                {"title": "Ticket Booking Concurrency Engine", "description": "Cinema booking API preventing double-booking using database transactions and Redis distributed locks."},
                {"title": "Real-time Chat Server", "description": "WebSocket-based chat backend with room channels, message persistence, and read receipts."}
            ],
            "advanced": [
                {"title": "Event-Driven Order Processing System", "description": "Microservice architecture using Apache Kafka to coordinate order placement, payments, and delivery notifications."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Programming & Server Basics", "description": "Core language fundamentals, HTTP protocols, file I/O, and environment configuration.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Databases & Querying", "description": "PostgreSQL, schema migrations, foreign keys, indexing, and connection pools.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "API Design & Security", "description": "Building RESTful endpoints, request validation, authentication, and error handling.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Caching & Background Queues", "description": "Redis caching strategies, Celery/BullMQ worker queues, and Docker containerization.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Scalability & Distributed Systems", "description": "Microservices, message brokers (Kafka), database replication, and system observability.", "duration": "8 Weeks"}
        ],
        "job_titles": ["Junior Backend Developer", "Backend Engineer", "Senior Backend Engineer", "Lead Systems Architect", "Principal Backend Architect"],
        "career_progression": ["Associate Backend Developer (0-2 yrs)", "Backend Engineer (2-5 yrs)", "Senior Backend Engineer (5-8 yrs)", "Staff / Principal Systems Engineer (8+ yrs)"],
        "salary": {
            "range_inr": "₹6 LPA – ₹30 LPA",
            "range_usd": "$88,000 – $180,000",
            "experience_breakdown": {
                "entry": "₹6–11 LPA ($75k–$105k)",
                "mid": "₹12–22 LPA ($110k–$150k)",
                "senior": "₹23–35+ LPA ($155k–$195k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Crucial and steady demand; every mobile, web, and IoT client needs secure, performant server logic.",
        "related_careers": ["Software Engineer", "Full Stack Developer", "Database Administrator", "DevOps Engineer"],
        "faqs": [
            {"question": "Which language is best for backend development in 2026?", "answer": "Python (FastAPI) and Node.js (TypeScript) dominate startups and AI services; Go is expanding rapidly for microservices; Java (Spring Boot) and C# (.NET) remain enterprise standards."}
        ]
    },
    {
        "id": "web-developer",
        "name": "Web Developer",
        "category": "Software & Web Development",
        "aliases": ["web developer", "web dev", "website developer", "web programmer"],
        "description": "Constructs, maintains, and optimizes high-performance websites, client portals, and e-commerce platforms.",
        "responsibilities": [
            "Convert wireframes and mockups into responsive, accessible websites",
            "Integrate third-party APIs, analytics trackers, and payment gateways",
            "Ensure cross-browser compatibility and rapid page load speeds",
            "Manage website hosting, DNS records, and content management systems"
        ],
        "skills": ["HTML5", "CSS3", "JavaScript", "WordPress", "Tailwind CSS", "SEO", "Responsive Design", "PHP"],
        "technical_skills": {
            "beginner": ["HTML5 semantic tags", "CSS styling & media queries", "Basic JavaScript", "Web hosting basics"],
            "intermediate": ["Responsive frameworks (Tailwind/Bootstrap)", "CMS customization (WordPress/Shopify)", "DOM manipulation & Fetch API", "Technical SEO"],
            "advanced": ["Modern JS frameworks", "Web speed optimization (CDN, image compression)", "Server management & DNS", "E-commerce integrations"]
        },
        "soft_skills": ["Client Communication", "Visual Detail", "Deadline Discipline", "Multitasking"],
        "tools": ["VS Code", "WordPress", "Tailwind CSS", "Figma", "cPanel / Vercel", "Google Lighthouse"],
        "education": "High school diploma or degree in any discipline with a portfolio of live websites.",
        "certifications": ["Meta Front-End Developer Certificate", "HubSpot Inbound Marketing"],
        "projects": {
            "beginner": [
                {"title": "Local Business Showcase Website", "description": "Mobile-optimized multi-page site with Google Maps embed and booking inquiry form."}
            ],
            "intermediate": [
                {"title": "Custom WordPress Theme", "description": "Bespoke WordPress theme coded from scratch with custom post types and ACF fields."}
            ],
            "advanced": [
                {"title": "Headless E-Commerce Portal", "description": "Shopify storefront connected to Next.js frontend with sub-second page transitions."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Foundations", "description": "HTML, CSS, and basic site hosting.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Interactive JavaScript", "description": "DOM events, forms, and responsive interactions.", "duration": "4 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Styling & CMS", "description": "Tailwind CSS, WordPress or Shopify setup and customization.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Advanced", "title": "Performance & SEO", "description": "Core Web Vitals, metadata, caching, and client delivery.", "duration": "4 Weeks"}
        ],
        "job_titles": ["Junior Web Developer", "Web Developer", "Senior Web Developer", "Web Production Lead"],
        "career_progression": ["Junior Web Developer (0-2 yrs)", "Web Developer (2-4 yrs)", "Senior Web Developer (4-7 yrs)", "Lead Web Architect (7+ yrs)"],
        "salary": {
            "range_inr": "₹4 LPA – ₹16 LPA",
            "range_usd": "$55,000 – $115,000",
            "experience_breakdown": {
                "entry": "₹4–7 LPA ($50k–$70k)",
                "mid": "₹7.5–12 LPA ($75k–$95k)",
                "senior": "₹13–18+ LPA ($100k–$125k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Broad and constant demand across marketing agencies, small-to-medium businesses, and e-commerce brands.",
        "related_careers": ["Frontend Developer", "Full Stack Developer", "UI/UX Designer"],
        "faqs": [
            {"question": "How does Web Development differ from Frontend Development?", "answer": "Web Developers typically build content websites, marketing portals, and CMS integrations, while Frontend Developers build complex, stateful web software applications like Slack or Figma."}
        ]
    },
    {
        "id": "mobile-app-developer",
        "name": "Mobile App Developer",
        "category": "Software & Web Development",
        "aliases": ["mobile app developer", "mobile developer", "app developer", "ios developer", "flutter developer", "react native developer"],
        "description": "Engineers native and cross-platform applications for iOS and Android devices, focusing on touch ergonomics, battery efficiency, and smooth animations.",
        "responsibilities": [
            "Develop, test, and release consumer-grade apps for iOS and Android",
            "Integrate mobile hardware capabilities (Camera, GPS, Bluetooth, Push Notifications)",
            "Optimize app memory footprints, startup times, and offline local synchronization",
            "Manage App Store and Google Play Store submission and review processes"
        ],
        "skills": ["Flutter", "React Native", "Kotlin", "Swift", "Mobile UI", "REST APIs", "SQLite", "Firebase"],
        "technical_skills": {
            "beginner": ["Dart or JavaScript/TypeScript or Kotlin", "Mobile Layout Principles", "Stateful UI widgets", "Git basics"],
            "intermediate": ["State Management (Bloc, Provider, Redux)", "REST API & JSON Parsing", "Local Persistence (SQLite, Room, CoreData)", "Firebase Auth & Push Notifications"],
            "advanced": ["Native Device Bridges & Custom Plugins", "Performance Profiling (Frame Drops/Jank)", "Offline-First Sync Engines", "CI/CD (Fastlane) & App Store Compliance"]
        },
        "soft_skills": ["Ergonomic Empathy", "Attention to Touch States", "Resilience to Platform Shifts", "User Centricity"],
        "tools": ["Android Studio", "Xcode", "Flutter", "React Native", "Firebase", "Postman", "Figma"],
        "education": "Degree in Computer Science, Software Engineering, or portfolio of published apps on Google Play or Apple App Store.",
        "certifications": ["Google Associate Android Developer", "Meta React Native Specialization"],
        "projects": {
            "beginner": [
                {"title": "Habit Tracker with Local Storage", "description": "Daily streak tracker with interactive checkmarks and local database persistence."}
            ],
            "intermediate": [
                {"title": "Weather & Air Quality App", "description": "GPS-enabled weather app with hourly forecasts, animated weather conditions, and cached offline view."}
            ],
            "advanced": [
                {"title": "Ride-Sharing Driver & Rider App", "description": "Real-time location tracking using WebSockets, Google Maps SDK, routing, and simulated payments."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Language & Mobile Basics", "description": "Dart/Kotlin/Swift syntax, screen navigation, and layout widgets.", "duration": "6 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Data & Backend Integration", "description": "Connecting to REST APIs, handling network loading, and JSON serialization.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "State & Local Storage", "description": "Advanced state management architecture, offline SQLite/Room databases.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Device Hardware & Notifications", "description": "Location services, camera access, push notifications, and background tasks.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Store Deployment & Tuning", "description": "Profiling animations (60fps), automated builds with Fastlane, and store publishing.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Junior Mobile Developer", "Mobile Engineer", "Senior Mobile Engineer", "Mobile Tech Lead", "Head of Mobile"],
        "career_progression": ["Associate Mobile Developer (0-2 yrs)", "Mobile Engineer (2-5 yrs)", "Senior Mobile Engineer (5-8 yrs)", "Principal Mobile Architect (8+ yrs)"],
        "salary": {
            "range_inr": "₹5.5 LPA – ₹26 LPA",
            "range_usd": "$82,000 – $165,000",
            "experience_breakdown": {
                "entry": "₹5.5–10 LPA ($70k–$95k)",
                "mid": "₹11–19 LPA ($100k–$135k)",
                "senior": "₹20–32+ LPA ($140k–$180k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Strong global demand as smartphones remain the primary computing device for billions of consumers.",
        "related_careers": ["Android Developer", "Frontend Developer", "Software Engineer", "UI/UX Designer"],
        "faqs": [
            {"question": "Should I learn Flutter or React Native or Native?", "answer": "Flutter and React Native allow you to target both iOS and Android simultaneously with one codebase, making them great for job opportunities. Native (Swift/Kotlin) is preferred by high-performance apps with deep OS hooks."}
        ]
    },
    {
        "id": "android-developer",
        "name": "Android Developer",
        "category": "Software & Web Development",
        "aliases": ["android developer", "android engineer", "android programmer", "android dev"],
        "description": "Crafts high-performance Android smartphone, tablet, and TV applications using modern Kotlin and Jetpack Compose.",
        "responsibilities": [
            "Build modern Android user interfaces with Jetpack Compose",
            "Implement robust MVVM / MVI architectural patterns with Android Jetpack",
            "Manage background tasks with WorkManager and local caching with Room",
            "Diagnose memory leaks, ANRs (Application Not Responding), and optimize APK size"
        ],
        "skills": ["Kotlin", "Jetpack Compose", "Android SDK", "Coroutines & Flow", "Room DB", "Dagger Hilt", "Retrofit", "Git"],
        "technical_skills": {
            "beginner": ["Kotlin basics & OOP", "Jetpack Compose UI basics", "Activities & Fragments lifecycle", "Git"],
            "intermediate": ["Kotlin Coroutines & Flow", "MVVM architecture", "Room SQLite database", "Retrofit HTTP client", "Hilt dependency injection"],
            "advanced": ["Custom Compose Canvas rendering", "Modular architecture (Clean Architecture)", "WorkManager background sync", "Profiling with Android Profiler"]
        },
        "soft_skills": ["Attention to Material Design", "System Constraint Awareness", "Curiosity", "Thorough Testing"],
        "tools": ["Android Studio", "Kotlin", "Gradle", "Jetpack Compose", "Postman", "LeakCanary"],
        "education": "Bachelor's in CS/IT or a showcase of published Android apps on Google Play.",
        "certifications": ["Google Associate Android Developer Certification"],
        "projects": {
            "beginner": [
                {"title": "Note-Taking App with Compose & Room", "description": "Markdown notes with search, tagging, and offline Room database persistence."}
            ],
            "intermediate": [
                {"title": "Podcast Streaming Client", "description": "ExoPlayer audio streaming with background service playback and lockscreen media controls."}
            ],
            "advanced": [
                {"title": "Offline-First Fitness Tracker", "description": "Sensors and GPS step tracking, daily analytics charts, and background cloud sync via WorkManager."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Kotlin Foundations", "description": "Syntax, lambdas, null-safety, collections, and object-oriented principles.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Modern UI with Jetpack Compose", "description": "Declarative layouts, modifiers, state hoisting, and Material 3 theming.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Architecture & Networking", "description": "MVVM, Coroutines, Flow, Retrofit REST client, and JSON deserialization.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Persistence & Dependency Injection", "description": "Room Database, Hilt DI, DataStore preferences, and navigation graphs.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Quality, Publishing & Advanced OS", "description": "Unit tests, LeakCanary memory profiling, ProGuard rules, and Play Store rollout.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Junior Android Developer", "Android Engineer", "Senior Android Engineer", "Android Lead", "Staff Android Architect"],
        "career_progression": ["Associate Android Developer (0-2 yrs)", "Android Engineer (2-5 yrs)", "Senior Android Engineer (5-8 yrs)", "Principal Android Architect (8+ yrs)"],
        "salary": {
            "range_inr": "₹5 LPA – ₹25 LPA",
            "range_usd": "$80,000 – $160,000",
            "experience_breakdown": {
                "entry": "₹5–9.5 LPA ($70k–$95k)",
                "mid": "₹10–18 LPA ($100k–$130k)",
                "senior": "₹19–30+ LPA ($135k–$175k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Solid demand globally, fueled by Android's dominant market share across developing and enterprise markets.",
        "related_careers": ["Mobile App Developer", "Frontend Developer", "Software Engineer"],
        "faqs": [
            {"question": "Should I learn Java or Kotlin for Android?", "answer": "Kotlin is the official and overwhelmingly preferred language for modern Android development. Google recommends Compose + Kotlin exclusively for new applications."}
        ]
    },
    {
        "id": "cybersecurity-analyst",
        "name": "Cybersecurity Analyst",
        "category": "Cybersecurity & Systems",
        "aliases": ["cybersecurity analyst", "cyber security", "cybersecurity", "security analyst", "infosec", "soc analyst", "ethical hacker"],
        "description": "Guards digital assets, networks, systems, and identities by monitoring vulnerabilities, analyzing attack surfaces, and executing rapid incident response.",
        "responsibilities": [
            "Monitor enterprise SIEM consoles for unauthorized access and suspicious anomalies",
            "Perform vulnerability assessments and assist in penetration testing routines",
            "Formulate and lead incident response procedures during security breaches",
            "Enforce security baselines, zero-trust network access, and compliance policies"
        ],
        "skills": ["Networking", "Linux", "SIEM (Splunk)", "Wireshark", "Python", "Vulnerability Assessment", "Firewalls", "Incident Response"],
        "technical_skills": {
            "beginner": ["TCP/IP & OSI Model", "Linux Command Line", "Basic Cryptography (Symmetric/Asymmetric/Hashes)", "Security Principles (CIA Triad)"],
            "intermediate": ["Network Packet Analysis (Wireshark)", "SIEM Tooling (Splunk/ELK)", "Vulnerability Scanning (Nessus)", "Scripting with Python & Bash", "Endpoint Detection & Response (EDR)"],
            "advanced": ["Malware Triage & Reverse Engineering", "Threat Hunting & ATT&CK Framework Mapping", "Cloud Security (AWS/Azure IAM & GuardDuty)", "Digital Forensics & Incident Response (DFIR)"]
        },
        "soft_skills": ["Integrity", "Investigative Curiosity", "Composure Under Pressure", "Clear Reporting", "Adversarial Thinking"],
        "tools": ["Wireshark", "Splunk", "Nmap", "Burp Suite", "Nessus", "Metasploit", "Kali Linux", "Snort"],
        "education": "Degree in Cybersecurity, Computer Science, IT, or industry-recognized hands-on certifications.",
        "certifications": ["CompTIA Security+", "Certified Ethical Hacker (CEH)", "CompTIA CySA+", "GIAC Certified Incident Handler (GCIH)"],
        "projects": {
            "beginner": [
                {"title": "Home Lab Network Intrusion Detection", "description": "Set up a virtual home lab with Snort or Suricata to detect simulated port scans and malicious packets."}
            ],
            "intermediate": [
                {"title": "SOC Log Monitoring Pipeline", "description": "Ingest Linux syslog and Windows Event logs into an ELK stack with custom detection alerts for brute-force logins."}
            ],
            "advanced": [
                {"title": "Automated Phishing Analysis Tool", "description": "Python CLI parsing email headers, evaluating SPF/DKIM/DMARC records, and sandboxing URLs via VirusTotal API."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Networking & OS Foundations", "description": "IP addressing, subnets, DNS, routing, Linux command line, and Windows administration.", "duration": "6 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Security Core Concepts", "description": "Threat actors, malware types, authentication protocols, and cryptography.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Defensive Tools & SIEM", "description": "Configuring Splunk, analyzing network PCAPs with Wireshark, and firewall rule creation.", "duration": "8 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Incident Handling & Hunting", "description": "MITRE ATT&CK framework, forensic triage, and tabletop incident response simulations.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Cloud Security & Ethical Hacking", "description": "AWS/Azure cloud security, web app vulnerability probing (OWASP Top 10), and reporting.", "duration": "8 Weeks"}
        ],
        "job_titles": ["SOC Analyst Tier 1", "Cybersecurity Analyst", "Senior Security Engineer", "Threat Hunter", "Chief Information Security Officer (CISO)"],
        "career_progression": ["Tier 1 SOC Analyst (0-2 yrs)", "Cybersecurity Analyst (2-5 yrs)", "Senior Security Engineer / Incident Handler (5-8 yrs)", "Security Architect / CISO (8+ yrs)"],
        "salary": {
            "range_inr": "₹5 LPA – ₹24 LPA",
            "range_usd": "$78,000 – $155,000",
            "experience_breakdown": {
                "entry": "₹5–9 LPA ($65k–$90k)",
                "mid": "₹10–17 LPA ($95k–$130k)",
                "senior": "₹18–28+ LPA ($135k–$175k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Extraordinarily high demand with a recognized global talent shortage across government, finance, and enterprise sectors.",
        "related_careers": ["Network Engineer", "Cloud Engineer", "DevOps Engineer", "Database Administrator"],
        "faqs": [
            {"question": "Can I get into cybersecurity without coding?", "answer": "You can start in a SOC monitoring alerts with strong networking and OS fundamentals, but learning Python and Bash scripting becomes crucial for automating investigations and threat analysis as you advance."}
        ]
    },
    {
        "id": "cloud-engineer",
        "name": "Cloud Engineer",
        "category": "Cloud & Infrastructure",
        "aliases": ["cloud engineer", "cloud architect", "cloud developer", "aws engineer", "azure engineer"],
        "description": "Architects, provisions, automates, and optimizes multi-cloud and hybrid infrastructure ensuring security, high availability, and cost efficiency.",
        "responsibilities": [
            "Provision cloud infrastructure using Infrastructure as Code (Terraform, CloudFormation)",
            "Architect high-availability, fault-tolerant VPC networks and compute clusters",
            "Implement IAM least-privilege security policies, secrets vaults, and encryption",
            "Monitor cloud expenditures and execute FinOps cost optimization strategies"
        ],
        "skills": ["AWS", "Azure", "Terraform", "Linux", "Docker", "Networking", "Kubernetes", "Python"],
        "technical_skills": {
            "beginner": ["Linux administration", "Networking (VPC, Subnets, Route Tables)", "Cloud Core (EC2, S3, IAM)", "Git"],
            "intermediate": ["Infrastructure as Code (Terraform)", "Serverless (AWS Lambda, API Gateway)", "Containerization (Docker)", "Cloud Databases (RDS, DynamoDB)"],
            "advanced": ["Kubernetes (EKS/AKS)", "Multi-Region Architecture & Disaster Recovery", "Cloud Security & Compliance", "FinOps & Cost Architecture"]
        },
        "soft_skills": ["Risk Assessment", "Methodical Planning", "Cross-team Enablement", "Cost Consciousness"],
        "tools": ["AWS", "Azure", "Terraform", "Docker", "Kubernetes", "Linux", "Datadog", "Ansible"],
        "education": "Degree in Computer Science, IT, or proven cloud certifications backed by GitHub Terraform modules.",
        "certifications": ["AWS Certified Solutions Architect - Associate", "Microsoft Certified: Azure Administrator Associate", "HashiCorp Certified: Terraform Associate"],
        "projects": {
            "beginner": [
                {"title": "Automated Static Site with S3 & CloudFront", "description": "Host an SSL-secured custom domain website on AWS with global edge caching and automated deploy."}
            ],
            "intermediate": [
                {"title": "Terraform Multi-Tier Cloud Architecture", "description": "Spin up a production VPC, public/private subnets, Auto-Scaling EC2 instances, and an RDS Postgres DB."}
            ],
            "advanced": [
                {"title": "Serverless Microservice Event Pipeline", "description": "Asynchronous data pipeline using AWS EventBridge, SQS queues, Lambda workers, and DynamoDB."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Linux & Networking Foundations", "description": "Command line, bash scripting, SSH, DNS, and IP CIDR blocks.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Cloud Provider Essentials", "description": "Compute, storage, IAM roles, security groups, and object storage.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Infrastructure as Code", "description": "Terraform syntax, state management, modules, and parameterization.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Containers & Cloud Networking", "description": "Docker images, ECS/EKS clusters, Application Load Balancers, and VPC peering.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Enterprise Architecture & Governance", "description": "Multi-account AWS Organizations, compliance logging, FinOps, and DR strategies.", "duration": "8 Weeks"}
        ],
        "job_titles": ["Junior Cloud Engineer", "Cloud Engineer", "Senior Cloud Architect", "Principal Cloud Engineer", "VP of Cloud Infrastructure"],
        "career_progression": ["Associate Cloud Engineer (0-2 yrs)", "Cloud Engineer (2-5 yrs)", "Senior Cloud Architect (5-8 yrs)", "Principal Cloud Architect (8+ yrs)"],
        "salary": {
            "range_inr": "₹6.5 LPA – ₹32 LPA",
            "range_usd": "$90,000 – $185,000",
            "experience_breakdown": {
                "entry": "₹6.5–11 LPA ($80k–$105k)",
                "mid": "₹12–22 LPA ($110k–$150k)",
                "senior": "₹23–36+ LPA ($155k–$200k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Consistently robust demand as legacy enterprises migrate workloads to hybrid and multi-cloud architectures.",
        "related_careers": ["DevOps Engineer", "Software Engineer", "Cybersecurity Analyst", "Database Administrator"],
        "faqs": [
            {"question": "Should I learn AWS or Azure first?", "answer": "AWS has the largest overall market share, while Azure has massive adoption in enterprise and Fortune 500 environments. Learning either one deeply makes picking up the other straightforward."}
        ]
    },
    {
        "id": "devops-engineer",
        "name": "DevOps Engineer",
        "category": "Cloud & Infrastructure",
        "aliases": ["devops engineer", "devops", "sre", "site reliability engineer", "platform engineer", "infrastructure engineer"],
        "description": "Unifies software development and IT operations by automating CI/CD pipelines, orchestrating containers, and guaranteeing system reliability and uptime.",
        "responsibilities": [
            "Build and maintain robust CI/CD pipelines for automated testing and zero-downtime deployment",
            "Orchestrate container workloads at scale using Kubernetes clusters",
            "Implement deep system observability, alerting, and automated failover mechanisms",
            "Drive developer velocity by engineering self-service internal developer platforms (IDP)"
        ],
        "skills": ["Linux", "Docker", "Kubernetes", "CI/CD (GitHub Actions/Jenkins)", "Terraform", "Prometheus", "Git", "Python/Bash"],
        "technical_skills": {
            "beginner": ["Linux OS internals", "Git workflows & branching", "Bash scripting", "Basic Docker containerization"],
            "intermediate": ["CI/CD pipeline authoring (GitHub Actions)", "Kubernetes (Pods, Deployments, Services, Ingress)", "Terraform IaC", "Monitoring (Prometheus & Grafana)"],
            "advanced": ["GitOps (ArgoCD / Flux)", "Service Meshes (Istio)", "Chaos Engineering & SLA/SLO engineering", "Production Incident On-Call Leadership"]
        },
        "soft_skills": ["Calm Under Fire", "Automation Instinct", "Empathy for Developers", "Relentless Focus on Reliability"],
        "tools": ["Docker", "Kubernetes", "GitHub Actions", "Terraform", "ArgoCD", "Prometheus", "Grafana", "Helm"],
        "education": "Degree in Computer Science, IT, or equivalent experience managing production infrastructure.",
        "certifications": ["Certified Kubernetes Administrator (CKA)", "AWS Certified DevOps Engineer - Professional"],
        "projects": {
            "beginner": [
                {"title": "Multi-Stage Dockerized Web App", "description": "Package a Python FastAPI app into a minimal multi-stage Alpine Docker container."}
            ],
            "intermediate": [
                {"title": "Automated GitHub Actions CI/CD Pipeline", "description": "Lint, test, build Docker image, push to registry, and trigger staging deployment on main branch push."}
            ],
            "advanced": [
                {"title": "Production Kubernetes Cluster with GitOps", "description": "Deploy an EKS/K3s cluster managed declaratively via ArgoCD with automated canary rollouts and Prometheus alerts."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Linux, Git & Scripting", "description": "Shell commands, systemd services, SSH, and Python/Bash automation.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Containerization with Docker", "description": "Dockerfile optimization, multi-stage builds, container networking, and Docker Compose.", "duration": "4 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "CI/CD Automation", "description": "Automating test runs, security scanning, artifact publishing with GitHub Actions.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Kubernetes Orchestration", "description": "Deployments, Helm charts, stateful sets, ingress controllers, and config maps.", "duration": "8 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "GitOps, Observability & SRE", "description": "ArgoCD GitOps, Prometheus metrics, Grafana dashboards, and error budgets.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Junior DevOps Engineer", "DevOps Engineer", "Senior SRE (Site Reliability Engineer)", "Platform Architect", "Head of Infrastructure"],
        "career_progression": ["Associate DevOps Engineer (0-2 yrs)", "DevOps Engineer (2-5 yrs)", "Senior SRE / Platform Engineer (5-8 yrs)", "Principal SRE / Platform Lead (8+ yrs)"],
        "salary": {
            "range_inr": "₹7 LPA – ₹34 LPA",
            "range_usd": "$92,000 – $190,000",
            "experience_breakdown": {
                "entry": "₹7–12 LPA ($85k–$110k)",
                "mid": "₹13–24 LPA ($115k–$155k)",
                "senior": "₹25–38+ LPA ($160k–$210k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Consistently one of the highest-paying, highest-demand roles in tech as companies scale microservices architectures.",
        "related_careers": ["Cloud Engineer", "Software Engineer", "Backend Developer", "Cybersecurity Analyst"],
        "faqs": [
            {"question": "What is the difference between DevOps and SRE?", "answer": "DevOps focuses broadly on unifying development and operations through automation and CI/CD pipelines; Site Reliability Engineering (SRE, pioneered by Google) uses software engineering principles specifically to ensure production uptime, scalability, and latency budgets."}
        ]
    },
    {
        "id": "ui-ux-designer",
        "name": "UI/UX Designer",
        "category": "Product & Design",
        "aliases": ["ui/ux designer", "ux designer", "ui designer", "product designer", "interaction designer", "user experience designer"],
        "description": "Blends deep user behavioral research, wireframing, design systems, and visual typography to craft elegant, frictionless digital products.",
        "responsibilities": [
            "Conduct qualitative user interviews, usability audits, and synthesize user journey maps",
            "Create low-fidelity wireframes and interactive high-fidelity clickable prototypes in Figma",
            "Design, document, and maintain comprehensive design systems with tokens and variants",
            "Partner closely with frontend engineers to ensure design fidelity and responsive polish"
        ],
        "skills": ["Figma", "User Research", "Wireframing", "Prototyping", "Design Systems", "Typography", "Usability Testing", "Information Architecture"],
        "technical_skills": {
            "beginner": ["Figma basics (Auto-layout, Components)", "Design principles (Hierarchy, Contrast, Spacing)", "User flows & wireframing"],
            "intermediate": ["Design Systems & Design Tokens", "Interactive Prototyping (Smart Animate)", "User Testing & Interview synthesis", "Accessibility standards (WCAG contrast)"],
            "advanced": ["Micro-interactions & Motion design", "Quantitative product analytics (Mixpanel/Hotjar)", "Design-to-code workflow (HTML/CSS basics)", "Design Strategy & Business Alignment"]
        },
        "soft_skills": ["Deep Empathy", "Storytelling", "Receptiveness to Feedback", "Curiosity", "Collaborative Facilitation"],
        "tools": ["Figma", "FigJam", "Miro", "Notion", "Maze", "Lottie", "Adobe Creative Suite"],
        "education": "Degree in Graphic Design, Human-Computer Interaction (HCI), Psychology, or portfolio-first case study showcase.",
        "certifications": ["Google UX Design Professional Certificate", "Nielsen Norman Group UX Master Certified"],
        "projects": {
            "beginner": [
                {"title": "Redesign of a Cluttered Mobile App", "description": "Identify UX pain points in a banking/ordering app and rebuild a simplified 5-screen flow."}
            ],
            "intermediate": [
                {"title": "End-to-End SaaS Web App Case Study", "description": "Complete discovery research, wireframes, user testing, and high-fidelity Figma prototype for a project management tool."}
            ],
            "advanced": [
                {"title": "Scalable Multi-Brand Design System", "description": "Comprehensive design system featuring 40+ atomic components, dark/light token modes, and documentation."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Design Principles & Figma Craft", "description": "Typography, color theory, layout grids, Figma Auto-Layout, and components.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "UX Research & Wireframing", "description": "User personas, journey mapping, information architecture, and rapid paper/digital wireframes.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Design Systems & High-Fidelity UI", "description": "Component variants, styles, design tokens, and accessible WCAG contrast.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Interactive Prototyping & Testing", "description": "Smart animate micro-interactions, usability testing sessions, and feedback synthesis.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Portfolio Case Studies & Handoff", "description": "Documenting 3 rigorous problem-solving case studies and developer handoff specs.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Associate UX Designer", "Product Designer", "Senior Product Designer", "Lead UX Researcher", "Head of Design"],
        "career_progression": ["Junior Product Designer (0-2 yrs)", "UI/UX Designer (2-5 yrs)", "Senior Product Designer (5-8 yrs)", "Design Director / VP of Design (8+ yrs)"],
        "salary": {
            "range_inr": "₹5 LPA – ₹24 LPA",
            "range_usd": "$75,000 – $155,000",
            "experience_breakdown": {
                "entry": "₹5–9 LPA ($65k–$85k)",
                "mid": "₹10–17 LPA ($90k–$125k)",
                "senior": "₹18–28+ LPA ($130k–$170k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "High demand across SaaS, consumer mobile apps, and digital agencies where exceptional product experience is a key differentiator.",
        "related_careers": ["Frontend Developer", "Product Manager", "Web Developer"],
        "faqs": [
            {"question": "Do UI/UX designers need to code?", "answer": "No coding is required, but understanding HTML, CSS, and basic component architecture helps designers communicate with engineers and design realistic, buildable interfaces."}
        ]
    },
    {
        "id": "product-manager",
        "name": "Product Manager",
        "category": "Product & Design",
        "aliases": ["product manager", "pm", "product owner", "technical product manager", "tpm", "product lead"],
        "description": "Guides the success of a product by connecting business goals, customer needs, and technical capability into an actionable roadmap and shipping rhythm.",
        "responsibilities": [
            "Define product vision, strategic goals, and prioritize feature backlog",
            "Conduct customer discovery interviews and translate findings into user stories and PRDs",
            "Analyze product usage data to define and track North Star and conversion metrics",
            "Coordinate cross-functional teams across engineering, design, marketing, and sales"
        ],
        "skills": ["Product Strategy", "User Research", "Roadmapping", "Agile/Scrum", "Data Analytics", "PRD Writing", "Prioritization", "Communication"],
        "technical_skills": {
            "beginner": ["Agile & Scrum basics", "Writing user stories & acceptance criteria", "Basic SQL & Excel", "Jira / Linear tracking"],
            "intermediate": ["PRD (Product Requirement Document) authoring", "Funnel Analytics (Mixpanel/Amplitude)", "A/B Test Design & hypothesis testing", "Prioritization frameworks (RICE, MoSCoW)"],
            "advanced": ["Product-Led Growth (PLG) mechanics", "Go-To-Market (GTM) Strategy", "Technical System Architecture comprehension", "Executive stakeholder buy-in"]
        },
        "soft_skills": ["Persuasive Communication", "Strategic Prioritization", "Conflict Resolution", "Decisive Judgment", "Empathy"],
        "tools": ["Jira", "Linear", "Figma", "Amplitude", "Mixpanel", "Notion", "SQL", "Google Analytics"],
        "education": "Degree in Computer Science, Engineering, Business, or equivalent cross-functional product experience.",
        "certifications": ["Certified Scrum Product Owner (CSPO)", "Pragmatic Institute Certified Product Manager"],
        "projects": {
            "beginner": [
                {"title": "Product Teardown & Redesign Proposal", "description": "Analyze an existing app's user onboarding flow and draft a comprehensive PRD proposing an optimized funnel."}
            ],
            "intermediate": [
                {"title": "Feature Launch Strategy & GTM Plan", "description": "Define customer persona, user stories, success metrics, and release plan for a B2B SaaS collaboration tool."}
            ],
            "advanced": [
                {"title": "Data-Driven A/B Test Case Study", "description": "Formulate hypothesis, sample size, primary and guardrail metrics, and rollout plan to increase checkout conversion by 15%."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Product Mindset & Agile", "description": "Product lifecycle, scrum rituals, user stories, and problem framing.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Customer Research & PRD Writing", "description": "User interviews, jobs-to-be-done (JTBD), and writing comprehensive requirements.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Data & Experimentation", "description": "Defining North Star metrics, funnel analysis with Amplitude, and A/B test setups.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Prioritization & Roadmapping", "description": "RICE prioritization, managing technical debt, and roadmap visualization.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "GTM & Leadership", "description": "Cross-functional stakeholder alignment, pricing models, and product-led growth.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Associate Product Manager (APM)", "Product Manager", "Senior Product Manager", "Group Product Manager (GPM)", "VP of Product / Chief Product Officer (CPO)"],
        "career_progression": ["APM (0-2 yrs)", "Product Manager (2-5 yrs)", "Senior PM (5-8 yrs)", "Director of Product / VP (8+ yrs)"],
        "salary": {
            "range_inr": "₹10 LPA – ₹42 LPA",
            "range_usd": "$95,000 – $210,000",
            "experience_breakdown": {
                "entry": "₹10–16 LPA ($85k–$115k)",
                "mid": "₹17–28 LPA ($120k–$165k)",
                "senior": "₹29–48+ LPA ($170k–$230k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "High strategic demand in venture-backed tech startups, consumer digital brands, and enterprise software firms.",
        "related_careers": ["Business Analyst", "UI/UX Designer", "Software Engineer", "Data Scientist"],
        "faqs": [
            {"question": "Do I need an MBA to become a Product Manager?", "answer": "No. Many of the most effective PMs come directly from engineering, UX design, data analytics, or founder backgrounds with demonstrated product sense and analytical execution."}
        ]
    },
    {
        "id": "game-developer",
        "name": "Game Developer",
        "category": "Software & Web Development",
        "aliases": ["game developer", "game programmer", "unity developer", "unreal developer", "game dev"],
        "description": "Programs immersive virtual worlds, character controllers, game physics, AI behaviors, and interactive mechanics using Unity or Unreal Engine.",
        "responsibilities": [
            "Implement gameplay mechanics, character controls, combat systems, and physics",
            "Optimize frame rendering rates, shader performance, and garbage collection pauses",
            "Construct game AI systems (Behavior Trees, Finite State Machines, NavMeshes)",
            "Collaborate with 3D modelers, audio engineers, and level designers to assemble game scenes"
        ],
        "skills": ["C#", "C++", "Unity", "Unreal Engine", "Game Physics", "3D Mathematics", "Shaders", "Git"],
        "technical_skills": {
            "beginner": ["C# or C++ programming basics", "Vector mathematics & trigonometry", "Unity Editor / Unreal basics", "2D/3D physics collisions"],
            "intermediate": ["Game state machines & UI menus", "NavMesh pathfinding & AI behavior trees", "Audio integration & particle systems", "Object pooling & memory management"],
            "advanced": ["HLSL/GLSL shader coding", "Multiplayer network synchronization (Photon/Mirror)", "Profiling CPU/GPU draw calls", "Custom game engine mechanics"]
        },
        "soft_skills": ["Creative Tenacity", "Attention to Game Feel / Juice", "Mathematical Thinking", "Cross-art Collaboration"],
        "tools": ["Unity", "Unreal Engine", "Visual Studio", "Blender", "Git", "FMOD"],
        "education": "Degree in Game Development, Computer Science, or playable portfolio of itch.io / Steam games.",
        "certifications": ["Unity Certified Associate / Professional Programmer", "Unreal Engine Authorized Certificate"],
        "projects": {
            "beginner": [
                {"title": "2D Platformer with Wall Jumps", "description": "Crisp 2D platformer with variable jump heights, particle dash effects, and collectible coins."}
            ],
            "intermediate": [
                {"title": "3D Dungeon Crawler with Enemy AI", "description": "Top-down 3D action game with state-machine enemy patrols, sword combat, and inventory management."}
            ],
            "advanced": [
                {"title": "Multiplayer Arena Combat Game", "description": "Real-time networked multiplayer shooter featuring lag compensation, client prediction, and room lobbies."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Programming & Game Math", "description": "C# or C++, vectors, quaternions, dot/cross products, and coordinate spaces.", "duration": "6 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Engine Core Mechanics", "description": "Unity or Unreal Engine basics, rigidbodies, colliders, and scene management.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Gameplay Systems & AI", "description": "Inventory systems, save files, animation controllers, and NavMesh AI.", "duration": "8 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Shaders, Audio & Polish", "description": "Visual effects, lighting, screen shake, audio mixing, and UI menus.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Optimization & Multiplayer", "description": "Draw call batching, memory profiling, multiplayer networking, and game release.", "duration": "8 Weeks"}
        ],
        "job_titles": ["Junior Gameplay Programmer", "Game Developer", "Senior Game Engineer", "Lead Technical Director", "Game Studio Director"],
        "career_progression": ["Associate Game Programmer (0-2 yrs)", "Game Developer (2-5 yrs)", "Senior Game Programmer (5-8 yrs)", "Lead Technical Director (8+ yrs)"],
        "salary": {
            "range_inr": "₹4.5 LPA – ₹20 LPA",
            "range_usd": "$70,000 – $145,000",
            "experience_breakdown": {
                "entry": "₹4.5–8 LPA ($60k–$80k)",
                "mid": "₹8.5–15 LPA ($85k–$115k)",
                "senior": "₹16–25+ LPA ($120k–$160k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Growing global gaming sector, augmented by simulation, VR/AR, and serious games across healthcare and education.",
        "related_careers": ["Software Engineer", "Mobile App Developer", "Robotics Engineer"],
        "faqs": [
            {"question": "Should I learn Unity or Unreal Engine?", "answer": "Unity (using C#) is fantastic for mobile games, 2D titles, indie productions, and cross-platform ease; Unreal Engine (using C++ and Blueprints) is the gold standard for AAA photorealistic 3D console and PC games."}
        ]
    },
    {
        "id": "database-administrator",
        "name": "Database Administrator",
        "category": "Cybersecurity & Systems",
        "aliases": ["database administrator", "dba", "database engineer", "sql administrator", "database architect"],
        "description": "Guarantees the integrity, high availability, sub-second query performance, and reliable disaster recovery of mission-critical corporate databases.",
        "responsibilities": [
            "Monitor, tune, and index relational and NoSQL databases for maximum query throughput",
            "Execute and automate zero-loss backup, recovery, and replication procedures",
            "Enforce strict role-based access control (RBAC), data masking, and encryption at rest",
            "Plan and execute zero-downtime database version upgrades and schema migrations"
        ],
        "skills": ["SQL", "PostgreSQL", "MySQL", "Oracle", "Database Tuning", "Backup & Recovery", "Linux", "Replication"],
        "technical_skills": {
            "beginner": ["Relational algebra & SQL queries", "Database installation & basic config", "Linux commands", "User permission grants"],
            "intermediate": ["EXPLAIN plan analysis & indexing strategies", "Automated backups (pg_dump, RMAN)", "Master-replica streaming replication", "Connection pooling (PgBouncer)"],
            "advanced": ["Active-Active clustering & failover (Patroni)", "Database sharding & partitioning", "Point-in-time recovery (PITR)", "Disaster recovery drill automation"]
        },
        "soft_skills": ["Methodical Patience", "High Responsibility", "Clear Documentation", "Calm Under Stress"],
        "tools": ["PostgreSQL", "MySQL", "Oracle", "MongoDB", "pgAdmin", "PgBouncer", "Prometheus", "DBeaver"],
        "education": "Degree in Computer Science, IT, or proven enterprise database administration certifications.",
        "certifications": ["Oracle Database Certified Professional (OCP)", "AWS Certified Database - Specialty"],
        "projects": {
            "beginner": [
                {"title": "Automated Daily Backup Script", "description": "Bash script executing pg_dump with timestamp compression, retention rotation, and S3 upload."}
            ],
            "intermediate": [
                {"title": "PostgreSQL Performance Optimization Lab", "description": "Analyze slow queries with EXPLAIN ANALYZE, tune vacuum parameters, and add composite indexes to drop execution time by 80%."}
            ],
            "advanced": [
                {"title": "High-Availability Failover Cluster", "description": "Deploy a multi-node PostgreSQL cluster with Patroni, etcd consensus, and HAProxy load balancing."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "SQL & Architecture Fundamentals", "description": "ACID properties, relational schemas, primary/foreign keys, and standard SQL.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Installation & Administration", "description": "Configuring Postgres/MySQL on Linux, user roles, tablespaces, and logging.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Backup, Recovery & Indexing", "description": "B-Tree/GIN indexes, EXPLAIN plans, automated WAL backups, and restore drills.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Replication & Pooling", "description": "Streaming replication, read replicas, connection poolers, and monitoring.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "High Availability & Sharding", "description": "Automatic failover clusters, horizontal partitioning, encryption, and audit compliance.", "duration": "8 Weeks"}
        ],
        "job_titles": ["Junior DBA", "Database Administrator", "Senior Database Engineer", "Lead Data Architect", "Director of Data Operations"],
        "career_progression": ["Associate DBA (0-2 yrs)", "Database Administrator (2-5 yrs)", "Senior DBA / DB Architect (5-8 yrs)", "Principal Data Architect (8+ yrs)"],
        "salary": {
            "range_inr": "₹5.5 LPA – ₹22 LPA",
            "range_usd": "$80,000 – $150,000",
            "experience_breakdown": {
                "entry": "₹5.5–9 LPA ($70k–$90k)",
                "mid": "₹9.5–16 LPA ($95k–$125k)",
                "senior": "₹17–25+ LPA ($130k–$165k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Stable, critical demand; high reliance across banking, insurance, government, and high-volume e-commerce.",
        "related_careers": ["Data Engineer", "Backend Developer", "Cloud Engineer", "DevOps Engineer"],
        "faqs": [
            {"question": "Is DBA still a viable career with managed cloud databases?", "answer": "Yes. While AWS RDS or GCP Cloud SQL automate OS patching, companies urgently need DBAs for data modeling, cost tuning, query optimization, high-availability architecture, and compliance."}
        ]
    },
    {
        "id": "network-engineer",
        "name": "Network Engineer",
        "category": "Cybersecurity & Systems",
        "aliases": ["network engineer", "network administrator", "networking engineer", "cisco engineer", "network architect"],
        "description": "Architects, implements, secures, and maintains the physical and software-defined networks that connect global systems, clouds, and users.",
        "responsibilities": [
            "Configure routers, switches, firewalls, and SD-WAN endpoints",
            "Design redundant subnet topologies and dynamic routing protocols (BGP, OSPF)",
            "Diagnose packet loss, jitter, latency spikes, and network hardware failures",
            "Enforce 802.1X network access control, VPN tunnels, and zero-trust segmentation"
        ],
        "skills": ["Networking", "Cisco IOS", "BGP", "OSPF", "VLANs", "Wireshark", "Firewalls", "Python Automation"],
        "technical_skills": {
            "beginner": ["TCP/IP, IPv4/IPv6 addressing", "Subnetting calculations", "Basic switch configuration (VLANs, Trunking)", "Cabling & physical topology"],
            "intermediate": ["Routing protocols (OSPF, EIGRP, BGP)", "Access Control Lists (ACLs) & NAT", "IPsec & SSL VPNs", "Packet capture analysis with Wireshark"],
            "advanced": ["Software-Defined Networking (SDN / SD-WAN)", "Network Automation with Python (Netmiko, NAPALM)", "Data Center leaf-spine architecture", "QoS traffic prioritization"]
        },
        "soft_skills": ["Methodical Troubleshooting", "Attention to Detail", "Clear Documentation", "Team Coordination"],
        "tools": ["Cisco Packet Tracer", "GNS3", "Wireshark", "Putty", "SolarWinds", "Netmiko", "Ansible"],
        "education": "Degree in Telecommunications, Computer Science, IT, or Cisco/Juniper certifications.",
        "certifications": ["Cisco Certified Network Associate (CCNA)", "Cisco Certified Network Professional (CCNP) Enterprise"],
        "projects": {
            "beginner": [
                {"title": "Multi-VLAN Enterprise Office Topology", "description": "Configure inter-VLAN routing, DHCP servers, and switchport security in Cisco Packet Tracer."}
            ],
            "intermediate": [
                {"title": "Dual-Homed BGP WAN Connection", "description": "Implement redundant border gateway protocol peering with automated failover in GNS3."}
            ],
            "advanced": [
                {"title": "Python Network Automation Framework", "description": "Automate backup and configuration audits of 50+ network switches using Python and Netmiko."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Networking Fundamentals", "description": "OSI layers, IPv4/IPv6 subnetting, ARP, ICMP, and physical infrastructure.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Switching & LANs", "description": "VLANs, 802.1Q trunking, Spanning Tree Protocol (STP), and switch security.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Routing & WANs", "description": "Static routing, OSPF, BGP basics, NAT, and IPsec VPN tunnels.", "duration": "8 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Network Security & Monitoring", "description": "Firewall configuration, syslog, SNMP, and Wireshark troubleshooting.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Automation & Cloud Networking", "description": "Python scripting for networks, Ansible automation, and AWS VPC interconnects.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Junior Network Administrator", "Network Engineer", "Senior Network Engineer", "Network Architect", "Director of Global Infrastructure"],
        "career_progression": ["Network Technician (0-2 yrs)", "Network Engineer (2-5 yrs)", "Senior Network Engineer (5-8 yrs)", "Principal Network Architect (8+ yrs)"],
        "salary": {
            "range_inr": "₹4.5 LPA – ₹18 LPA",
            "range_usd": "$70,000 – $140,000",
            "experience_breakdown": {
                "entry": "₹4.5–7.5 LPA ($60k–$80k)",
                "mid": "₹8–13 LPA ($85k–$110k)",
                "senior": "₹14–22+ LPA ($115k–$150k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Steady demand as remote work, cloud connectivity, and IoT devices expand reliance on high-throughput networks.",
        "related_careers": ["Cybersecurity Analyst", "Cloud Engineer", "DevOps Engineer"],
        "faqs": [
            {"question": "Is CCNA still relevant?", "answer": "Yes. The Cisco CCNA certification remains one of the most widely recognized, respected entry-to-mid career credentials in the IT infrastructure sector."}
        ]
    },
    {
        "id": "robotics-engineer",
        "name": "Robotics Engineer",
        "category": "Artificial Intelligence & Data",
        "aliases": ["robotics engineer", "robotics developer", "robotics programmer", "mechatronics engineer", "ros developer"],
        "description": "Combines computer science, mechanical engineering, and electronics to design, simulate, and program autonomous robots and automated physical systems.",
        "responsibilities": [
            "Develop robot navigation, SLAM (Simultaneous Localization and Mapping), and path planning",
            "Program sensor fusion algorithms (LiDAR, Cameras, IMU) for environmental perception",
            "Simulate robot kinematic and dynamic models in Gazebo or Isaac Sim",
            "Integrate embedded controllers (ROS/ROS2, Micro-ROS) with real motor actuators"
        ],
        "skills": ["C++", "Python", "ROS/ROS2", "Kinematics", "Computer Vision", "Control Systems", "Gazebo", "Linux"],
        "technical_skills": {
            "beginner": ["C++ & Python fundamentals", "Linear algebra & coordinate transforms", "Microcontrollers (Arduino/Raspberry Pi)", "Linux basics"],
            "intermediate": ["ROS2 Nodes, Topics, Services, Actions", "Robot Simulation in Gazebo", "Computer Vision basics (OpenCV)", "PID control & kinematics"],
            "advanced": ["SLAM & Navigation2 (Nav2)", "Sensor Fusion (Extended Kalman Filters)", "Reinforcement Learning for Robotics", "Real-time operating systems (RTOS)"]
        },
        "soft_skills": ["Interdisciplinary Vision", "Patience in Physical Debugging", "Safety-First Mindset", "Hands-on Resourcefulness"],
        "tools": ["ROS2", "Gazebo", "OpenCV", "RViz", "Linux", "C++", "NVIDIA Isaac Sim", "Arduino"],
        "education": "Degree in Robotics, Mechatronics, Electrical, Mechanical, or Computer Science.",
        "certifications": ["ROS Developer Certificate", "NVIDIA Isaac ROS Specialization"],
        "projects": {
            "beginner": [
                {"title": "Line Following & Obstacle Avoidance Bot", "description": "Differential-drive robot with ultrasonic sensors and Arduino PID steering control."}
            ],
            "intermediate": [
                {"title": "ROS2 Simulated Autonomous Mobile Robot", "description": "Simulate a mobile warehouse robot in Gazebo that maps rooms using simulated LiDAR."}
            ],
            "advanced": [
                {"title": "Vision-Guided Robotic Arm Pick & Place", "description": "Implement inverse kinematics and OpenCV visual object pose detection for a 6-DOF robotic arm."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Math, C++ & Electronics", "description": "Matrix transformations, C++ pointers, circuits, and sensors.", "duration": "6 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Linux & Microcontrollers", "description": "Embedded Linux, serial communication (I2C/SPI/UART), and motor drivers.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "ROS2 & Simulation", "description": "ROS2 communication graph, URDF robot modeling, and Gazebo physics simulation.", "duration": "8 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Perception & Control", "description": "OpenCV computer vision, sensor fusion (EKF), and PID motor control.", "duration": "8 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Autonomous Navigation & SLAM", "description": "LiDAR SLAM, Nav2 costmaps, path planning, and physical hardware deployment.", "duration": "8 Weeks"}
        ],
        "job_titles": ["Associate Robotics Engineer", "Robotics Software Engineer", "Senior Robotics Engineer", "Lead Autonomy Architect"],
        "career_progression": ["Junior Robotics Engineer (0-2 yrs)", "Robotics Engineer (2-5 yrs)", "Senior Robotics Engineer (5-8 yrs)", "Principal Autonomy Architect (8+ yrs)"],
        "salary": {
            "range_inr": "₹6 LPA – ₹28 LPA",
            "range_usd": "$85,000 – $170,000",
            "experience_breakdown": {
                "entry": "₹6–10.5 LPA ($75k–$95k)",
                "mid": "₹11–19 LPA ($100k–$135k)",
                "senior": "₹20–32+ LPA ($140k–$185k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Surging demand in autonomous logistics, warehouse automation, self-driving vehicles, and surgical robotics.",
        "related_careers": ["Computer Vision Engineer", "AI Engineer", "Software Engineer"],
        "faqs": [
            {"question": "Is software or hardware more important for robotics today?", "answer": "Robotics software (ROS2, SLAM, AI perception, control algorithms) has the highest job demand and salary growth, as hardware components are increasingly standardized."}
        ]
    },
    {
        "id": "computer-vision-engineer",
        "name": "Computer Vision Engineer",
        "category": "Artificial Intelligence & Data",
        "aliases": ["computer vision engineer", "cv engineer", "vision engineer", "computer vision developer"],
        "description": "Applies deep neural networks and image processing to enable software systems to perceive, inspect, track, and understand visual media.",
        "responsibilities": [
            "Train and optimize CNNs and Vision Transformers for object detection and segmentation",
            "Develop real-time image filtering and feature extraction algorithms in OpenCV",
            "Deploy edge vision models to embedded hardware (NVIDIA Jetson, Raspberry Pi)",
            "Curate, augment, and validate high-quality training image and video datasets"
        ],
        "skills": ["Python", "C++", "OpenCV", "PyTorch", "YOLO", "Vision Transformers", "Image Processing", "TensorRT"],
        "technical_skills": {
            "beginner": ["Python / C++", "Linear algebra & convolutions", "OpenCV image filtering & contours", "NumPy array slicing"],
            "intermediate": ["Deep learning for CV (PyTorch)", "Object Detection (YOLOv8/v10)", "Semantic & Instance Segmentation", "Transfer learning"],
            "advanced": ["Vision Transformers (ViT)", "3D Vision & NeRFs (Neural Radiance Fields)", "Model optimization with TensorRT / ONNX", "Real-time edge camera pipelines"]
        },
        "soft_skills": ["Mathematical Curiosity", "Visual Acuity", "Patience with Data Cleaning", "Engineering Pragmatism"],
        "tools": ["OpenCV", "PyTorch", "YOLO", "TensorRT", "Albumentations", "Roboflow", "Docker"],
        "education": "Degree in Computer Science, Electrical Engineering, AI, or showcase of computer vision GitHub projects.",
        "certifications": ["DeepLearning.AI Computer Vision Specialization"],
        "projects": {
            "beginner": [
                {"title": "Face & Eye Detection Attendance System", "description": "Real-time facial detection and landmark alignment with OpenCV and Haar cascades."}
            ],
            "intermediate": [
                {"title": "Automated Defect Inspection with YOLO", "description": "Train a custom YOLOv8 model to spot manufacturing surface defects on industrial conveyor parts."}
            ],
            "advanced": [
                {"title": "Real-Time Multi-Object Tracker with DeepSORT", "description": "Video analytics system tracking vehicle speeds and lane changes running at 60 FPS on TensorRT."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Image Basics & OpenCV", "description": "Color spaces, histograms, edge detection (Sobel/Canny), and affine transforms.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Deep Learning for Vision", "description": "Convolutional Neural Networks, pooling, ResNet architectures in PyTorch.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Object Detection & Segmentation", "description": "YOLO, Faster R-CNN, Mask R-CNN, IoU metrics, and mAP evaluation.", "duration": "8 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Model Serving & Edge Optimization", "description": "ONNX conversion, TensorRT quantization, and deployment on low-latency servers.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Generative Vision & 3D", "description": "Diffusion models, Vision Transformers, and 3D point cloud processing.", "duration": "8 Weeks"}
        ],
        "job_titles": ["Junior CV Engineer", "Computer Vision Engineer", "Senior Vision Scientist", "Principal Perception Engineer"],
        "career_progression": ["Associate CV Engineer (0-2 yrs)", "Computer Vision Engineer (2-5 yrs)", "Senior CV Engineer (5-8 yrs)", "Principal Perception Architect (8+ yrs)"],
        "salary": {
            "range_inr": "₹7 LPA – ₹35 LPA",
            "range_usd": "$90,000 – $195,000",
            "experience_breakdown": {
                "entry": "₹7–12 LPA ($80k–$110k)",
                "mid": "₹13–24 LPA ($115k–$155k)",
                "senior": "₹25–40+ LPA ($160k–$210k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "High growth across medical imaging diagnostics, autonomous vehicles, retail automated checkout, and robotics.",
        "related_careers": ["AI Engineer", "Robotics Engineer", "Machine Learning Engineer"],
        "faqs": [
            {"question": "Do I need a GPU to study Computer Vision?", "answer": "You can start learning image processing and basic CNNs using free cloud GPUs on Google Colab or Kaggle before investing in dedicated hardware."}
        ]
    },
    {
        "id": "nlp-engineer",
        "name": "NLP Engineer",
        "category": "Artificial Intelligence & Data",
        "aliases": ["nlp engineer", "natural language processing engineer", "nlp developer", "computational linguist"],
        "description": "Engineers language technologies: speech processing, semantic search, sentiment classification, machine translation, and generative conversational agents.",
        "responsibilities": [
            "Train, evaluate, and fine-tune Transformer architectures (BERT, RoBERTa, Llama)",
            "Build robust tokenization, normalization, and text cleaning pipelines",
            "Implement high-precision vector search and semantic similarity systems",
            "Evaluate model hallucination rates, safety guardrails, and contextual coherence"
        ],
        "skills": ["Python", "PyTorch", "Hugging Face", "Transformers", "spaCy", "NLTK", "Vector DBs", "LangChain"],
        "technical_skills": {
            "beginner": ["Python text processing (Regex, string methods)", "NLTK & spaCy basics", "TF-IDF & Bag-of-Words", "Text Classification"],
            "intermediate": ["Word Embeddings (Word2Vec/FastText)", "BERT & Transformer fine-tuning", "Named Entity Recognition (NER)", "Vector Databases"],
            "advanced": ["LLM Pre-training & Instruct Tuning", "RAG Pipeline Architecture", "Semantic Chunking Strategies", "Model Quantization & vLLM serving"]
        },
        "soft_skills": ["Linguistic Intuition", "Methodical Evaluation", "Ethical Awareness of Bias", "Analytical Precision"],
        "tools": ["Hugging Face", "PyTorch", "spaCy", "ChromaDB", "LangChain", "Ollama", "Weights & Biases"],
        "education": "Degree in Computer Science, Computational Linguistics, Data Science, or equivalent hands-on NLP portfolio.",
        "certifications": ["DeepLearning.AI Natural Language Processing Specialization"],
        "projects": {
            "beginner": [
                {"title": "Spam & Phishing Email Classifier", "description": "Tokenize text and classify messages using TF-IDF and Naive Bayes with confusion matrix evaluation."}
            ],
            "intermediate": [
                {"title": "Medical Entity Extraction with spaCy", "description": "Train custom Named Entity Recognition (NER) pipeline to extract drug names, dosages, and diseases from clinical notes."}
            ],
            "advanced": [
                {"title": "Enterprise RAG Question Answering System", "description": "Production retrieval assistant indexing 10,000 technical manuals with hybrid BM25 + dense vector search."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Text Processing Fundamentals", "description": "Tokenization, stop words, stemming, lemmatization, and regular expressions.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Traditional NLP & Embeddings", "description": "TF-IDF, Word2Vec, GloVe, text classification with Scikit-Learn.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "The Transformer Revolution", "description": "Self-attention mechanisms, BERT, RoBERTa, and Hugging Face pipelines.", "duration": "8 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Generative Language Models & RAG", "description": "Vector databases, semantic retrieval, prompt engineering, and RAG architectures.", "duration": "8 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Model Serving & Fine-Tuning", "description": "PEFT (LoRA/QLoRA), evaluation benchmarks (BLEU/ROUGE), and high-throughput serving.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Junior NLP Engineer", "NLP Engineer", "Senior NLP Scientist", "Principal Language Technologies Engineer"],
        "career_progression": ["Associate NLP Engineer (0-2 yrs)", "NLP Engineer (2-5 yrs)", "Senior NLP Engineer (5-8 yrs)", "Principal NLP Scientist (8+ yrs)"],
        "salary": {
            "range_inr": "₹8 LPA – ₹36 LPA",
            "range_usd": "$92,000 – $200,000",
            "experience_breakdown": {
                "entry": "₹8–13 LPA ($85k–$115k)",
                "mid": "₹14–25 LPA ($120k–$160k)",
                "senior": "₹26–42+ LPA ($165k–$215k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Massive demand fueled by enterprise adoption of LLMs, automated customer support, and semantic document analysis.",
        "related_careers": ["AI Engineer", "Data Scientist", "Machine Learning Engineer"],
        "faqs": [
            {"question": "How has NLP changed since Generative AI?", "answer": "Classical tasks like sentiment analysis and POS-tagging are now largely subsumed by foundation LLMs; NLP engineers today focus on fine-tuning, RAG architecture, agent tool-calling, evaluation metrics, and low-latency inference."}
        ]
    },
    {
        "id": "blockchain-developer",
        "name": "Blockchain Developer",
        "category": "Software & Web Development",
        "aliases": ["blockchain developer", "web3 developer", "smart contract developer", "solidity developer", "crypto developer"],
        "description": "Constructs decentralized applications (dApps), cryptographic protocols, and secure smart contracts across blockchain networks.",
        "responsibilities": [
            "Write, test, and audit bulletproof smart contracts in Solidity or Rust",
            "Connect client frontend applications to web3 wallets and blockchain RPC nodes",
            "Optimize smart contract gas consumption and execution efficiency",
            "Perform rigorous security analysis to defend against reentrancy and oracle manipulation attacks"
        ],
        "skills": ["Solidity", "Rust", "Ethereum", "Web3.js / Ethers.js", "Smart Contracts", "Cryptography", "Hardhat / Foundry"],
        "technical_skills": {
            "beginner": ["Cryptography basics (Hashes, Public/Private Keys)", "Blockchain mechanics (Blocks, Nonces, Proof of Work/Stake)", "JavaScript & web basics"],
            "intermediate": ["Solidity programming", "Hardhat / Foundry testing framework", "ERC-20 & ERC-721 token standards", "Ethers.js frontend wallet connections"],
            "advanced": ["Smart contract security audits & reentrancy prevention", "Gas optimization patterns", "Zero-Knowledge Proofs (ZKPs) & Layer 2 rollups", "DeFi protocol mechanics (AMM, Staking)"]
        },
        "soft_skills": ["Hyper-Vigilance to Security", "Calculated Risk Assessment", "Independent Research", "Open Source Collaboration"],
        "tools": ["Hardhat", "Foundry", "Remix IDE", "MetaMask", "Ethers.js", "Solidity", "Slither"],
        "education": "Computer Science degree or verified open-source smart contract deployments on testnets/mainnet.",
        "certifications": ["Certified Ethereum Developer", "Blockchain Council Certified Smart Contract Developer"],
        "projects": {
            "beginner": [
                {"title": "Custom ERC-20 Token & Faucet", "description": "Deploy a mintable ERC-20 token on Sepolia testnet with a web-based faucet interface."}
            ],
            "intermediate": [
                {"title": "Decentralized Crowdfunding Platform", "description": "Smart contract allowing campaigns, milestone escrow releases, and automated refunds if goal isn't met."}
            ],
            "advanced": [
                {"title": "Automated Market Maker (DEX)", "description": "Constant product AMM (x*y=k) smart contract with liquidity pools, swap fees, and slippage tolerance."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Cryptography & Blockchain Fundamentals", "description": "Hashing, asymmetric cryptography, consensus algorithms, and distributed ledgers.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Solidity Syntax & Remix", "description": "Data types, mappings, events, modifiers, inheritance, and Remix IDE.", "duration": "6 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Foundry / Hardhat & Testing", "description": "Unit testing contracts, fork testing, deployment scripts, and gas analysis.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "dApp Frontend Integration", "description": "Connecting React apps to MetaMask, Ethers.js, and reading contract state.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "Security Audits & Layer 2", "description": "Slither static analysis, reentrancy guards, DeFi math, and Layer 2 rollups.", "duration": "8 Weeks"}
        ],
        "job_titles": ["Junior Smart Contract Developer", "Blockchain Engineer", "Senior Web3 Architect", "Lead Protocol Engineer"],
        "career_progression": ["Associate Web3 Developer (0-2 yrs)", "Blockchain Developer (2-5 yrs)", "Senior Protocol Engineer (5-8 yrs)", "Chief Blockchain Architect (8+ yrs)"],
        "salary": {
            "range_inr": "₹7 LPA – ₹38 LPA",
            "range_usd": "$95,000 – $210,000",
            "experience_breakdown": {
                "entry": "₹7–13 LPA ($85k–$115k)",
                "mid": "₹14–26 LPA ($120k–$165k)",
                "senior": "₹27–45+ LPA ($170k–$225k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "High reward for skilled, security-tested developers; growing enterprise interest in tokenization, supply chain verification, and decentralized finance.",
        "related_careers": ["Software Engineer", "Backend Developer", "Cybersecurity Analyst"],
        "faqs": [
            {"question": "Why is smart contract testing so critical?", "answer": "Unlike traditional web servers where bugs can be hotfixed in minutes, deployed smart contracts on public blockchains are immutable: a single bug can result in irreversible financial losses."}
        ]
    },
    {
        "id": "qa-engineer",
        "name": "QA Automation Engineer",
        "category": "Software & Web Development",
        "aliases": ["qa engineer", "qa automation engineer", "test automation engineer", "sdet", "quality assurance engineer", "software tester", "qa"],
        "description": "Champions software reliability by engineering automated end-to-end test suites, performance benchmarks, and continuous testing gates across the release pipeline.",
        "responsibilities": [
            "Author and maintain automated UI and API test suites using Playwright, Selenium, or Cypress",
            "Design comprehensive test plans, edge-case matrices, and regression strategies",
            "Integrate automated quality gates into GitHub Actions / GitLab CI/CD pipelines",
            "Conduct load, stress, and performance testing using JMeter or k6"
        ],
        "skills": ["Python", "JavaScript", "Selenium", "Playwright", "Cypress", "API Testing (Postman)", "CI/CD", "SQL"],
        "technical_skills": {
            "beginner": ["Manual testing fundamentals & test cases", "Bug reporting & Jira tracking", "Basic Python or JavaScript", "HTML/CSS selectors"],
            "intermediate": ["Automation frameworks (Playwright/Selenium)", "Page Object Model (POM) pattern", "REST API automation (Requests/Supertest)", "SQL validation"],
            "advanced": ["Performance & Load testing (k6/JMeter)", "CI/CD test orchestration in containers", "Cross-browser grid testing", "Security & accessibility test automation"]
        },
        "soft_skills": ["Meticulous Skepticism", "Systematic Thinking", "Clear Defect Communication", "Advocacy for Quality"],
        "tools": ["Playwright", "Postman", "Selenium", "k6", "Jira", "Docker", "GitHub Actions", "Cypress"],
        "education": "Degree in Computer Science, IT, or demonstrable test automation repositories with GitHub Actions runs.",
        "certifications": ["ISTQB Certified Tester Foundation Level (CTFL)", "Playwright Automation Certification"],
        "projects": {
            "beginner": [
                {"title": "Comprehensive Test Plan & Bug Matrix", "description": "Formulate 50+ functional and non-functional test cases for an e-commerce checkout flow."}
            ],
            "intermediate": [
                {"title": "Automated E2E Suite with Playwright", "description": "Page Object Model test suite covering login, product search, cart operations with video and screenshot artifacts on failure."}
            ],
            "advanced": [
                {"title": "API & Performance Testing CI Gate", "description": "Automated regression testing container running k6 load test scripts and Postman Newman collections before deploy."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Testing Theory & Fundamentals", "description": "SDLC, STLC, test case design, black-box techniques, and bug lifecycle.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Programming & Web Selectors", "description": "Python or TypeScript, DOM navigation, CSS/XPath selectors, and Git.", "duration": "4 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "UI Test Automation", "description": "Playwright or Cypress, assertions, waits, Page Object Model, and fixtures.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "API Testing & DB Validation", "description": "Automating REST API calls, status codes, JSON schema validation, and SQL checks.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "CI/CD, Docker & Performance", "description": "Running headless tests in GitHub Actions, parallel execution, and k6 load tests.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Associate QA Engineer", "QA Automation Engineer", "SDET (Software Development Engineer in Test)", "Senior SDET", "QA Director"],
        "career_progression": ["QA Analyst (0-2 yrs)", "QA Automation Engineer (2-5 yrs)", "Senior SDET (5-8 yrs)", "Head of Quality Engineering (8+ yrs)"],
        "salary": {
            "range_inr": "₹4.5 LPA – ₹20 LPA",
            "range_usd": "$72,000 – $145,000",
            "experience_breakdown": {
                "entry": "₹4.5–8 LPA ($60k–$80k)",
                "mid": "₹8.5–15 LPA ($85k–$115k)",
                "senior": "₹16–24+ LPA ($120k–$155k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Strong demand, especially for automation engineers (SDETs) who can write code to test high-cadence software deployments.",
        "related_careers": ["Software Engineer", "DevOps Engineer", "Frontend Developer"],
        "faqs": [
            {"question": "Is manual testing becoming obsolete?", "answer": "Pure manual testing has shrinking demand; however, exploratory human testing combined with coding automated regression suites (SDET) is in high demand."}
        ]
    },
    {
        "id": "business-analyst",
        "name": "Business Analyst",
        "category": "Product & Design",
        "aliases": ["business analyst", "ba", "business analysis", "systems analyst", "functional analyst"],
        "description": "Analyzes business processes, discovers stakeholder needs, and translates strategic organizational objectives into clear technical specifications.",
        "responsibilities": [
            "Facilitate requirements discovery workshops with operational business leaders",
            "Produce detailed Business Requirements Documents (BRDs) and process flowcharts",
            "Model current vs future-state business processes using BPMN standard diagrams",
            "Validate implemented software systems against initial user acceptance criteria (UAT)"
        ],
        "skills": ["Requirements Analysis", "SQL", "Excel", "BPMN Process Modeling", "Jira", "Data Analysis", "Communication", "UAT"],
        "technical_skills": {
            "beginner": ["Advanced Excel & Pivot Tables", "Process Flowcharting (Draw.io/Visio)", "Writing functional requirements", "Agile basics"],
            "intermediate": ["SQL queries & data validation", "BPMN 2.0 process modeling", "User Story mapping in Jira", "Gap analysis & SWOT"],
            "advanced": ["Financial Cost-Benefit Modeling", "Enterprise Architecture alignment", "Data visualization (Tableau)", "Change Management leadership"]
        },
        "soft_skills": ["Active Listening", "Diplomatic Negotiation", "Clarity of Thought", "Stakeholder Management"],
        "tools": ["Excel", "Jira", "Confluence", "Lucidchart", "SQL", "Power BI", "Tableau"],
        "education": "Degree in Business Administration, Information Systems, Economics, or Engineering.",
        "certifications": ["Entry Certificate in Business Analysis (ECBA)", "Certified Business Analysis Professional (CBAP)"],
        "projects": {
            "beginner": [
                {"title": "Retail Order-to-Delivery Process Optimization", "description": "Map current bottlenecked process and produce a streamlined future-state BPMN diagram with reduced lead time."}
            ],
            "intermediate": [
                {"title": "CRM Migration Business Requirements Document", "description": "Formulate 30+ pages of functional specs, data field mappings, and acceptance criteria for a Salesforce rollout."}
            ],
            "advanced": [
                {"title": "Data-Driven ROI & Cost-Benefit Analysis", "description": "Build dynamic financial model assessing cost vs savings of introducing an automated customer portal."}
            ]
        },
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Business Analysis Core", "description": "BABOK guide principles, requirement elicitation techniques, and documentation.", "duration": "4 Weeks"},
            {"phase": "Phase 2", "level": "Beginner", "title": "Process Modeling & Flowcharts", "description": "BPMN standard diagrams, swimlane flows, and use case specifications.", "duration": "4 Weeks"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Data Analysis & SQL", "description": "Writing SQL queries to validate assumptions and building reports in Excel/Power BI.", "duration": "6 Weeks"},
            {"phase": "Phase 4", "level": "Intermediate", "title": "Agile BA & Product Backlog", "description": "User stories, acceptance criteria, sprint ceremonies, and backlog grooming in Jira.", "duration": "6 Weeks"},
            {"phase": "Phase 5", "level": "Advanced", "title": "UAT, Strategy & Change Management", "description": "Managing user acceptance testing, executive presentations, and organizational rollout.", "duration": "6 Weeks"}
        ],
        "job_titles": ["Junior Business Analyst", "Business Analyst", "Senior Business Analyst", "Lead Business Systems Consultant", "Director of Business Architecture"],
        "career_progression": ["Associate BA (0-2 yrs)", "Business Analyst (2-5 yrs)", "Senior BA (5-8 yrs)", "Lead BA / Product Consultant (8+ yrs)"],
        "salary": {
            "range_inr": "₹5 LPA – ₹20 LPA",
            "range_usd": "$70,000 – $135,000",
            "experience_breakdown": {
                "entry": "₹5–8 LPA ($60k–$75k)",
                "mid": "₹8.5–14 LPA ($80k–$105k)",
                "senior": "₹15–22+ LPA ($110k–$145k+)"
            },
            "disclaimer": "Salary figures are approximate general guidance and vary significantly based on location, company tier, experience, and economic conditions. Values should be independently verified."
        },
        "market_outlook": "Consistent demand across financial services, consulting, healthcare, retail, and technology implementation partners.",
        "related_careers": ["Product Manager", "Data Analyst", "Project Manager"],
        "faqs": [
            {"question": "How is a Business Analyst different from a Product Manager?", "answer": "Business Analysts focus heavily on optimizing internal processes, gathering detailed requirements, and bridging business users with engineering; Product Managers own the holistic market strategy, customer discovery, and P&L of a commercial product."}
        ]
    }
]

DATA_DIR = Path("backend/app/data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

careers_path = DATA_DIR / "careers.json"
with open(careers_path, "w", encoding="utf-8") as f:
    json.dump(careers, f, indent=2, ensure_ascii=False)

print(f"Successfully wrote {len(careers)} rich careers to {careers_path}")
