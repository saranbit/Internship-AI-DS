import json
import os

knowledge_docs = [
    {
        "id": "backpropagation",
        "title": "Backpropagation in Neural Networks",
        "keywords": ["backpropagation", "backprop", "chain rule", "gradients", "gradient descent", "neural network training", "gradient calculation", "weights update", "how neural network learns"],
        "category": "Artificial Intelligence",
        "summary": "The core mathematical algorithm that enables deep learning models to learn from prediction errors by propagating gradients backward through layers.",
        "explanation": (
            "### 🧠 Understanding Backpropagation\n\n"
            "**Backpropagation** (short for *backward propagation of errors*) is the fundamental algorithm used to train artificial neural networks.\n\n"
            "#### How It Works Step-by-Step:\n"
            "1. **Forward Pass:** The input features pass through the network layers (multiplying by weights, adding biases, applying non-linear activation functions) to generate a prediction $\\hat{y}$.\n"
            "2. **Loss Computation:** A loss function (e.g., Mean Squared Error or Cross-Entropy) compares the prediction $\\hat{y}$ against the ground-truth target $y$ to quantify the error.\n"
            "3. **Backward Pass (Chain Rule):** Using the calculus **Chain Rule**, the algorithm computes the partial derivative of the loss with respect to every weight in the network: $\\frac{\\partial L}{\\partial W}$.\n"
            "4. **Weight Update (Optimization):** An optimizer (like SGD or Adam) nudges the weights in the opposite direction of the gradient: $W_{new} = W_{old} - \\eta \\cdot \\frac{\\partial L}{\\partial W}$, where $\\eta$ is the learning rate.\n\n"
            "#### Why It Matters:\n"
            "Without backpropagation, calculating how billions of parameters in modern deep networks (like GPT or ResNet) should adjust would be computationally impossible."
        ),
        "study_websites": [
            {"name": "3Blue1Brown Neural Networks Series", "type": "Visual Explanation", "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi"},
            {"name": "DeepLearning.AI Neural Networks and Deep Learning", "type": "Coursera Course", "url": "https://www.coursera.org/learn/neural-networks-deep-learning"},
            {"name": "Andrej Karpathy: Micrograd (Building Backprop from scratch)", "type": "Code Video", "url": "https://www.youtube.com/watch?v=VMj-3S1tku0"}
        ],
        "action_plan": "1. Watch 3Blue1Brown Chapter 3 & 4. 2. Implement a two-layer neural network with NumPy without any deep learning framework. 3. Study the Karpathy Micrograd video."
    },
    {
        "id": "docker-vs-vm",
        "title": "Docker Containers vs. Virtual Machines (VMs)",
        "keywords": ["docker vs vm", "containers vs virtual machines", "difference between docker and vm", "what is docker", "docker container", "virtualization", "hypervisor", "docker"],
        "category": "Cloud & DevOps",
        "summary": "Containers share the host operating system kernel for lightweight, near-instant isolation, whereas VMs virtualize hardware and run heavy guest operating systems.",
        "explanation": (
            "### 🐳 Docker Containers vs. Virtual Machines\n\n"
            "Both containers and virtual machines provide isolated environments to run software, but they operate at fundamentally different architectural layers.\n\n"
            "#### Architectural Comparison:\n"
            "| Feature | Docker Containers | Virtual Machines (VMs) |\n"
            "| :--- | :--- | :--- |\n"
            "| **Virtualization Layer** | Operating System level (shares Host OS kernel) | Hardware level (via Type 1 or Type 2 Hypervisor) |\n"
            "| **Guest OS Required?** | ❌ No, runs as isolated process on host | ✅ Yes, runs full separate guest OS (Windows/Linux) |\n"
            "| **Size Footprint** | Megabytes (e.g., Alpine Linux is ~5MB) | Gigabytes (e.g., Ubuntu Server is 2-4GB) |\n"
            "| **Startup Time** | Milliseconds to seconds | Minutes (boots full OS kernel) |\n"
            "| **Performance Overhead** | Near-native speed and memory usage | Noticeable hypervisor and RAM reservation overhead |\n"
            "| **Isolation** | Process-level namespaces and cgroups | Strong hardware-level boundary isolation |\n\n"
            "#### When to Use Which?\n"
            "- **Use Docker:** For microservices, web APIs, CI/CD builds, and scalable production deployments where high density and speed are paramount.\n"
            "- **Use VMs:** When you need to run different OS kernels (e.g., Linux on Windows), legacy monoliths, or strict multi-tenant hardware security compliance."
        ),
        "study_websites": [
            {"name": "Docker Official Getting Started Tutorial", "type": "Official Guide", "url": "https://docs.docker.com/get-started/"},
            {"name": "TechWorld with Nana Docker Tutorial for Beginners", "type": "Free YouTube Course", "url": "https://www.youtube.com/watch?v=3c-iBn73dDE"},
            {"name": "freeCodeCamp Docker & Kubernetes Course", "type": "Video & Labs", "url": "https://www.freecodecamp.org/news/learn-docker-and-kubernetes/"}
        ],
        "action_plan": "1. Install Docker Desktop. 2. Write your first Dockerfile for a Python/Node app. 3. Use docker-compose to run an app with a PostgreSQL database."
    },
    {
        "id": "sql-indexing",
        "title": "SQL Database Indexing & Query Optimization",
        "keywords": ["sql index", "sql indexing", "indexing in sql", "b-tree index", "database optimization", "speed up sql queries", "explain analyze", "what is sql indexing", "how sql indexing works"],
        "category": "Database Management",
        "summary": "Indexes create auxiliary search trees (typically B-Trees) allowing the database engine to locate records in O(log N) time rather than full table scans in O(N).",
        "explanation": (
            "### ⚡ Database Indexing Explained\n\n"
            "An index in a database works exactly like the index at the back of a textbook: instead of reading all 500 pages (a **Full Table Scan**), you look up the keyword in the index and jump directly to the target page.\n\n"
            "#### How B-Tree Indexes Work:\n"
            "- By default, relational databases (PostgreSQL, MySQL, SQLite) construct a balanced search tree (**B-Tree**).\n"
            "- Searching an indexed column requires **$O(\\log N)$** operations instead of **$O(N)$**.\n"
            "- On a table with 10,000,000 rows, a full scan checks 10 million rows, while a B-tree lookup checks fewer than 25 tree node comparisons!\n\n"
            "#### The Trade-Off: Read vs. Write Cost:\n"
            "- **Reads ($SELECT$):** Extremely fast for `WHERE`, `JOIN`, and `ORDER BY` clauses.\n"
            "- **Writes ($INSERT$, $UPDATE$, $DELETE$):** Slightly slower because the database must keep the index tree balanced after every modification.\n\n"
            "#### Best Practices:\n"
            "1. Index primary and foreign key columns.\n"
            "2. Index columns frequently filtered in `WHERE` conditions with high selectivity.\n"
            "3. Use composite indexes `(colA, colB)` respecting column order.\n"
            "4. Always run `EXPLAIN ANALYZE` to inspect actual query execution plans."
        ),
        "study_websites": [
            {"name": "Use The Index, Luke! (The Database Indexing Guide)", "type": "Free Book & Guide", "url": "https://use-the-index-luke.com/"},
            {"name": "PostgreSQL Official Documentation on Indexes", "type": "Official Reference", "url": "https://www.postgresql.org/docs/current/indexes.html"},
            {"name": "Hussein Nasser Database Indexing Deep Dive", "type": "YouTube Masterclass", "url": "https://www.youtube.com/c/HusseinNasser-software-engineering"}
        ],
        "action_plan": "1. Create a table with 100,000 dummy records. 2. Query a column with and without an index using EXPLAIN ANALYZE. 3. Observe the latency difference."
    },
    {
        "id": "non-cs-switch",
        "title": "How to Transition to a Tech Career from Non-CS Background",
        "keywords": ["non cs", "switch to tech", "switch career", "from mechanical to software", "from mechanical to it", "from civil to it", "arts to tech", "non engineering", "without cs degree", "transition into tech"],
        "category": "Career Guidance & Strategy",
        "summary": "A practical, battle-tested 4-stage roadmap for non-computer science students and working professionals to successfully land high-paying software and AI careers.",
        "explanation": (
            "### 🚀 Transitioning to Tech from a Non-CS Background\n\n"
            "Thousands of top software engineers, AI developers, and data analysts entered the industry from mechanical, civil, commerce, arts, or biology backgrounds. Modern hiring managers prioritize **demonstrated problem-solving and shipped projects** over degree titles.\n\n"
            "#### The 4-Stage Transition Blueprint:\n\n"
            "**Stage 1: Choose ONE High-Probability Entry Track (Month 1-2)**\n"
            "- Recommended starting paths for non-CS candidates:\n"
            "  - **Full Stack Web Development:** High volume of jobs, visual feedback, clear portfolio evidence.\n"
            "  - **Data Analytics:** Leverage existing domain knowledge, spreadsheets, SQL, and Power BI/Tableau.\n"
            "  - **Quality Assurance / Automation (QA):** Lower initial algorithmic barrier, strong stepping stone into backend engineering.\n\n"
            "**Stage 2: Focus on Core Fundamentals, Not 20 Languages (Month 2-4)**\n"
            "- Learn Python or JavaScript deeply.\n"
            "- Understand Git & GitHub version control.\n"
            "- Master basic data structures (Arrays, Dictionaries/HashMaps, Strings).\n\n"
            "**Stage 3: Build 2-3 Hero Portfolio Projects (Month 4-6)**\n"
            "- ❌ Avoid clone apps (To-Do lists, basic weather apps).\n"
            "- ✅ Build projects that solve real problems: an automated inventory tool for a local shop, a real-time data dashboard, or a specialized AI utility.\n"
            "- Deploy them live with a public URL and write clear READMEs with architecture diagrams.\n\n"
            "**Stage 4: Strategic Application & Networking (Month 6+)**\n"
            "- Optimize your LinkedIn and GitHub profiles.\n"
            "- Frame non-CS background as an asset (e.g., domain expertise in supply chain, finance, or analytical discipline).\n"
            "- Reach out directly to startup engineering leads with a loom video showing how your project works."
        ),
        "study_websites": [
            {"name": "CS50x: Introduction to Computer Science", "type": "Free Harvard Course", "url": "https://cs50.harvard.edu/x/"},
            {"name": "The Odin Project (Complete Free Curriculum)", "type": "Open Source Path", "url": "https://www.theodinproject.com/"},
            {"name": "freeCodeCamp (Certified Web Development)", "type": "Interactive Platform", "url": "https://www.freecodecamp.org/learn/"}
        ],
        "action_plan": "1. Enroll in CS50x or The Odin Project. 2. Dedicate 2 focused hours every day. 3. Build in public on GitHub and share weekly milestones on LinkedIn."
    },
    {
        "id": "math-for-ai",
        "title": "Is Advanced Mathematics Really Required for AI & Machine Learning?",
        "keywords": ["is math required", "math for ai", "math for machine learning", "do i need math", "calculus for ml", "linear algebra in data science", "math needed in ai"],
        "category": "Artificial Intelligence",
        "summary": "Demystifying the math requirement: application engineers need practical intuition, while research scientists require rigorous calculus and linear algebra.",
        "explanation": (
            "### 📐 The Truth About Math in AI & Machine Learning\n\n"
            "One of the biggest misconceptions that discourages learners is thinking they must be math geniuses to work in AI. In reality, the level of math you need depends on your **exact role**:\n\n"
            "#### Tier 1: Applied AI / LLM Application Engineer (Minimal Math Required)\n"
            "- **What you do:** Integrate foundation models (OpenAI, Anthropic, Gemini, HuggingFace), build RAG architectures, orchestrate vector databases (Chroma, Pinecone, FAISS), and deploy API microservices.\n"
            "- **Math needed:** Basic algebra, reading percentage metrics (accuracy, precision, recall, latency).\n\n"
            "#### Tier 2: Machine Learning & Data Science Engineer (Practical Intuition Needed)\n"
            "- **What you do:** Train classical ML models (XGBoost, Random Forests) and fine-tune neural nets.\n"
            "- **Key Math Topics:**\n"
            "  1. **Linear Algebra:** Vectors, matrices, dot products (crucial for embeddings and neural net operations).\n"
            "  2. **Calculus:** Derivatives and partial derivatives (to conceptually understand gradient descent and learning rate tuning).\n"
            "  3. **Statistics & Probability:** Mean, variance, standard deviation, normal distributions, p-values, Bayes theorem.\n\n"
            "#### Tier 3: AI Research Scientist (Rigorous Math Essential)\n"
            "- **What you do:** Invent new model architectures, write papers for NeurIPS/ICLR, derive novel loss functions.\n"
            "- **Math needed:** Advanced multivariable calculus, linear algebra, stochastic processes, information theory.\n\n"
            "**Bottom line:** Start by coding models in Python with Scikit-learn and PyTorch. Learn the math *conceptually as you need it* rather than spending 2 years reading abstract textbooks before writing your first line of code!"
        ),
        "study_websites": [
            {"name": "Mathematics for Machine Learning (Imperial College London on Coursera)", "type": "Specialization", "url": "https://www.coursera.org/specializations/mathematics-machine-learning"},
            {"name": "StatQuest with Josh Starmer", "type": "Visual Statistics on YouTube", "url": "https://www.youtube.com/c/joshstarmer"},
            {"name": "Khan Academy Linear Algebra & Multivariable Calculus", "type": "Free Foundation", "url": "https://www.khanacademy.org/math"}
        ],
        "action_plan": "1. Start coding simple ML models on Kaggle. 2. Watch StatQuest videos whenever you encounter concepts like PCA, ROC curves, or Gradient Descent."
    },
    {
        "id": "rag-vs-finetuning",
        "title": "RAG (Retrieval-Augmented Generation) vs. Fine-Tuning in AI",
        "keywords": ["rag vs fine tuning", "rag vs finetuning", "what is rag", "retrieval augmented generation", "vector database in ai", "when to fine tune", "rag"],
        "category": "Artificial Intelligence",
        "summary": "RAG provides LLMs with dynamic external enterprise facts at query time without retraining, while fine-tuning alters internal model weights for tone, formatting, and specialized tasks.",
        "explanation": (
            "### 🔍 RAG vs. Fine-Tuning: The Definitive Comparison\n\n"
            "When building custom enterprise AI systems, teams often face the choice between **RAG** and **Fine-Tuning**.\n\n"
            "#### Core Distinction:\n"
            "- **RAG (Open-Book Exam):** The model is given textbook pages, company manuals, or fresh database rows right when the question is asked, allowing it to cite facts with zero hallucination.\n"
            "- **Fine-Tuning (Deep Study & Habit Formation):** You retrain model weights on thousands of question-answer pairs so it adopts a specific tone, jargon, or specialized reasoning format.\n\n"
            "#### Comparison Table:\n"
            "| Dimension | RAG | Fine-Tuning |\n"
            "| :--- | :--- | :--- |\n"
            "| **Primary Purpose** | Grounding models with dynamic/private factual data | Teaching specific styles, syntax, or concise outputs |\n"
            "| **Data Freshness** | Real-time (instant update upon uploading new docs) | Static (requires re-training when facts change) |\n"
            "| **Hallucination Risk** | Very Low (cites retrieved chunk references) | Higher for specific obscure factual lookups |\n"
            "| **Compute Cost** | Low (only vector embeddings and retrieval latency) | Moderate to High (requires GPU clusters) |\n"
            "| **Setup Complexity** | Vector DB, chunking, embeddings pipeline | Curating high-quality paired training dataset |\n\n"
            "#### Best Industry Practice:\n"
            "Start with **RAG** first! In 90% of business applications, RAG solves accuracy, privacy, and currency of data. Only add fine-tuning if you need the model to output a strict custom JSON schema or mimic a specific corporate persona."
        ),
        "study_websites": [
            {"name": "LangChain Official RAG Concepts & Tutorials", "type": "Documentation & Code", "url": "https://python.langchain.com/docs/tutorials/rag/"},
            {"name": "DeepLearning.AI: Building Systems with the ChatGPT API", "type": "Free Short Course", "url": "https://www.deeplearning.ai/short-courses/building-systems-with-chatgpt/"},
            {"name": "Pinecone Vector Database Architecture Guide", "type": "Technical Articles", "url": "https://www.pinecone.io/learn/retrieval-augmented-generation/"}
        ],
        "action_plan": "1. Build a local RAG script with LangChain or LlamaIndex and ChromaDB. 2. Test ingestion of a 10-page PDF document. 3. Query questions grounded exclusively in the PDF."
    },
    {
        "id": "microservices-vs-monolith",
        "title": "Microservices vs. Monolithic Architecture",
        "keywords": ["microservices vs monolith", "monolithic architecture", "microservice architecture", "system design monolith", "when to use microservices", "monolith vs microservice"],
        "category": "Software Engineering",
        "summary": "Monoliths bundle all features into a single deployable codebase; microservices break domains into independently deployed services communicating over HTTP/gRPC or message queues.",
        "explanation": (
            "### 🏛️ Microservices vs. Monoliths\n\n"
            "Choosing software architecture is an engineering trade-off between **development velocity** and **operational complexity**.\n\n"
            "#### Monolithic Architecture:\n"
            "- All components (Auth, Billing, Notifications, Catalog) live in a single repository and deploy as one unit.\n"
            "- **Pros:** Easy to develop, test locally, debug with single breakpoints, and deploy with zero distributed network overhead.\n"
            "- **Cons:** Large teams create merge conflicts; scaling requires duplicating the entire application; a memory leak in one module can crash the whole system.\n\n"
            "#### Microservices Architecture:\n"
            "- The system is split into small autonomous services owned by independent cross-functional teams.\n"
            "- **Pros:** Independent scaling (scale only the payment service during Black Friday), independent deployment cycles, and technology flexibility.\n"
            "- **Cons:** Huge operational tax: distributed tracing, eventual consistency, network latency, complex CI/CD, and Kubernetes overhead.\n\n"
            "#### Modern Consensus:\n"
            "Start with a clean, modular monolith! Break out into microservices only when team size exceeds 30+ engineers and distinct domain boundaries require independent deployment cadences."
        ),
        "study_websites": [
            {"name": "The System Design Primer (GitHub)", "type": "Open Source Guide", "url": "https://github.com/donnemartin/system-design-primer"},
            {"name": "Martin Fowler on Microservices", "type": "Definitive Architectural Essay", "url": "https://martinfowler.com/articles/microservices.html"},
            {"name": "ByteByteGo System Design Explanations on YouTube", "type": "Visual Animations", "url": "https://www.youtube.com/@ByteByteGo"}
        ],
        "action_plan": "1. Read Martin Fowler's article on MonolithFirst. 2. Study ByteByteGo diagrams. 3. Design a simple e-commerce backend diagram showing service boundaries."
    },
    {
        "id": "react-fiber-vdom",
        "title": "React Virtual DOM and the Fiber Reconciliation Engine",
        "keywords": ["react virtual dom", "vdom", "react fiber", "how react works", "reconciliation in react", "react diffing algorithm", "react dom"],
        "category": "Frontend Development",
        "summary": "React uses an in-memory Virtual DOM tree and the Fiber engine to enable cooperative, interruptible rendering and compute minimal real DOM mutations.",
        "explanation": (
            "### ⚛️ How React Virtual DOM & Fiber Work\n\n"
            "Manipulating the real browser DOM is slow because modifying elements forces the browser engine to perform expensive **layout recalculations, repaints, and reflows**.\n\n"
            "#### The Virtual DOM Concept:\n"
            "1. React maintains an in-memory JavaScript representation of the UI tree (**Virtual DOM**).\n"
            "2. When state or props change, React generates a new Virtual DOM tree.\n"
            "3. React runs a **Diffing Algorithm** ($O(N)$ heuristic) comparing the new tree against the previous snapshot.\n"
            "4. It batches the differences and updates ONLY the exact HTML elements that changed in the real DOM.\n\n"
            "#### What is React Fiber?\n"
            "- Prior to React 16 (the Stack Reconciler), reconciliation was synchronous and could block the main thread during heavy tree updates, causing dropped frame rates.\n"
            "- **Fiber** rewrote React's reconciliation engine into a linked-list of units of work (Fibers).\n"
            "- Fiber allows React to **pause, prioritize, and resume** rendering work so that user interactions (typing, clicks, animations) are never delayed by background rendering."
        ),
        "study_websites": [
            {"name": "React Official Documentation (react.dev)", "type": "Official Interactive Docs", "url": "https://react.dev/learn"},
            {"name": "Inside Fiber: In-depth overview of the new reconciliation algorithm", "type": "Deep Dive Article", "url": "https://github.com/acdlite/react-fiber-architecture"},
            {"name": "Full Stack Open by University of Helsinki", "type": "Free University Course", "url": "https://fullstackopen.com/en/"}
        ],
        "action_plan": "1. Read the 'Describing the UI' section on react.dev. 2. Use React DevTools Profiler to visualize component renders and commit times."
    },
    {
        "id": "dsa-interview-prep",
        "title": "Data Structures & Algorithms (DSA) Interview Strategy",
        "keywords": ["dsa", "data structures", "algorithms", "how to study dsa", "leetcode strategy", "dsa for interviews", "neetcode", "prepare dsa"],
        "category": "Computer Science Foundations",
        "summary": "Pattern-based algorithmic mastery focusing on standard patterns (Two Pointers, Sliding Window, Trees, Graphs, DP) instead of blindly solving 500+ random problems.",
        "explanation": (
            "### 🧩 The Efficient DSA Preparation Strategy\n\n"
            "The biggest mistake students make is solving 500+ random LeetCode questions without understanding underlying patterns. Top tech companies test your ability to recognize **algorithmic templates**.\n\n"
            "#### The 14 Core Patterns to Master:\n"
            "1. **Two Pointers:** Sorted arrays, container with most water, palindrome checks.\n"
            "2. **Sliding Window:** Substring searches, maximum subarray sums.\n"
            "3. **Fast & Slow Pointers:** Linked list cycles, middle element detection.\n"
            "4. **Monotonic Stack:** Next greater element, daily temperatures.\n"
            "5. **Binary Search Variations:** Rotated sorted arrays, square roots, search space pruning.\n"
            "6. **Tree Traversal (DFS/BFS):** Level order, maximum depth, path sums.\n"
            "7. **Graph Algorithms:** Connected components, topological sort (Kahn's), shortest path (Dijkstra).\n"
            "8. **Dynamic Programming:** Knapsack, longest common subsequence, edit distance.\n\n"
            "#### Daily Study Routine:\n"
            "- Spend 30 minutes reading one pattern.\n"
            "- Implement 2-3 standard problems without looking at solutions for the first 25 minutes.\n"
            "- If stuck, read the optimal solution, understand the time/space complexity, and code it from memory the next morning."
        ),
        "study_websites": [
            {"name": "NeetCode Roadmap & Video Guides", "type": "100% Free Video Explanations", "url": "https://neetcode.io/roadmap"},
            {"name": "Striver's A2Z DSA Sheet", "type": "Curated Topic Checklist", "url": "https://takeuforward.org/strivers-a2z-dsa-course/strivers-a2z-dsa-course-sheet-2/"},
            {"name": "Visualgo.net (Visualizing Data Structures)", "type": "Interactive Visualizer", "url": "https://visualgo.net/en"}
        ],
        "action_plan": "1. Follow the NeetCode 150 checklist. 2. Code solutions in Python, C++, or Java. 3. Always write down the Big O Time and Space complexity."
    },
    {
        "id": "rest-vs-graphql",
        "title": "REST APIs vs. GraphQL",
        "keywords": ["rest vs graphql", "graphql vs rest", "what is graphql", "rest api difference", "overfetching", "underfetching", "api design"],
        "category": "Backend Development",
        "summary": "REST uses multiple HTTP endpoints with fixed server schemas; GraphQL uses a single endpoint allowing clients to request exactly the fields they need.",
        "explanation": (
            "### 🔄 REST APIs vs. GraphQL\n\n"
            "Both REST and GraphQL are protocols for communication between client frontends and backend servers.\n\n"
            "#### The Core Problems GraphQL Solves:\n"
            "- **Over-fetching:** In REST, `GET /users/1` returns 40 fields (address, history, settings) when the mobile app only needed `name` and `avatar`.\n"
            "- **Under-fetching:** To display a user profile with their 5 latest blog posts and comments, REST requires 3 roundtrips (`/users/1`, `/users/1/posts`, `/posts/1/comments`). GraphQL fetches everything in **one single POST request**.\n\n"
            "#### Comparison Table:\n"
            "| Feature | REST | GraphQL |\n"
            "| :--- | :--- | :--- |\n"
            "| **Endpoints** | Multiple (`/users`, `/posts`, `/orders`) | Single (`/graphql`) |\n"
            "| **Data Shape** | Fixed on server | Defined dynamically by client query |\n"
            "| **Caching** | Easy with standard HTTP caching (200, 304, CDN) | Requires specialized client cache (Apollo, Relay) |\n"
            "| **Learning Curve** | Low (standard HTTP verbs) | Moderate (Schemas, Resolvers, Types) |\n\n"
            "#### When to Use What?\n"
            "- **Use REST:** For standard CRUD applications, public third-party APIs, and microservices where HTTP caching is critical.\n"
            "- **Use GraphQL:** For rich mobile/web applications that consume nested relational data from multiple microservices."
        ),
        "study_websites": [
            {"name": "GraphQL Official Interactive Tutorial (How to GraphQL)", "type": "Interactive Course", "url": "https://www.howtographql.com/"},
            {"name": "Apollo GraphQL Odyssey Learning Platform", "type": "Free Certification", "url": "https://www.apollographql.com/tutorials/"},
            {"name": "RESTful API Design Best Practices (freeCodeCamp)", "type": "Guide", "url": "https://www.freecodecamp.org/news/rest-api-design-best-practices-build-a-rest-api/"}
        ],
        "action_plan": "1. Build a basic Express or FastAPI server with REST. 2. Implement the same entity with GraphQL and Strawberry/Apollo to observe payload differences."
    },
    {
        "id": "ai-replace-developers",
        "title": "Will AI Replace Software Engineers and Developers?",
        "keywords": ["will ai replace developers", "will ai replace programmers", "future of software engineering", "future of coding", "is coding dead", "ai taking software jobs"],
        "category": "Career Guidance & Strategy",
        "summary": "AI is automating boilerplate syntax and repetitive coding, shifting the software engineer's role toward system architecture, domain problem solving, and AI orchestration.",
        "explanation": (
            "### 🤖 The Real Impact of AI on Software Engineering Careers\n\n"
            "The narrative that *\"AI will eliminate all programmers\"* fundamentally misunderstands what professional software engineering entails.\n\n"
            "#### What AI IS Automating:\n"
            "- Writing repetitive boilerplate (CRUD controllers, basic regex, mock data generators).\n"
            "- Drafting initial test cases and regex patterns.\n"
            "- Generating common algorithms and API client wrappers.\n\n"
            "#### What AI CANNOT Replace (And What Companies Pay For):\n"
            "1. **Understanding Fuzzy Human Requirements:** Clients rarely know exactly what they need. Engineers translate business ambiguity into rigorous logic.\n"
            "2. **System Architecture & Distributed Consensus:** Deciding between eventual consistency vs. ACID, caching strategies, and data sharding.\n"
            "3. **Security, Privacy & Compliance:** Auditing vulnerabilities, zero-trust tokens, and regulatory requirements (GDPR, HIPAA).\n"
            "4. **Production Debugging & Root Cause Analysis:** Fixing tricky race conditions, distributed deadlocks, and network partitions.\n\n"
            "#### How to Future-Proof Your Career in 2026+:\n"
            "- **Become an AI-Augmented Engineer:** Master tools like GitHub Copilot, Cursor, and LLM APIs to code 3x faster.\n"
            "- **Learn System Design & Cloud Architecture:** High-level system thinking is exponentially more valuable than memorizing syntax.\n"
            "- **Focus on Deep Domain Problems:** Healthcare, finance, robotics, and climate tech require real-world engineering judgment."
        ),
        "study_websites": [
            {"name": "Andrej Karpathy: Software 2.0 and AI Native Development", "type": "Foundational Essay", "url": "https://karpathy.medium.com/software-2-0-aac14227f42"},
            {"name": "The Pragmatic Programmer (20th Anniversary Edition)", "type": "Classic Book", "url": "https://pragprog.com/titles/tpp20/the-pragmatic-programmer-20th-anniversary-edition/"},
            {"name": "Harvard CS50: Computer Science & AI", "type": "Free Harvard Course", "url": "https://cs50.harvard.edu/ai/"}
        ],
        "action_plan": "1. Use AI daily to write boilerplate, but review every line critically. 2. Strengthen your system architecture and database fundamentals."
    }
]

os.makedirs('backend/app/data', exist_ok=True)
with open('backend/app/data/subject_knowledge.json', 'w', encoding='utf-8') as f:
    json.dump(knowledge_docs, f, indent=2)

print(f"Successfully generated {len(knowledge_docs)} subject knowledge documents.")
