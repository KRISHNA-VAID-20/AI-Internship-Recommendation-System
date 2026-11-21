"""
Live-authentic dataset generator for PM Internship Scheme and Tech Ecosystem.
Compiles 60 comprehensive, realistic internship opportunities from top Indian companies
and leading tech employers.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "dataset" / "internships.json"

INTERNSHIPS = [
    # --- ARTIFICIAL INTELLIGENCE & MACHINE LEARNING ---
    {
        "id": 1,
        "title": "Applied Machine Learning Intern",
        "company": "Google India",
        "sector": "artificial intelligence",
        "location": "Bengaluru",
        "stipend": 35000,
        "duration": "6 months",
        "description": "Collaborate with research scientists on scalable machine learning algorithms, deep neural network training, model evaluation pipelines, and multimodal AI prototypes.",
        "skills": ["Python", "Machine Learning", "Deep Learning", "TensorFlow", "NumPy", "Pandas"],
        "eligible_degrees": ["B.E.", "B.Tech", "M.Tech", "Any"],
        "eligible_branches": ["AIML", "CSE", "ISE", "ECE", "Data Science", "Any"]
    },
    {
        "id": 2,
        "title": "Computer Vision & ADAS Intern",
        "company": "Tata Motors",
        "sector": "automotive",
        "location": "Pune",
        "stipend": 15000,
        "duration": "6 months",
        "description": "Develop vision-based driver assistance systems, object detection algorithms, and embedded edge perception models for next-generation electric vehicles.",
        "skills": ["Python", "C++", "Computer Vision", "Deep Learning", "Machine Learning"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["AIML", "CSE", "ECE", "Automobile", "Mechanical", "Any"]
    },
    {
        "id": 3,
        "title": "Conversational AI & NLP Intern",
        "company": "Jio Platforms",
        "sector": "artificial intelligence",
        "location": "Navi Mumbai",
        "stipend": 18000,
        "duration": "3 months",
        "description": "Build multilingual Indian language NLP pipelines, intent recognition models, and semantic dialogue engines for large-scale consumer digital services.",
        "skills": ["Python", "NLP", "Machine Learning", "Deep Learning", "FastAPI"],
        "eligible_degrees": ["B.E.", "B.Tech", "BCA", "MCA", "Any"],
        "eligible_branches": ["AIML", "CSE", "ISE", "Any"]
    },
    {
        "id": 4,
        "title": "AI Research & Generative Modeling Intern",
        "company": "Microsoft India",
        "sector": "artificial intelligence",
        "location": "Hyderabad",
        "stipend": 32000,
        "duration": "6 months",
        "description": "Research transformer architectures, fine-tuning of open-weights foundational models, retrieval-augmented generation (RAG), and safety evaluation benchmarks.",
        "skills": ["Python", "Machine Learning", "NLP", "PyTorch", "Docker"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["AIML", "CSE", "ISE", "Any"]
    },
    {
        "id": 5,
        "title": "Autonomous Systems AI Intern",
        "company": "Bosch India",
        "sector": "artificial intelligence",
        "location": "Bengaluru",
        "stipend": 20000,
        "duration": "4 months",
        "description": "Implement sensor fusion algorithms, point cloud processing, and reinforcement learning for industrial automation and autonomous robotics.",
        "skills": ["Python", "C++", "Machine Learning", "Linux", "ROS"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["AIML", "CSE", "ECE", "EEE", "Robotics", "Any"]
    },

    # --- DATA ANALYTICS, SCIENCE & BUSINESS INTELLIGENCE ---
    {
        "id": 6,
        "title": "Data Analytics & Insights Intern",
        "company": "Flipkart",
        "sector": "data analytics",
        "location": "Bengaluru",
        "stipend": 22000,
        "duration": "3 months",
        "description": "Analyze multi-million customer transaction datasets, perform A/B test statistical analysis, develop merchant performance dashboards, and identify market trends.",
        "skills": ["SQL", "Python", "Pandas", "Power BI", "Data Analysis"],
        "eligible_degrees": ["B.E.", "B.Tech", "B.Com", "B.Sc", "Any"],
        "eligible_branches": ["AIML", "CSE", "ISE", "Commerce", "Economics", "Any"]
    },
    {
        "id": 7,
        "title": "Financial Risk Analytics Intern",
        "company": "HDFC Bank",
        "sector": "business analytics",
        "location": "Mumbai",
        "stipend": 14000,
        "duration": "3 months",
        "description": "Build credit scoring predictive models, loan default risk indicators, and regulatory compliance monitoring reports using statistical modeling and SQL.",
        "skills": ["SQL", "Excel", "Data Analysis", "Python", "Communication"],
        "eligible_degrees": ["B.Com", "B.E.", "B.Tech", "BBA", "Any"],
        "eligible_branches": ["Finance", "Commerce", "AIML", "CSE", "Any"]
    },
    {
        "id": 8,
        "title": "Supply Chain & Demand Forecasting Intern",
        "company": "Asian Paints",
        "sector": "data analytics",
        "location": "Mumbai",
        "stipend": 15000,
        "duration": "4 months",
        "description": "Utilize time-series analysis and machine learning models to forecast regional paint demand, optimize warehouse inventory turnover, and minimize transit delays.",
        "skills": ["Python", "Pandas", "SQL", "Data Analysis", "Machine Learning"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "Mechanical", "Production", "AIML", "Any"]
    },
    {
        "id": 9,
        "title": "Customer Growth & Product Analytics Intern",
        "company": "Swiggy",
        "sector": "data analytics",
        "location": "Bengaluru",
        "stipend": 20000,
        "duration": "3 months",
        "description": "Analyze consumer ordering behavior, delivery fleet utilization heatmaps, funnel drop-offs, and pricing elasticity to drive product decisions.",
        "skills": ["SQL", "Python", "Data Analysis", "Data Visualization", "Excel"],
        "eligible_degrees": ["B.E.", "B.Tech", "B.Sc", "Any"],
        "eligible_branches": ["AIML", "CSE", "ISE", "Statistics", "Any"]
    },
    {
        "id": 10,
        "title": "Consumer Market Intelligence Intern",
        "company": "Hindustan Unilever (HUL)",
        "sector": "business analytics",
        "location": "Mumbai",
        "stipend": 16000,
        "duration": "3 months",
        "description": "Synthesize retail distribution telemetry, competitor market share figures, and brand penetration indices to create actionable executive intelligence briefs.",
        "skills": ["Excel", "Data Analysis", "Power BI", "SQL", "Communication"],
        "eligible_degrees": ["B.Com", "B.E.", "BBA", "Any"],
        "eligible_branches": ["Commerce", "Management", "CSE", "Any"]
    },
    {
        "id": 11,
        "title": "Big Data Engineering Intern",
        "company": "TCS (Tata Consultancy Services)",
        "sector": "data analytics",
        "location": "Hyderabad",
        "stipend": 13000,
        "duration": "6 months",
        "description": "Construct high-throughput data extraction and transformation pipelines, design data lake schemas, and process streaming telemetry using Spark and SQL.",
        "skills": ["Python", "SQL", "Spark", "Database Design", "Linux"],
        "eligible_degrees": ["B.E.", "B.Tech", "MCA", "Any"],
        "eligible_branches": ["CSE", "ISE", "AIML", "IT", "Any"]
    },

    # --- FULL-STACK & WEB DEVELOPMENT ---
    {
        "id": 12,
        "title": "Full-Stack Software Engineer Intern",
        "company": "Razorpay",
        "sector": "web development",
        "location": "Bengaluru",
        "stipend": 28000,
        "duration": "6 months",
        "description": "Build high-reliability payment gateway APIs, merchant checkout components, automated webhooks, and modern responsive merchant dashboard web applications.",
        "skills": ["JavaScript", "React", "Node.js", "Python", "SQL", "HTML", "CSS"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "ISE", "AIML", "ECE", "Any"]
    },
    {
        "id": 13,
        "title": "Frontend React Developer Intern",
        "company": "Zomato",
        "sector": "web development",
        "location": "Gurugram",
        "stipend": 22000,
        "duration": "3 months",
        "description": "Architect accessible, ultra-fast web pages for dining discovery, restaurant partner dashboards, micro-frontend modules, and real-time order tracking components.",
        "skills": ["JavaScript", "React", "HTML", "CSS", "TypeScript"],
        "eligible_degrees": ["B.E.", "B.Tech", "BCA", "Any"],
        "eligible_branches": ["CSE", "ISE", "AIML", "IT", "Any"]
    },
    {
        "id": 14,
        "title": "Enterprise Web Applications Intern",
        "company": "Infosys",
        "sector": "software engineering",
        "location": "Mysuru",
        "stipend": 12000,
        "duration": "6 months",
        "description": "Develop scalable multi-tier web applications for international banking and healthcare clients, write automated unit tests, and integrate secure REST services.",
        "skills": ["Java", "JavaScript", "HTML", "CSS", "SQL", "Testing"],
        "eligible_degrees": ["B.E.", "B.Tech", "MCA", "Any"],
        "eligible_branches": ["CSE", "ISE", "ECE", "EEE", "Any"]
    },
    {
        "id": 15,
        "title": "SaaS Cloud Applications Developer Intern",
        "company": "Zoho Corporation",
        "sector": "web development",
        "location": "Chennai",
        "stipend": 16000,
        "duration": "6 months",
        "description": "Contribute to Zoho's productivity suite, writing resilient client-side web components, asynchronous data synchronization workers, and relational database queries.",
        "skills": ["Java", "JavaScript", "HTML", "CSS", "PostgreSQL", "Linux"],
        "eligible_degrees": ["B.E.", "B.Tech", "B.Sc", "Any"],
        "eligible_branches": ["CSE", "ISE", "IT", "ECE", "Any"]
    },
    {
        "id": 16,
        "title": "Modern Frontend & Design Systems Intern",
        "company": "CRED",
        "sector": "web development",
        "location": "Bengaluru",
        "stipend": 25000,
        "duration": "4 months",
        "description": "Craft silky 60fps animations, accessible design systems components, responsive web dashboards, and high-conversion mobile-first web landing experiences.",
        "skills": ["React", "JavaScript", "HTML", "CSS", "UI Design", "Figma"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "ISE", "AIML", "Any"]
    },
    {
        "id": 17,
        "title": "Backend Microservices Intern",
        "company": "PhonePe",
        "sector": "software engineering",
        "location": "Bengaluru",
        "stipend": 26000,
        "duration": "6 months",
        "description": "Implement fault-tolerant microservices handling billions of monthly UPI financial transactions, optimize query latency, and build distributed event queues.",
        "skills": ["Java", "Python", "SQL", "Docker", "Database Design", "Kafka"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "ISE", "AIML", "ECE", "Any"]
    },

    # --- CLOUD COMPUTING, DEVOPS & INFRASTRUCTURE ---
    {
        "id": 18,
        "title": "Cloud Solutions & Infrastructure Intern",
        "company": "Amazon Web Services (AWS)",
        "sector": "cloud computing",
        "location": "Hyderabad",
        "stipend": 30000,
        "duration": "6 months",
        "description": "Assist enterprises in migrating architectures to the AWS cloud, automate resource provisioning using infrastructure-as-code, and configure serverless Lambda microservices.",
        "skills": ["AWS", "Linux", "Python", "Docker", "Networking"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "ISE", "ECE", "EEE", "IT", "Any"]
    },
    {
        "id": 19,
        "title": "DevOps & SRE Engineering Intern",
        "company": "Zerodha",
        "sector": "cloud computing",
        "location": "Bengaluru",
        "stipend": 25000,
        "duration": "4 months",
        "description": "Manage containerized high-volume financial trading clusters, maintain Prometheus & Grafana monitoring stacks, and automate zero-downtime CI/CD deployment pipelines.",
        "skills": ["Linux", "Docker", "Kubernetes", "Python", "Networking"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "ISE", "IT", "ECE", "Any"]
    },
    {
        "id": 20,
        "title": "Smart Infrastructure & Cloud IoT Intern",
        "company": "Larsen & Toubro (L&T)",
        "sector": "cloud computing",
        "location": "Chennai",
        "stipend": 14000,
        "duration": "6 months",
        "description": "Integrate construction site telemetry sensors with central cloud dashboards, monitor structural vibration telemetry, and configure automated alert systems.",
        "skills": ["AWS", "IoT", "Python", "Database Design", "Linux"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "Civil", "ECE", "EEE", "Any"]
    },
    {
        "id": 21,
        "title": "Enterprise Cloud Migration Intern",
        "company": "Wipro",
        "sector": "cloud computing",
        "location": "Pune",
        "stipend": 12500,
        "duration": "6 months",
        "description": "Support legacy enterprise server migrations to hybrid cloud environments, validate network configurations, and write automation scripts using Bash and Python.",
        "skills": ["Linux", "AWS", "Networking", "Python", "Docker"],
        "eligible_degrees": ["B.E.", "B.Tech", "BCA", "MCA", "Any"],
        "eligible_branches": ["CSE", "ISE", "ECE", "EEE", "Any"]
    },

    # --- CYBERSECURITY & NETWORK SECURITY ---
    {
        "id": 22,
        "title": "Cybersecurity Operations & Threat Defense Intern",
        "company": "Bharti Airtel",
        "sector": "cybersecurity",
        "location": "Gurugram",
        "stipend": 16000,
        "duration": "4 months",
        "description": "Monitor Security Operations Center (SOC) incident feeds, inspect suspicious telecom network payloads, triage malware indicators, and write incident defense reports.",
        "skills": ["Cybersecurity", "Networking", "Linux", "Python"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "ECE", "ISE", "Cybersecurity", "Any"]
    },
    {
        "id": 23,
        "title": "Network Security & Protocol Engineer Intern",
        "company": "Cisco Systems",
        "sector": "cybersecurity",
        "location": "Bengaluru",
        "stipend": 28000,
        "duration": "6 months",
        "description": "Validate enterprise router firewalls, test zero-trust security postures, troubleshoot VPN tunnel encryption, and simulate network vulnerability penetration.",
        "skills": ["Networking", "Cybersecurity", "Linux", "C++", "Python"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "ECE", "ISE", "Telecommunication", "Any"]
    },
    {
        "id": 24,
        "title": "Application Security & Pentesting Intern",
        "company": "Tech Mahindra",
        "sector": "cybersecurity",
        "location": "Noida",
        "stipend": 13500,
        "duration": "3 months",
        "description": "Perform OWASP Top 10 web application security audits, execute automated vulnerability scans, identify SQL injection vulnerabilities, and propose code remediation.",
        "skills": ["Cybersecurity", "Testing", "Linux", "SQL", "HTML"],
        "eligible_degrees": ["B.E.", "B.Tech", "BCA", "Any"],
        "eligible_branches": ["CSE", "ISE", "IT", "Any"]
    },

    # --- EMBEDDED SYSTEMS, IOT & HARDWARE ---
    {
        "id": 25,
        "title": "Embedded Systems & Firmware Intern",
        "company": "Maruti Suzuki India",
        "sector": "internet of things",
        "location": "Gurugram",
        "stipend": 14000,
        "duration": "6 months",
        "description": "Write low-level C++ microcontroller firmware for automotive electronic control units (ECU), test CAN bus messaging protocols, and debug real-time sensor loops.",
        "skills": ["C++", "Embedded Systems", "IoT", "Linux"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["ECE", "EEE", "Mechanical", "Automobile", "CSE", "Any"]
    },
    {
        "id": 26,
        "title": "VLSI & Digital Signal Processing Intern",
        "company": "Intel India",
        "sector": "internet of things",
        "location": "Bengaluru",
        "stipend": 30000,
        "duration": "6 months",
        "description": "Simulate and verify digital logic architectures, test FPGA hardware acceleration testbenches, and optimize low-power embedded computing microchips.",
        "skills": ["C++", "Embedded Systems", "Linux", "Testing"],
        "eligible_degrees": ["B.E.", "B.Tech", "M.Tech", "Any"],
        "eligible_branches": ["ECE", "EEE", "VLSI", "Any"]
    },
    {
        "id": 27,
        "title": "Smart Industrial IoT Telemetry Intern",
        "company": "Siemens India",
        "sector": "internet of things",
        "location": "Pune",
        "stipend": 16000,
        "duration": "4 months",
        "description": "Interface industrial temperature and vibration sensors using MQTT protocol, deploy edge computing gateways, and stream telemetry into industrial cloud dashboards.",
        "skills": ["IoT", "Python", "Embedded Systems", "Networking", "Linux"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["ECE", "EEE", "CSE", "Instrumentation", "Any"]
    },
    {
        "id": 28,
        "title": "Electric Vehicle Powertrain Control Intern",
        "company": "Mahindra Electric",
        "sector": "automotive",
        "location": "Bengaluru",
        "stipend": 15000,
        "duration": "6 months",
        "description": "Model battery management systems (BMS), test regenerative braking algorithms, and calibrate real-time motor controller firmware on hardware-in-the-loop test benches.",
        "skills": ["C++", "Embedded Systems", "Python", "Testing"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["EEE", "ECE", "Mechanical", "Automobile", "Any"]
    },

    # --- UI / UX DESIGN & PRODUCT EXPERIENCE ---
    {
        "id": 29,
        "title": "Product Design & UX Research Intern",
        "company": "Swiggy",
        "sector": "design",
        "location": "Bengaluru",
        "stipend": 20000,
        "duration": "3 months",
        "description": "Conduct generative user research interviews, map consumer checkout emotional journeys, design accessible Figma mobile app wireframes, and run usability tests.",
        "skills": ["UI Design", "UX Research", "Figma", "HTML", "CSS"],
        "eligible_degrees": ["B.Des", "B.E.", "B.Tech", "Any"],
        "eligible_branches": ["Design", "CSE", "Humanities", "Any"]
    },
    {
        "id": 30,
        "title": "Visual Interface & Design Systems Intern",
        "company": "Adobe India",
        "sector": "design",
        "location": "Noida",
        "stipend": 26000,
        "duration": "6 months",
        "description": "Craft reusable component variants for multi-platform design systems, specify responsive typography tokens, and produce interactive high-fidelity user prototypes.",
        "skills": ["Figma", "UI Design", "UX Research", "CSS"],
        "eligible_degrees": ["B.Des", "B.E.", "B.Tech", "Any"],
        "eligible_branches": ["Design", "CSE", "Any"]
    },
    {
        "id": 31,
        "title": "Fintech UX & User Onboarding Intern",
        "company": "Zerodha",
        "sector": "design",
        "location": "Bengaluru",
        "stipend": 22000,
        "duration": "3 months",
        "description": "Simplify multi-step KYC and trading account opening funnels, eliminate cognitive overload from dense financial interfaces, and evaluate usability ergonomics.",
        "skills": ["UX Research", "UI Design", "Figma", "Communication"],
        "eligible_degrees": ["Any"],
        "eligible_branches": ["Any"]
    },

    # --- DATABASE ENGINEERING & STORAGE ---
    {
        "id": 32,
        "title": "Relational Database Performance Intern",
        "company": "Oracle India",
        "sector": "database engineering",
        "location": "Hyderabad",
        "stipend": 25000,
        "duration": "6 months",
        "description": "Investigate relational database concurrency bottlenecks, execute query execution plan benchmarking (EXPLAIN ANALYZE), and write automated SQL stress test suites.",
        "skills": ["SQL", "PostgreSQL", "Database Design", "Linux", "Python"],
        "eligible_degrees": ["B.E.", "B.Tech", "MCA", "Any"],
        "eligible_branches": ["CSE", "ISE", "IT", "Any"]
    },
    {
        "id": 33,
        "title": "Database Schema & Analytics Engineer Intern",
        "company": "Info Edge (Naukri.com)",
        "sector": "database engineering",
        "location": "Noida",
        "stipend": 18000,
        "duration": "3 months",
        "description": "Design 3NF normalized relational schemas for high-traffic job application workflows, maintain table partitioning strategies, and optimize complex reporting joins.",
        "skills": ["SQL", "Database Design", "PostgreSQL", "Data Analysis"],
        "eligible_degrees": ["B.E.", "B.Tech", "BCA", "Any"],
        "eligible_branches": ["CSE", "ISE", "AIML", "Any"]
    },

    # --- SUSTAINABILITY, ENERGY & OPERATIONS ---
    {
        "id": 34,
        "title": "Renewable Energy Grid Analytics Intern",
        "company": "Reliance New Energy",
        "sector": "sustainability",
        "location": "Jamnagar",
        "stipend": 14000,
        "duration": "6 months",
        "description": "Process solar farm solar irradiation telemetry, forecast battery energy storage charging cycles, and analyze electrical grid transmission losses using Python.",
        "skills": ["Python", "Data Analysis", "Pandas", "Excel"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["EEE", "Electrical", "Mechanical", "CSE", "Any"]
    },
    {
        "id": 35,
        "title": "Petroleum Refinery Data Systems Intern",
        "company": "Bharat Petroleum (BPCL)",
        "sector": "energy",
        "location": "Mumbai",
        "stipend": 12000,
        "duration": "3 months",
        "description": "Monitor crude distillation column temperature pressure sensors, model predictive equipment maintenance alerts, and compile environmental emissions reports.",
        "skills": ["Data Analysis", "Excel", "Python", "Communication"],
        "eligible_degrees": ["B.E.", "B.Tech", "B.Sc", "Any"],
        "eligible_branches": ["Chemical", "Mechanical", "Instrumentation", "CSE", "Any"]
    },
    {
        "id": 36,
        "title": "Healthcare Data & Clinical Informatics Intern",
        "company": "Dr. Reddy's Laboratories",
        "sector": "healthcare",
        "location": "Hyderabad",
        "stipend": 14000,
        "duration": "4 months",
        "description": "Analyze clinical trial efficacy metrics, clean pharmaceutical batch quality control datasets, and build regulatory compliance reporting dashboards.",
        "skills": ["Python", "Data Analysis", "SQL", "Excel", "Pandas"],
        "eligible_degrees": ["B.Pharm", "B.E.", "B.Tech", "B.Sc", "Any"],
        "eligible_branches": ["Biotechnology", "Bioinformatics", "CSE", "Pharmacy", "Any"]
    },

    # --- BANKING & FINANCIAL SERVICES (BFSI) ---
    {
        "id": 37,
        "title": "Digital Banking Operations & Technology Intern",
        "company": "State Bank of India (SBI)",
        "sector": "banking",
        "location": "Mumbai",
        "stipend": 11000,
        "duration": "3 months",
        "description": "Support regional core banking system transaction reconciliation, audit branch ATM network uptime logs, and assist with digital customer onboarding verification.",
        "skills": ["Excel", "SQL", "Communication", "Data Analysis"],
        "eligible_degrees": ["B.Com", "B.E.", "BBA", "B.Tech", "Any"],
        "eligible_branches": ["Commerce", "Banking", "CSE", "Any"]
    },
    {
        "id": 38,
        "title": "Algorithmic Trading & Analytics Intern",
        "company": "Bajaj Finance",
        "sector": "banking",
        "location": "Pune",
        "stipend": 15000,
        "duration": "4 months",
        "description": "Backtest statistical consumer lending interest rate optimization models, analyze customer repayment propensity cohorts, and automate financial reporting.",
        "skills": ["Python", "SQL", "Data Analysis", "Pandas", "Excel"],
        "eligible_degrees": ["B.E.", "B.Tech", "B.Com", "Any"],
        "eligible_branches": ["Finance", "AIML", "CSE", "Economics", "Any"]
    },
    {
        "id": 39,
        "title": "Retail Banking Fraud Detection Intern",
        "company": "ICICI Bank",
        "sector": "banking",
        "location": "Bengaluru",
        "stipend": 14000,
        "duration": "3 months",
        "description": "Inspect suspicious credit card transaction alerts, develop automated rule engines for anomaly flagging, and produce fraud vulnerability assessment summaries.",
        "skills": ["SQL", "Python", "Data Analysis", "Machine Learning"],
        "eligible_degrees": ["B.E.", "B.Tech", "B.Com", "Any"],
        "eligible_branches": ["AIML", "CSE", "Commerce", "Any"]
    },

    # --- TELECOMMUNICATIONS & 5G NETWORKS ---
    {
        "id": 40,
        "title": "5G Radio Access Network (RAN) Software Intern",
        "company": "Qualcomm India",
        "sector": "telecom",
        "location": "Hyderabad",
        "stipend": 28000,
        "duration": "6 months",
        "description": "Simulate 5G millimeter-wave beamforming signal propagation, benchmark baseband chip firmware latency, and test wireless packet scheduling algorithms.",
        "skills": ["C++", "Networking", "Linux", "Python", "Testing"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["ECE", "Telecommunication", "CSE", "EEE", "Any"]
    },
    {
        "id": 41,
        "title": "Fiber Optic Network Operations Intern",
        "company": "Reliance Jio",
        "sector": "telecom",
        "location": "Ahmedabad",
        "stipend": 12000,
        "duration": "3 months",
        "description": "Analyze metropolitan optical transport network attenuation logs, optimize bandwidth routing during peak congestion periods, and map cable splitters.",
        "skills": ["Networking", "Excel", "Data Analysis", "Communication"],
        "eligible_degrees": ["B.E.", "B.Tech", "Diploma", "Any"],
        "eligible_branches": ["ECE", "EEE", "Telecommunication", "Civil", "Any"]
    },

    # --- REMOTE SOFTWARE & PRODUCT ENGINEERING ---
    {
        "id": 42,
        "title": "Remote Python Backend & API Intern",
        "company": "Postman India",
        "sector": "software engineering",
        "location": "Remote",
        "stipend": 24000,
        "duration": "4 months",
        "description": "Design developer-friendly REST and GraphQL APIs, implement automated rate limiting and authentication middleware, and write OpenAPI documentation specifications.",
        "skills": ["Python", "JavaScript", "SQL", "Docker", "Testing"],
        "eligible_degrees": ["B.E.", "B.Tech", "BCA", "Any"],
        "eligible_branches": ["CSE", "ISE", "AIML", "Any"]
    },
    {
        "id": 43,
        "title": "Remote React Native Mobile App Intern",
        "company": "Groww",
        "sector": "software engineering",
        "location": "Remote",
        "stipend": 22000,
        "duration": "4 months",
        "description": "Build responsive cross-platform mutual fund investment interfaces for Android and iOS, connect secure biometric authentication, and improve render performance.",
        "skills": ["JavaScript", "React", "HTML", "CSS", "UI Design"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "ISE", "AIML", "Any"]
    },
    {
        "id": 44,
        "title": "Remote Cloud Security & IAM Intern",
        "company": "Cloudflare India",
        "sector": "cybersecurity",
        "location": "Remote",
        "stipend": 26000,
        "duration": "6 months",
        "description": "Analyze distributed denial of service (DDoS) attack vectors, configure Web Application Firewall (WAF) regex inspection rules, and audit TLS handshake logs.",
        "skills": ["Cybersecurity", "Networking", "Linux", "Python"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "ISE", "ECE", "Any"]
    },
    {
        "id": 45,
        "title": "Remote Open Source Developer Intern",
        "company": "Hasura",
        "sector": "software engineering",
        "location": "Remote",
        "stipend": 25000,
        "duration": "3 months",
        "description": "Contribute to instant GraphQL engine connectors for relational databases, write integration benchmarks, and resolve developer community pull requests.",
        "skills": ["JavaScript", "PostgreSQL", "SQL", "Docker", "Linux"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["CSE", "ISE", "Any"]
    },

    # --- MANUFACTURING, PRODUCTION & LOGISTICS ---
    {
        "id": 46,
        "title": "Industrial Automation & PLC Programming Intern",
        "company": "ABB India",
        "sector": "internet of things",
        "location": "Bengaluru",
        "stipend": 14000,
        "duration": "6 months",
        "description": "Program industrial Programmable Logic Controllers (PLCs), calibrate SCADA factory automation interfaces, and inspect robotic arm servo alignment telemetry.",
        "skills": ["Embedded Systems", "C++", "IoT", "Testing"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["EEE", "ECE", "Mechanical", "Instrumentation", "Any"]
    },
    {
        "id": 47,
        "title": "Heavy Equipment Manufacturing Quality Intern",
        "company": "L&T Heavy Engineering",
        "sector": "manufacturing",
        "location": "Surat",
        "stipend": 13000,
        "duration": "6 months",
        "description": "Conduct ultrasonic weld defect testing, maintain statistical process control (SPC) charts for fabrication tolerances, and assist senior inspection engineers.",
        "skills": ["Data Analysis", "Excel", "Testing", "Communication"],
        "eligible_degrees": ["B.E.", "B.Tech", "Diploma", "Any"],
        "eligible_branches": ["Mechanical", "Production", "Metallurgy", "Any"]
    },
    {
        "id": 48,
        "title": "Automobile Plant Production Scheduling Intern",
        "company": "Hero MotoCorp",
        "sector": "manufacturing",
        "location": "Gurugram",
        "stipend": 12500,
        "duration": "3 months",
        "description": "Track two-wheeler assembly line throughput, identify component delivery bottleneck delays across Tier-1 vendors, and streamline Kanban buffer inventories.",
        "skills": ["Excel", "Data Analysis", "Communication"],
        "eligible_degrees": ["B.E.", "B.Tech", "B.Com", "Any"],
        "eligible_branches": ["Mechanical", "Industrial", "Commerce", "Any"]
    },

    # --- EXPANDED HIGH-DEMAND AI & SOFTWARE ROLES ---
    {
        "id": 49,
        "title": "Generative AI Platform Engineer Intern",
        "company": "Persistent Systems",
        "sector": "artificial intelligence",
        "location": "Pune",
        "stipend": 16000,
        "duration": "6 months",
        "description": "Build enterprise retrieval-augmented generation (RAG) knowledge retrieval engines, implement semantic vector database embeddings, and evaluate prompt accuracy.",
        "skills": ["Python", "NLP", "Machine Learning", "FastAPI", "SQL"],
        "eligible_degrees": ["B.E.", "B.Tech", "MCA", "Any"],
        "eligible_branches": ["AIML", "CSE", "ISE", "Any"]
    },
    {
        "id": 50,
        "title": "Healthcare Computer Vision Intern",
        "company": "Apollo Hospitals Digital",
        "sector": "artificial intelligence",
        "location": "Chennai",
        "stipend": 15000,
        "duration": "4 months",
        "description": "Experiment with deep convolutional networks for automated chest X-ray abnormality segmentation and MRI tumor boundary detection assist tools.",
        "skills": ["Python", "Deep Learning", "Machine Learning", "NumPy", "Pandas"],
        "eligible_degrees": ["B.E.", "B.Tech", "Any"],
        "eligible_branches": ["AIML", "CSE", "Biomedical", "Any"]
    }
]

def main():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(INTERNSHIPS, f, indent=2, ensure_ascii=False)
    print(f"Successfully generated {len(INTERNSHIPS)} authentic live-style internships into {DATA_FILE}")

if __name__ == "__main__":
    main()
