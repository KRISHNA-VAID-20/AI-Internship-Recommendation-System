"""
Personalized Learning Roadmap Generator Module
Builds structured, prerequisite-aware multi-week learning roadmaps for missing skills.
"""

from typing import Dict, List, Any, Optional
try:
    from backend.app.skill_normalizer import normalize_skill, normalize_skills, get_prerequisites
except ImportError:
    from app.skill_normalizer import normalize_skill, normalize_skills, get_prerequisites

# Detailed syllabus, practical tasks, projects, and resources per skill
SKILL_LEARNING_CONTENT: Dict[str, Dict] = {
    "Python": {
        "weekly_hours": 10,
        "topics": ["Python syntax, data types, lists, dictionaries", "Functions, modular coding, virtual environments", "File I/O, error handling, basic object-oriented concepts"],
        "exercises": ["Implement a CLI contact book", "Write a text file word frequency counter", "Build an automated JSON data parser"],
        "mini_project": "Python Automated Data Validator & Report Generator",
        "resources": [{"title": "Official Python Tutorial", "url": "https://docs.python.org/3/tutorial/"}, {"title": "Python for Everybody", "url": "https://www.py4e.com/"}]
    },
    "SQL": {
        "weekly_hours": 8,
        "topics": ["SELECT, filtering, WHERE, operators, sorting", "Aggregations (GROUP BY, HAVING), aggregate functions", "Relational JOINs (INNER, LEFT, RIGHT), subqueries and indexing"],
        "exercises": ["Query multiple tables using multi-table JOINs", "Compute rolling monthly revenue summaries", "Optimize complex query with proper indexing"],
        "mini_project": "E-Commerce Database Schema Design & Analytical Reporting Engine",
        "resources": [{"title": "PostgreSQL Official Tutorial", "url": "https://www.postgresql.org/docs/current/tutorial.html"}, {"title": "SQLBolt Interactive Lessons", "url": "https://sqlbolt.com/"}]
    },
    "Pandas": {
        "weekly_hours": 8,
        "topics": ["Series, DataFrames, loading CSV/JSON/SQL", "Handling missing values, data cleaning, type conversions", "Groupby operations, pivot tables, merging datasets"],
        "exercises": ["Clean a messy real-world housing dataset", "Compute student grade cohorts and statistical percentiles", "Merge transaction logs with customer demographics"],
        "mini_project": "Automated EDA (Exploratory Data Analysis) Dashboard Generator",
        "resources": [{"title": "Pandas Getting Started Guide", "url": "https://pandas.pydata.org/docs/getting_started/index.html"}]
    },
    "NumPy": {
        "weekly_hours": 6,
        "topics": ["N-dimensional arrays, data types, indexing & slicing", "Vectorized array operations, broadcasting rules", "Linear algebra basics, matrix multiplications, random sampling"],
        "exercises": ["Perform matrix inversion and eigenvalue analysis", "Implement vectorized Euclidean distance matrix", "Simulate Monte Carlo stock price random walks"],
        "mini_project": "Vectorized Image Filter and Numerical Signal Processor",
        "resources": [{"title": "NumPy Quickstart", "url": "https://numpy.org/doc/stable/user/quickstart.html"}]
    },
    "Machine Learning": {
        "weekly_hours": 12,
        "topics": ["Supervised vs Unsupervised learning paradigms, train/test split", "Regression & Classification algorithms (Linear, Logistic, Trees, Ensembles)", "Model evaluation metrics (Precision, Recall, F1, ROC-AUC), Hyperparameter tuning"],
        "exercises": ["Train and evaluate a Random Forest classifier on tabular data", "Perform grid search with cross-validation", "Plot confusion matrices and calibration curves"],
        "mini_project": "End-to-End Customer Churn Prediction Engine with Model Deployment",
        "resources": [{"title": "Scikit-Learn User Guide", "url": "https://scikit-learn.org/stable/user_guide.html"}]
    },
    "Deep Learning": {
        "weekly_hours": 14,
        "topics": ["Perceptrons, multi-layer neural networks, backpropagation", "Convolutional Neural Networks (CNN) for image tasks", "Transfer learning, fine-tuning pretrained architectures"],
        "exercises": ["Implement basic forward/backward pass from scratch", "Train image classifier using transfer learning", "Fine-tune ResNet on custom defect dataset"],
        "mini_project": "Vision-Based Industrial Quality Inspection Classifier",
        "resources": [{"title": "PyTorch Official Tutorials", "url": "https://pytorch.org/tutorials/"}]
    },
    "NLP": {
        "weekly_hours": 12,
        "topics": ["Text tokenization, lemmatization, stop-words removal", "TF-IDF vectorization and word embeddings (Word2Vec, GloVe)", "Transformer basics, attention mechanisms, HuggingFace pipeline"],
        "exercises": ["Build a TF-IDF text classifier for support tickets", "Compute semantic document similarity via embeddings", "Run sentiment analysis pipeline with Hugging Face"],
        "mini_project": "Automated Resume vs Job Description Semantic Matcher",
        "resources": [{"title": "Hugging Face NLP Course", "url": "https://huggingface.co/learn/nlp-course"}]
    },
    "React": {
        "weekly_hours": 10,
        "topics": ["JSX syntax, components, props, conditional rendering", "State management with useState, useEffect lifecycle", "Component composition, custom hooks, API integration"],
        "exercises": ["Build a searchable dynamic list with debounce filter", "Implement an authenticated dashboard layout", "Create a responsive data-table component with sorting"],
        "mini_project": "Interactive Portfolio & Project Showcase Web App",
        "resources": [{"title": "React Official Documentation", "url": "https://react.dev/learn"}]
    },
    "JavaScript": {
        "weekly_hours": 10,
        "topics": ["Variables, scope, closures, modern ES6+ features", "Asynchronous programming: Callbacks, Promises, async/await", "DOM manipulation, event handling, Fetch API"],
        "exercises": ["Fetch and render REST API results with loading states", "Implement custom promise-based utility library", "Build an interactive client-side form validator"],
        "mini_project": "Interactive Kanban Task Management Board",
        "resources": [{"title": "MDN JavaScript Guide", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"}]
    },
    "HTML": {
        "weekly_hours": 6,
        "topics": ["Semantic HTML elements, page structure, forms & inputs", "Accessibility (a11y), ARIA landmarks, SEO basics"],
        "exercises": ["Build accessible multi-step form with proper validation tags", "Create semantic landing page layout"],
        "mini_project": "Accessible Developer Portfolio Landing Page",
        "resources": [{"title": "MDN HTML Basics", "url": "https://developer.mozilla.org/en-US/docs/Learn/HTML"}]
    },
    "CSS": {
        "weekly_hours": 8,
        "topics": ["Box model, typography, selectors, specificity", "Flexbox & CSS Grid modern responsive layouts", "Transitions, keyframe animations, responsive media queries"],
        "exercises": ["Create complex responsive responsive card grid using Grid", "Build animated mobile navigation drawer"],
        "mini_project": "Polished Responsive SaaS Marketing Landing Page",
        "resources": [{"title": "MDN CSS Reference", "url": "https://developer.mozilla.org/en-US/docs/Web/CSS"}]
    },
    "Docker": {
        "weekly_hours": 8,
        "topics": ["Containers vs VMs, Docker architecture, client/daemon", "Writing Dockerfiles, layers, multi-stage builds", "Docker Compose for multi-container orchestration"],
        "exercises": ["Containerize a FastAPI application with Python virtualenv", "Orchestrate FastAPI + PostgreSQL using Docker Compose", "Minimize production image size using alpine multi-stage"],
        "mini_project": "Containerized Full-Stack Web Application Infrastructure",
        "resources": [{"title": "Docker Get Started Guide", "url": "https://docs.docker.com/get-started/"}]
    },
    "PostgreSQL": {
        "weekly_hours": 8,
        "topics": ["Installation, schemas, data types (JSONB, Arrays, Timestamps)", "Constraints, foreign keys, triggers, stored procedures", "Connection pooling, performance tuning, EXPLAIN ANALYZE"],
        "exercises": ["Design normalized schema with cascading foreign keys", "Write trigger to log audit records on row changes", "Analyze query execution plans with EXPLAIN"],
        "mini_project": "Production-Ready Multi-Tenant Database Architecture",
        "resources": [{"title": "PostgreSQL Documentation", "url": "https://www.postgresql.org/docs/"}]
    },
    "Linux": {
        "weekly_hours": 6,
        "topics": ["Filesystem hierarchy, navigation, permissions (chmod, chown)", "Process management (ps, kill, top, systemctl)", "Shell scripting, pipes, grep, sed, cron scheduling"],
        "exercises": ["Write bash backup script with log rotation", "Configure systemd service for Python web app", "Troubleshoot network connectivity via netstat/ss/curl"],
        "mini_project": "Automated Server Health Monitoring & Alerting Script",
        "resources": [{"title": "Linux Journey", "url": "https://linuxjourney.com/"}]
    },
    "Cybersecurity": {
        "weekly_hours": 10,
        "topics": ["CIA triad, threat modeling, common vulnerabilities (OWASP Top 10)", "Authentication, authorization, JWT, password hashing", "Network security fundamentals, firewalls, TLS/SSL"],
        "exercises": ["Audit a web app for SQL injection and XSS flaws", "Implement secure password hashing with bcrypt", "Generate and configure SSL/TLS certificates"],
        "mini_project": "Vulnerability Assessment & Security Hardening Report",
        "resources": [{"title": "OWASP Top Ten", "url": "https://owasp.org/www-project-top-ten/"}]
    },
    "Networking": {
        "weekly_hours": 8,
        "topics": ["OSI model, TCP/IP stack, IP addressing & subnetting", "DNS, HTTP/HTTPS, WebSockets protocol anatomy", "Routing, NAT, firewalls, port forwarding"],
        "exercises": ["Capture and inspect HTTP packets using Wireshark", "Trace DNS resolution pathways using dig", "Build simple client-server TCP socket in Python"],
        "mini_project": "Network Packet Analyzer & Latency Diagnostic Utility",
        "resources": [{"title": "Cloudflare Learning Center: Networking", "url": "https://www.cloudflare.com/learning/network-layer/what-is-networking/"}]
    },
    "AWS": {
        "weekly_hours": 10,
        "topics": ["Cloud fundamentals, AWS global infrastructure, IAM roles & policies", "Compute (EC2, Lambda) and Storage (S3, EBS)", "Networking on AWS (VPC, Subnets, Security Groups) and RDS"],
        "exercises": ["Deploy containerized app to AWS EC2 with security group", "Set up static website hosting on S3 with HTTPS", "Configure serverless AWS Lambda trigger"],
        "mini_project": "Highly Available Cloud Infrastructure Deployment on AWS",
        "resources": [{"title": "AWS Skill Builder", "url": "https://explore.skillbuilder.aws/"}]
    },
    "UI Design": {
        "weekly_hours": 8,
        "topics": ["Design principles: hierarchy, contrast, balance, typography", "Color theory, spacing systems, accessible contrast (WCAG)", "Design systems, reusable components, style guides"],
        "exercises": ["Create a modern design system style guide in Figma", "Redesign an inaccessible form with high WCAG compliance", "Design responsive dashboard wireframes"],
        "mini_project": "Complete SaaS Web Application UI Design System",
        "resources": [{"title": "Refactoring UI Principles", "url": "https://www.refactoringui.com/"}]
    },
    "UX Research": {
        "weekly_hours": 8,
        "topics": ["User research methodologies, user personas, journey mapping", "Usability testing, heuristic evaluations, task flows", "Information architecture, wireframing, feedback synthesis"],
        "exercises": ["Conduct heuristic evaluation of an e-commerce checkout", "Draft user interview script and synthesize findings", "Create user flow diagram for onboarding flow"],
        "mini_project": "Comprehensive UX Audit and Usability Test Case Study",
        "resources": [{"title": "Nielsen Norman Group UX Basics", "url": "https://www.nngroup.com/articles/"}]
    },
    "Figma": {
        "weekly_hours": 8,
        "topics": ["Frames, constraints, vector tools, components and variants", "Auto Layout fundamentals, responsive component cards", "Interactive prototyping, transitions, developer handoff"],
        "exercises": ["Build responsive card component using Auto Layout", "Create multi-state interactive button variant set", "Prototype clickable mobile app flow with micro-animations"],
        "mini_project": "Interactive Mobile App High-Fidelity Prototype",
        "resources": [{"title": "Figma Official Tutorials", "url": "https://help.figma.com/hc/en-us"}]
    },
    "Embedded Systems": {
        "weekly_hours": 10,
        "topics": ["Microcontroller architectures, GPIO, interrupts, timers", "Serial communication protocols (UART, SPI, I2C)", "Real-time operating systems (RTOS) concepts and memory constraints"],
        "exercises": ["Interface temperature sensor using I2C communication", "Implement timer interrupt for precise LED pulse modulation", "Write UART driver to stream telemetry logs"],
        "mini_project": "Smart Environmental Monitor with Sensor Telemetry",
        "resources": [{"title": "Embedded Systems Tutorial", "url": "https://www.embedded.com/"}]
    },
    "IoT": {
        "weekly_hours": 8,
        "topics": ["IoT ecosystem architecture, edge nodes, gateways, cloud brokers", "IoT protocols: MQTT, CoAP, HTTP, WebSockets", "Data telemetry, device management, cloud ingestion"],
        "exercises": ["Publish sensor readings over MQTT to public broker", "Subscribe to remote control commands via lightweight client", "Build threshold alerting pipeline on streaming data"],
        "mini_project": "IoT Telemetry Dashboard with Real-time Alerts",
        "resources": [{"title": "Eclipse IoT Resources", "url": "https://iot.eclipse.org/"}]
    },
    "Data Analysis": {
        "weekly_hours": 8,
        "topics": ["Data collection, exploratory analysis, hypothesis formulation", "Descriptive and inferential statistics, correlation analysis", "Executive storytelling, insight presentation, dashboarding"],
        "exercises": ["Identify key business trends in annual sales records", "Perform A/B test statistical significance calculation", "Build automated summary dashboard for stakeholders"],
        "mini_project": "Business Performance Insight & Executive Report",
        "resources": [{"title": "Khan Academy Statistics", "url": "https://www.khanacademy.org/math/statistics-probability"}]
    },
    "Database Design": {
        "weekly_hours": 8,
        "topics": ["Entity-Relationship (ER) modeling, normalization (1NF to 3NF)", "Indexing strategies, partitioning, denormalization tradeoffs", "Transaction isolation levels, ACID guarantees, concurrency"],
        "exercises": ["Design 3NF normalized schema for hospital management", "Analyze slow queries and apply composite indexes", "Simulate concurrent transactions and resolve deadlocks"],
        "mini_project": "High-Throughput Relational Database Schema Design",
        "resources": [{"title": "Database Systems Concepts", "url": "https://www.db-book.com/"}]
    },
    "Testing": {
        "weekly_hours": 6,
        "topics": ["Unit testing, integration testing, test pyramid", "Pytest framework, assertions, fixtures, parameterization", "Mocking external services, code coverage analysis"],
        "exercises": ["Write unit test suite for REST API with 90%+ coverage", "Use pytest fixtures to manage test database state", "Mock external network requests in test runners"],
        "mini_project": "Automated CI Test Suite for Internship Recommendation API",
        "resources": [{"title": "Pytest Documentation", "url": "https://docs.pytest.org/"}]
    },
    "Communication": {
        "weekly_hours": 4,
        "topics": ["Technical documentation writing, clear pull request descriptions", "Presenting technical ideas to non-technical stakeholders", "Active listening, collaborative code reviews, asynchronous communication"],
        "exercises": ["Draft technical design RFC for a new feature", "Write clear bug report with reproduction steps", "Prepare 5-minute technical presentation on a project"],
        "mini_project": "Technical Architecture Whitepaper & Presentation",
        "resources": [{"title": "Google Technical Writing Courses", "url": "https://developers.google.com/tech-writing"}]
    },
    "Computer Vision": {
        "weekly_hours": 12,
        "topics": ["Image representation, convolutions, filtering, edge detection", "YOLO & SSD architectures for real-time object detection", "Semantic segmentation, OpenCV pipelines, and edge optimization"],
        "exercises": ["Implement real-time webcam face detector", "Train custom YOLO object detector on traffic signs", "Perform semantic mask segmentation on medical images"],
        "mini_project": "Autonomous Vehicle Real-Time Perception System",
        "resources": [{"title": "OpenCV Tutorials", "url": "https://docs.opencv.org/"}]
    },
    "PyTorch": {
        "weekly_hours": 10,
        "topics": ["Tensors, Autograd, computation graphs", "Custom nn.Module architectures, loss functions, optimizers", "Dataset loaders, distributed training, TorchScript export"],
        "exercises": ["Train a CNN on CIFAR-10 from scratch", "Implement custom learning rate scheduler", "Export trained model to ONNX runtime"],
        "mini_project": "Production-Grade PyTorch Neural Classifier & Inference API",
        "resources": [{"title": "PyTorch Official Tutorials", "url": "https://pytorch.org/tutorials/"}]
    },
    "TypeScript": {
        "weekly_hours": 8,
        "topics": ["Static typing, interfaces, type aliases, union & intersection types", "Generics, utility types (Partial, Pick, Record), type narrowing", "Configuring tsconfig, strict mode, integrating with React"],
        "exercises": ["Refactor vanilla JavaScript utility library to strictly-typed TypeScript", "Create fully type-safe API client wrapper with generic responses", "Build type-safe React forms with discriminated unions"],
        "mini_project": "Type-Safe Full-Stack SaaS Application Architecture",
        "resources": [{"title": "TypeScript Handbook", "url": "https://www.typescriptlang.org/docs/"}]
    },
    "Node.js": {
        "weekly_hours": 10,
        "topics": ["Event loop, asynchronous non-blocking I/O, streams, buffers", "Express framework, routing, middleware pipelines, error handlers", "Authentication (JWT), bcrypt password hashing, database ORM"],
        "exercises": ["Build a streaming file upload server with progress tracking", "Implement token-based JWT authentication middleware", "Design high-performance REST API with rate-limiting"],
        "mini_project": "Enterprise RESTful Microservice with Authentication & Testing",
        "resources": [{"title": "Node.js Official Documentation", "url": "https://nodejs.org/docs/latest/api/"}]
    },
    "FastAPI": {
        "weekly_hours": 8,
        "topics": ["Async endpoints, Pydantic data validation schemas, type hints", "Dependency Injection, middleware, CORS, background tasks", "OpenAPI docs generation, automated testing with TestClient"],
        "exercises": ["Build CRUD API with Pydantic request & response validation", "Implement custom authentication dependency checking JWT tokens", "Write automated pytest test suite for asynchronous endpoints"],
        "mini_project": "High-Throughput Machine Learning Inference Microservice",
        "resources": [{"title": "FastAPI Official Documentation", "url": "https://fastapi.tiangolo.com/"}]
    },
    "Kubernetes": {
        "weekly_hours": 10,
        "topics": ["Pods, Deployments, ReplicaSets, Services (ClusterIP, NodePort, LoadBalancer)", "ConfigMaps, Secrets, Ingress controllers, Helm charts", "Horizontal Pod Autoscaling (HPA), rolling updates, health probes"],
        "exercises": ["Deploy containerized web app to local Minikube cluster", "Configure Ingress routing with TLS termination", "Set up autoscaling deployment triggered by CPU utilization"],
        "mini_project": "Production Multi-Tier Microservice Deployment on Kubernetes",
        "resources": [{"title": "Kubernetes Official Tutorials", "url": "https://kubernetes.io/docs/tutorials/"}]
    },
    "Power BI": {
        "weekly_hours": 8,
        "topics": ["Power Query data transformation, data modeling, star schemas", "DAX calculations (CALCULATE, RELATED, time intelligence functions)", "Interactive dashboard design, drill-throughs, executive reports"],
        "exercises": ["Clean multi-source CSV financial datasets in Power Query", "Write DAX measures for Year-over-Year revenue growth", "Create executive KPI dashboard with dynamic date filters"],
        "mini_project": "Executive Business Intelligence & Financial Performance Dashboard",
        "resources": [{"title": "Microsoft Power BI Documentation", "url": "https://learn.microsoft.com/en-us/power-bi/"}]
    }
}


def _order_skills_by_prerequisites(skills: List[str]) -> List[str]:
    """
    Topological sort of missing skills ensuring prerequisites are studied first.
    """
    norm_skills = [normalize_skill(s) for s in skills]
    ordered: List[str] = []
    visited: set = set()

    def visit(skill_name: str):
        if skill_name in visited:
            return
        prereqs = get_prerequisites(skill_name)
        for p in prereqs:
            # If prerequisite is also among the missing skills, visit it first
            if p in norm_skills and p not in visited:
                visit(p)
        visited.add(skill_name)
        ordered.append(skill_name)

    for s in norm_skills:
        visit(s)

    return ordered


def generate_learning_roadmap(
    missing_skills: List[str],
    target_role: Optional[str] = None,
    weekly_study_hours: int = 10
) -> Dict[str, Any]:
    """
    Generates a personalized multi-week learning roadmap with topics,
    exercises, mini-projects, and duration tailored to weekly hours.
    """
    if not missing_skills:
        return {
            "target_role": target_role or "Internship Role",
            "total_weeks": 0,
            "total_estimated_hours": 0,
            "weekly_study_hours": weekly_study_hours,
            "weeks": [],
            "message": "Congratulations! You already possess all required skills for this role."
        }

    ordered_skills = _order_skills_by_prerequisites(missing_skills)
    weeks: List[Dict[str, Any]] = []
    total_hours = 0
    current_week_num = 1

    for skill in ordered_skills:
        content = SKILL_LEARNING_CONTENT.get(skill, {
            "weekly_hours": 8,
            "topics": [f"{skill} fundamentals and core syntax", f"{skill} best practices and design patterns", f"Applied {skill} problem solving"],
            "exercises": [f"Basic {skill} starter tasks", f"Intermediate {skill} application challenge"],
            "mini_project": f"{skill} Practical Application Prototype",
            "resources": [{"title": f"{skill} Documentation", "url": "https://devdocs.io/"}]
        })

        base_hours = content.get("weekly_hours", 8)
        # Scale weeks needed based on user's weekly study hours
        duration_weeks = max(1, round(base_hours / max(weekly_study_hours, 1)))

        for w_idx in range(duration_weeks):
            week_topic = (
                content["topics"][w_idx] if w_idx < len(content["topics"])
                else f"Advanced {skill} integration & review"
            )
            week_exercise = (
                content["exercises"][w_idx] if w_idx < len(content["exercises"])
                else f"Hands-on exercise building {content['mini_project']}"
            )

            weeks.append({
                "week_number": current_week_num,
                "skill": skill,
                "prerequisites_satisfied": True,
                "estimated_hours": weekly_study_hours,
                "topic": week_topic,
                "practical_exercise": week_exercise,
                "is_capstone_week": (w_idx == duration_weeks - 1),
                "mini_project": content["mini_project"] if (w_idx == duration_weeks - 1) else None,
                "resources": content.get("resources", []),
                "completed": False
            })
            total_hours += weekly_study_hours
            current_week_num += 1

    # Add a final synthesis capstone week if multiple skills learned
    if len(ordered_skills) > 1:
        weeks.append({
            "week_number": current_week_num,
            "skill": "Multi-Skill Capstone",
            "prerequisites_satisfied": True,
            "estimated_hours": weekly_study_hours,
            "topic": f"Integrated Portfolio Project: Combining {', '.join(ordered_skills[:3])}",
            "practical_exercise": "Deploy an end-to-end project on GitHub with complete README documentation",
            "is_capstone_week": True,
            "mini_project": f"Production-Ready {target_role or 'Industry'} Demonstration Project",
            "resources": [{"title": "GitHub Guides", "url": "https://guides.github.com/"}],
            "completed": False
        })
        total_hours += weekly_study_hours

    return {
        "target_role": target_role or "Internship Role",
        "total_weeks": len(weeks),
        "total_estimated_hours": total_hours,
        "weekly_study_hours": weekly_study_hours,
        "skills_covered": ordered_skills,
        "weeks": weeks
    }
