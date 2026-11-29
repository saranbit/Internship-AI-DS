"""
Builds comprehensive interview questions database for CareerVoice AI.
"""
import json
from pathlib import Path

# Load careers to get career titles and ids
careers_file = Path("backend/app/data/careers.json")
with open(careers_file, "r", encoding="utf-8") as f:
    careers = json.load(f)

# Common HR questions suitable for any tech career
common_hr_questions = [
    {
        "id": "hr-1",
        "category": "Behavioral / HR",
        "question": "Tell me about yourself and why you chose this career path.",
        "sample_answer": "Structure your answer using Present, Past, Future: 1) What you currently do/study, 2) Key projects, achievements, and experiences that ignited your passion, and 3) Why this specific role and team aligns with your career trajectory.",
        "tips": "Keep it under 2 minutes. Focus on concrete skills and genuine enthusiasm rather than reciting your entire resume line-by-line."
    },
    {
        "id": "hr-2",
        "category": "Behavioral / HR",
        "question": "Describe a difficult technical bug or challenge you faced and how you resolved it.",
        "sample_answer": "Use the STAR method (Situation, Task, Action, Result): Describe the system failure, your diagnostic steps (logs, isolates, metrics), the creative fix you designed, and the long-term regression test or monitor you added to prevent recurrence.",
        "tips": "Highlight your systematic troubleshooting approach and what you learned from the challenge."
    },
    {
        "id": "hr-3",
        "category": "Behavioral / HR",
        "question": "How do you handle disagreement with a teammate or technical lead on an architecture decision?",
        "sample_answer": "Focus on objective data and shared goals. I listen attentively to understand their reasoning, present trade-offs using benchmarks or prototypes, and once the team makes a decision, I commit fully (Disagree and Commit).",
        "tips": "Emphasize emotional maturity, empathy, and prioritizing the product over personal ego."
    },
    {
        "id": "hr-4",
        "category": "Behavioral / HR",
        "question": "Where do you see yourself professionally in 3 to 5 years?",
        "sample_answer": "I aim to grow from executing complex features into architecting robust systems, mentoring junior colleagues, and taking deeper technical ownership of core product domains.",
        "tips": "Show realistic ambition and an eagerness to continuously learn."
    }
]

# Career-specific questions
career_questions_map = {
    "AI Engineer": [
        {
            "id": "ai-tech-1",
            "category": "Technical",
            "question": "How does Retrieval-Augmented Generation (RAG) mitigate LLM hallucinations?",
            "sample_answer": "RAG separates domain knowledge from parametric weights. By converting a user query into embeddings, querying a vector database for relevant chunked passages, and injecting those grounded excerpts into the prompt context, the LLM generates answers based directly on factual enterprise evidence.",
            "tips": "Mention vector similarity metrics (Cosine, Dot Product) and chunking strategies."
        },
        {
            "id": "ai-tech-2",
            "category": "Technical",
            "question": "What is the difference between full model fine-tuning and parameter-efficient fine-tuning (PEFT/LoRA)?",
            "sample_answer": "Full fine-tuning updates all weights of a foundation model, requiring massive GPU VRAM and risking catastrophic forgetting. LoRA (Low-Rank Adaptation) freezes pre-trained weights and injects trainable rank-decomposition matrices into transformer layers, cutting GPU memory by 70%+ while preserving performance.",
            "tips": "Explain how LoRA allows swapping lightweight adapter weights at runtime."
        },
        {
            "id": "ai-tech-3",
            "category": "Beginner",
            "question": "Explain the difference between supervised and unsupervised learning with real-world examples.",
            "sample_answer": "Supervised learning trains on labeled input-output pairs (e.g., predicting house prices from features or classifying emails as spam). Unsupervised learning discovers latent patterns from unlabeled data (e.g., customer market segmentation via k-means or anomaly detection).",
            "tips": "Clearly distinguish ground-truth labels vs pattern discovery."
        }
    ],
    "Machine Learning Engineer": [
        {
            "id": "mle-tech-1",
            "category": "Technical",
            "question": "How do you detect and handle concept drift and data drift in production ML models?",
            "sample_answer": "Data drift happens when input feature distributions shift P(X); concept drift happens when the mapping between input and target shifts P(Y|X). We track distribution metrics (Kolmogorov-Smirnov test, PSI) and model evaluation metrics over time. Mitigation involves automated retraining pipelines, data re-weighting, and shadow deployments.",
            "tips": "Differentiate input distribution shift vs relationship change."
        },
        {
            "id": "mle-tech-2",
            "category": "Technical",
            "question": "What techniques do you use to optimize model inference latency for real-time systems?",
            "sample_answer": "Techniques include post-training quantization (INT8), model pruning, knowledge distillation into a smaller architecture, kernel fusion with TensorRT or ONNX Runtime, and caching repeated vector predictions.",
            "tips": "Discuss trade-offs between precision loss and latency improvements."
        }
    ],
    "Data Scientist": [
        {
            "id": "ds-tech-1",
            "category": "Technical",
            "question": "Explain p-value and Type I vs Type II errors in the context of an A/B test.",
            "sample_answer": "A p-value is the probability of observing results at least as extreme as the actual test given that the null hypothesis is true. A Type I error is a false positive (detecting an effect that doesn't exist); a Type II error is a false negative (failing to detect a real effect).",
            "tips": "Explain how alpha (significance level) and statistical power (1 - beta) manage these risks."
        },
        {
            "id": "ds-tech-2",
            "category": "Technical",
            "question": "How do you handle severe class imbalance in a classification problem?",
            "sample_answer": "Methods include choosing threshold-invariant metrics like PR-AUC over ROC-AUC or accuracy; resample data via SMOTE or undersampling; adjust class weights in the loss function; or reframe as an anomaly detection problem.",
            "tips": "Emphasize why raw accuracy is misleading on imbalanced datasets (e.g., 99% fraud-free)."
        }
    ],
    "Data Analyst": [
        {
            "id": "da-tech-1",
            "category": "Technical",
            "question": "What is the difference between WHERE and HAVING in SQL, and when do you use window functions?",
            "sample_answer": "WHERE filters individual rows before aggregation occurs; HAVING filters grouped rows after GROUP BY aggregations. Window functions (like ROW_NUMBER(), RANK(), LAG()) compute calculations across sets of rows related to the current row without collapsing them into a single summary row.",
            "tips": "Give a quick syntax example of PARTITION BY."
        },
        {
            "id": "da-tech-2",
            "category": "Technical",
            "question": "How do you communicate an ambiguous dataset with conflicting trends to business executives?",
            "sample_answer": "I lead with the bottom line: highlight high-confidence conclusions, clearly quantify the uncertainty, present segmented cohort breakdowns explaining the discrepancy, and propose an actionable verification step or controlled test.",
            "tips": "Emphasize business clarity and actionable recommendations over technical jargon."
        }
    ],
    "Software Engineer": [
        {
            "id": "swe-tech-1",
            "category": "Technical",
            "question": "Explain the SOLID principles of object-oriented design and why they matter.",
            "sample_answer": "Single Responsibility (one reason to change), Open/Closed (open for extension, closed for modification), Liskov Substitution (subtypes must be substitutable for base types), Interface Segregation (small, focused interfaces), and Dependency Inversion (depend on abstractions, not concretions). They prevent spaghetti code and make systems testable and maintainable.",
            "tips": "Give one concrete example of Dependency Inversion using dependency injection."
        },
        {
            "id": "swe-tech-2",
            "category": "Technical",
            "question": "How would you design a rate limiter for an API with millions of users?",
            "sample_answer": "Use the Token Bucket or Sliding Window Counter algorithm backed by Redis. Each user/IP key stores a token counter and timestamp. Using Redis Lua scripts ensures atomic read-and-decrement operations across distributed server instances with sub-millisecond overhead.",
            "tips": "Mention returning HTTP 429 Too Many Requests with Retry-After headers."
        }
    ],
    "Full Stack Developer": [
        {
            "id": "fsd-tech-1",
            "category": "Technical",
            "question": "Explain how JWT authentication works from client login to API verification.",
            "sample_answer": "1) Client submits credentials. 2) Server verifies and generates a signed JWT containing payload claims (user_id, exp) hashed with a secret or private key. 3) Server returns JWT to client (stored in HttpOnly secure cookie or auth header). 4) For subsequent requests, client sends token. 5) Server verifies signature statelessly without querying database sessions.",
            "tips": "Discuss token expiration, refresh tokens, and CSRF protection when using cookies."
        },
        {
            "id": "fsd-tech-2",
            "category": "Technical",
            "question": "What are the trade-offs between Client-Side Rendering (CSR), Server-Side Rendering (SSR), and Static Site Generation (SSG)?",
            "sample_answer": "CSR delivers fast subsequent navigation but has slower First Contentful Paint and weaker SEO. SSR renders HTML on every request for up-to-date dynamic data and good SEO, at higher server CPU cost. SSG pre-renders pages at build time for near-instant edge CDN delivery, ideal for content that changes infrequently.",
            "tips": "Discuss how Next.js combines SSR, SSG, and ISR in modern applications."
        }
    ],
    "Frontend Developer": [
        {
            "id": "fe-tech-1",
            "category": "Technical",
            "question": "How does React's Virtual DOM and reconciliation algorithm work?",
            "sample_answer": "React maintains an in-memory lightweight representation of the real DOM. When state changes, a new Virtual DOM tree is generated and compared against the previous tree using a heuristic diffing algorithm (Reconciliation/Fiber). Only the minimal set of changed DOM nodes are batched and updated in the browser DOM.",
            "tips": "Explain why stable 'key' props are necessary for list rendering performance."
        },
        {
            "id": "fe-tech-2",
            "category": "Technical",
            "question": "What strategies do you use to optimize web application Core Web Vitals (LCP, FID/INP, CLS)?",
            "sample_answer": "For LCP (Largest Contentful Paint): preload hero images, optimize fonts, and use responsive modern image formats (WebP/AVIF). For INP (Interaction to Next Paint): break long JavaScript tasks using requestIdleCallback/web workers and memoize heavy components. For CLS (Cumulative Layout Shift): reserve explicit aspect-ratio and dimensions for images and ads.",
            "tips": "Mention Chrome DevTools Performance panel and Lighthouse auditing."
        }
    ],
    "Backend Developer": [
        {
            "id": "be-tech-1",
            "category": "Technical",
            "question": "What is database indexing, how does a B-Tree index work, and what are its trade-offs?",
            "sample_answer": "An index is a separate data structure that speeds up query lookups from O(N) sequential scans to O(log N) tree traversals. A B-Tree keeps keys sorted in balanced hierarchical nodes. Trade-offs: indexes consume additional disk space and slow down write operations (INSERT, UPDATE, DELETE) because the index tree must be rebalanced.",
            "tips": "Explain when NOT to index (e.g., small tables or low cardinality columns)."
        },
        {
            "id": "be-tech-2",
            "category": "Technical",
            "question": "How do you guarantee database transaction ACID properties in a relational database?",
            "sample_answer": "Atomicity ensures all-or-nothing completion via undo logs; Consistency enforces schema constraints and valid state transitions; Isolation prevents concurrent transactions from interfering via locking or Multi-Version Concurrency Control (MVCC); Durability guarantees committed changes persist on disk via write-ahead logging (WAL).",
            "tips": "Discuss transaction isolation levels like Read Committed vs Serializable."
        }
    ],
    "Cybersecurity Analyst": [
        {
            "id": "sec-tech-1",
            "category": "Technical",
            "question": "Walk me through how you would investigate a suspicious outbound connection detected on a critical internal server.",
            "sample_answer": "1) Triage: Check destination IP/domain against threat intelligence feeds (VirusTotal, AlienVault). 2) Endpoint Analysis: Run netstat/lsof to identify the process ID (PID) owning the connection. 3) File & Memory: Inspect process binary, check hash against known malware, verify parent process. 4) Containment: Isolate host from the network. 5) Scope & Eradication: Review firewall and SIEM logs for lateral movement.",
            "tips": "Emphasize evidence preservation and strict adherence to organizational incident response playbooks."
        },
        {
            "id": "sec-tech-2",
            "category": "Technical",
            "question": "Explain the difference between Symmetric and Asymmetric encryption and how TLS uses both.",
            "sample_answer": "Symmetric encryption uses one shared secret key for encryption and decryption (very fast, e.g. AES). Asymmetric uses a public key to encrypt and a private key to decrypt (computationally slower, e.g. RSA/ECC). TLS uses asymmetric encryption during the initial handshake to authenticate server identity and securely agree on a shared session key, then switches to fast symmetric encryption for all application data.",
            "tips": "Explain the role of Digital Certificates and Certificate Authorities (CAs)."
        }
    ],
    "Cloud Engineer": [
        {
            "id": "cloud-tech-1",
            "category": "Technical",
            "question": "What are the advantages of Infrastructure as Code (IaC) and how does Terraform manage state?",
            "sample_answer": "IaC provides reproducibility, version control, automated drift detection, and elimination of manual human error. Terraform uses a state file (terraform.tfstate) to map real-world cloud resources to your configuration files. In production, remote state with locking (e.g. S3 bucket + DynamoDB lock) prevents concurrent write corruption.",
            "tips": "Highlight state drift and why secrets should not be checked into git state."
        },
        {
            "id": "cloud-tech-2",
            "category": "Technical",
            "question": "How do you architect a multi-tier web application for high availability and zero single points of failure on AWS?",
            "sample_answer": "Deploy Route 53 DNS with health checks, an Application Load Balancer across at least 2 Availability Zones, an Auto-Scaling Group of EC2 instances or ECS tasks spanning multiple private subnets, and an Amazon RDS database configured with Multi-AZ synchronous replication with automatic failover.",
            "tips": "Mention separating public vs private subnets using NAT Gateways."
        }
    ],
    "DevOps Engineer": [
        {
            "id": "devops-tech-1",
            "category": "Technical",
            "question": "Explain Kubernetes Pod, Deployment, Service, and Ingress.",
            "sample_answer": "A Pod is the smallest deployable compute unit holding one or more containers sharing network namespace. A Deployment manages declarative updates, rolling rollouts, and replica counts for Pods. A Service provides a persistent IP and load-balances internal network traffic across healthy Pods. An Ingress acts as the HTTP/HTTPS router directing external internet traffic to internal Services.",
            "tips": "Explain how labels and selectors bind these components together."
        },
        {
            "id": "devops-tech-2",
            "category": "Technical",
            "question": "What is GitOps and how does it improve deployment reliability?",
            "sample_answer": "GitOps uses Git repositories as the single source of truth for declarative infrastructure and application configuration. Automated agents (like ArgoCD) running inside Kubernetes continuously reconcile any drift between desired state in Git and actual runtime state, enabling automated rollbacks via git revert and eliminating manual cluster kubectl commands.",
            "tips": "Mention security advantages: developers don't need direct production cluster access."
        }
    ],
    "UI/UX Designer": [
        {
            "id": "ux-tech-1",
            "category": "Technical",
            "question": "Walk me through how you conduct a usability test on a new prototype.",
            "sample_answer": "1) Define test objectives and write realistic task scenarios without leading instructions. 2) Recruit 5 representative target users. 3) Conduct moderated sessions encouraging think-aloud protocol while recording interactions and friction points. 4) Synthesize findings using an affinity diagram and prioritize redesigns by frequency and severity.",
            "tips": "Emphasize observing what users do rather than solely what they say."
        },
        {
            "id": "ux-tech-2",
            "category": "Technical",
            "question": "What is the role of Design Tokens in a design system?",
            "sample_answer": "Design tokens are semantic, platform-agnostic variables that store visual design attributes (colors, spacing, typography scales, border radii, shadows). They create a single source of truth that synchronizes directly from Figma styles into code variables (CSS variables, JSON, iOS Swift, Android XML).",
            "tips": "Explain semantic naming (e.g., 'surface.danger' instead of 'red.500')."
        }
    ],
    "Product Manager": [
        {
            "id": "pm-tech-1",
            "category": "Technical",
            "question": "How do you prioritize competing feature requests from sales, engineering, and customers?",
            "sample_answer": "I align requests against current quarterly company objectives (OKRs) and use a framework like RICE (Reach x Impact x Confidence / Effort). I also distinguish between customer problem statements vs requested features, and ensure an explicit percentage of team capacity is reserved for technical debt and platform stability.",
            "tips": "Show comfort saying 'no' with transparent, data-backed rationale."
        },
        {
            "id": "pm-tech-2",
            "category": "Technical",
            "question": "How do you define a North Star metric for a product?",
            "sample_answer": "A North Star metric is the key metric that best captures the core customer value delivered while serving as a leading indicator of sustainable business revenue. For Spotify, it is Time Spent Listening; for Airbnb, Nights Booked. It must be actionable, measurable, and easily understood by every team member.",
            "tips": "Mention guardrail metrics that prevent gaming the North Star at the expense of quality."
        }
    ]
}

# Assemble final database
interview_db = {
    "common_hr_questions": common_hr_questions,
    "career_questions": {}
}

for career in careers:
    name = career["name"]
    specific_q = career_questions_map.get(name, [])
    # If no specific questions yet, generate 2 high-quality tailored questions based on skills
    if not specific_q:
        top_skills = career.get("skills", ["Core technologies", "Problem Solving"])[:3]
        specific_q = [
            {
                "id": f"{career['id']}-tech-1",
                "category": "Technical",
                "question": f"How do you apply {top_skills[0]} to solve core challenges in {name} projects?",
                "sample_answer": f"In {name} workflows, {top_skills[0]} is foundational for building reliable pipelines, enforcing modularity, and delivering clean specifications. I focus on best practices, error handling, and performance optimization.",
                "tips": f"Provide a specific example from a recent project where you utilized {top_skills[0]}."
            },
            {
                "id": f"{career['id']}-tech-2",
                "category": "Beginner / Practical",
                "question": f"What are the most critical tools and practices you recommend for someone starting as a {name}?",
                "sample_answer": f"Mastering {', '.join(top_skills)} along with version control (Git) and structured documentation. Building hands-on portfolio projects that address real-world use cases is the most effective way to demonstrate competence.",
                "tips": "Show passion for continuous learning and self-directed project execution."
            }
        ]
    interview_db["career_questions"][name] = specific_q

out_path = Path("backend/app/data/interview_questions.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(interview_db, f, indent=2, ensure_ascii=False)

print(f"Successfully wrote interview database with {len(interview_db['career_questions'])} career question sets to {out_path}")
