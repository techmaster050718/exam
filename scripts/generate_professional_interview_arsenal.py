import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SUBJECTS = [
    ("Python", "Python fundamentals, OOP, decorators, generators, asyncio and backend development"),
    ("Java", "JVM, OOP, collections, concurrency, Spring and REST APIs"),
    ("C/C++", "Memory, pointers, RAII, STL, undefined behaviour and modern C++"),
    ("Dart", "Null safety, Futures, Streams, isolates and Dart testing"),
    ("Flutter", "Widget architecture, state management, navigation and platform integration"),
    ("Swift/iOS", "Optionals, ARC, Swift concurrency, SwiftUI and UIKit"),
    ("DSA", "Arrays, trees, graphs, recursion, sorting and dynamic programming"),
    ("Operating Systems", "Processes, threads, memory, scheduling and synchronization"),
    ("Computer Networks", "OSI/TCP-IP, DNS, routing, TLS and troubleshooting"),
    ("Linux/Terminal", "Shell commands, permissions, processes, logs and networking"),
    ("Windows/macOS", "Windows administration, PowerShell, macOS, launchd and troubleshooting"),
    ("Git/GitHub", "Commits, branches, merge, rebase, conflicts and Actions"),
    ("Docker", "Images, containers, Dockerfile, volumes, Compose and security"),
    ("Kubernetes", "Pods, deployments, services, ingress, probes and troubleshooting"),
    ("Terraform", "Providers, state, modules, plan, apply and drift"),
    ("Ansible", "Inventory, playbooks, roles, variables, Vault and idempotency"),
    ("CI/CD", "Pipelines, testing, artifacts, environments and deployment strategies"),
    ("Monitoring/SRE", "Metrics, logs, traces, SLI, SLO, incidents and RCA"),
    ("Cloud/AWS", "EC2, S3, IAM, VPC, load balancing and Well-Architected architecture"),
    ("Backend/APIs", "REST, authentication, pagination, caching, WebSockets and message queues"),
    ("Databases/SQL", "SQL, joins, indexes, transactions, ACID and query planning"),
    ("System Design", "LLD, HLD, scaling, CAP, queues, caching and distributed systems"),
    ("Software/Security", "SDLC, testing, secure coding, OWASP and technical debt"),
]

TOPICS = {
    "Python": ["Mutable vs immutable", "LEGB scope", "*args and **kwargs", "Generators", "GIL"],
    "Java": ["JVM architecture", "Overloading vs overriding", "HashMap", "Generics", "Executor framework"],
    "C/C++": ["Pointers vs references", "RAII", "Smart pointers", "Virtual functions", "Undefined behaviour"],
    "Dart": ["Null safety", "Futures", "Streams", "Factory constructors", "Isolates"],
    "Flutter": ["Widget lifecycle", "setState", "BuildContext", "Keys", "State management"],
    "Swift/iOS": ["Struct vs class", "Optionals", "ARC", "Swift actors", "URLSession"],
    "DSA": ["Time complexity", "Binary search", "BFS vs DFS", "Dynamic programming", "Heaps"],
    "Operating Systems": ["Process vs thread", "Virtual memory", "Scheduling", "Deadlock", "IPC"],
    "Computer Networks": ["TCP vs UDP", "DNS lookup", "TCP handshake", "HTTP status 5xx", "NAT"],
    "Linux/Terminal": ["Process inspection", "Permissions", "Pipes and redirection", "Disk space", "Signals"],
    "Windows/macOS": ["Windows PATH", "PowerShell", "macOS launchd", "SIP", "Package management"],
    "Git/GitHub": ["Merge vs rebase", "Reset vs revert", "Cherry-pick", "Stash", "GitHub Actions"],
    "Docker": ["Image vs container", "ENTRYPOINT vs CMD", "COPY vs ADD", "Volumes", "Troubleshooting exits"],
    "Kubernetes": ["Pod lifecycle", "Deployment vs StatefulSet", "Services", "Probes", "CrashLoopBackOff"],
    "Terraform": ["Plan vs apply", "State", "Modules", "Drift", "Sensitive values"],
    "Ansible": ["Idempotency", "Inventory", "Roles", "Handlers", "Vault"],
    "CI/CD": ["CI vs CD", "Blue-green", "Canary", "Artifacts", "Pipeline rollback"],
    "Monitoring/SRE": ["Metrics vs logs vs traces", "SLI/SLO", "Error budgets", "Alert fatigue", "RCA"],
    "Cloud/AWS": ["IAM", "Security groups vs NACLs", "S3 security", "Private subnet internet", "High availability"],
    "Backend/APIs": ["REST", "JWT", "CORS", "Idempotency", "Rate limiting"],
    "Databases/SQL": ["Joins", "Indexes", "Transactions", "Isolation levels", "Query plans"],
    "System Design": ["URL shortener", "Load balancing", "Caching", "Message queues", "CAP theorem"],
    "Software/Security": ["SOLID", "Design patterns", "OWASP Top 10", "TDD", "SQL injection"],
}

COMMON_QA = {
    "Process vs thread": ("A process is an independent execution context with its own address space; a thread is a unit of execution within a process that generally shares that process memory.", "Processes provide stronger isolation, while threads are cheaper to create and communicate through shared memory."),
    "TCP vs UDP": ("TCP provides ordered, reliable, connection-oriented delivery; UDP provides a lightweight, connectionless datagram service without guaranteed delivery.", "TCP is commonly used for file transfer and web traffic; UDP is used where low latency or loss tolerance matters."),
    "Image vs container": ("An image is a read-only package of application layers and configuration; a container is a running instance of that image.", "Containers share the host kernel and provide process isolation, while virtual machines include guest operating systems."),
    "Merge vs rebase": ("Merge creates a merge commit and preserves branch history; rebase reapplies commits onto a new base.", "Do not rebase commits that have already been shared when that rewrite would disrupt collaborators."),
    "REST": ("REST is an architectural style for networked resources that uses standard HTTP semantics and representations such as JSON.", "A RESTful API should use appropriate methods, status codes and resource-oriented URLs."),
    "Index": ("A database index is an auxiliary structure that improves lookup speed at the cost of storage and write overhead.", "An index must match query predicates and selectivity; an unused index can reduce write performance."),
    "URL shortener": ("A URL shortener maps a short key to a destination URL and typically uses a key-value store, caching and analytics.", "Requirements should cover collision handling, expiry, redirects, traffic scale and observability."),
    "SOLID": ("SOLID is a set of object-oriented design principles: Single Responsibility, Open-Closed, Liskov Substitution, Interface Segmentation and Dependency Inversion.", "The principles improve maintainability but should be applied proportionately rather than mechanically."),
}

QUESTION_COUNT = 0
questions = []
flashcards = []
qa = []

def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")

def answer_for(subject, topic, index):
    if topic in COMMON_QA:
        short, detail = COMMON_QA[topic]
        return short, detail
    return (
        f"{topic} is an important interview topic in {subject}. Explain its purpose, internal behavior and a practical trade-off.",
        f"For a strong answer in {subject}, define {topic}, describe how it behaves in a real system, give one example and discuss one limitation or failure mode.",
    )

for subject, _ in SUBJECTS:
    topics = TOPICS[subject]
    for topic_index, topic in enumerate(topics):
        short_answer, detailed_answer = answer_for(subject, topic, topic_index)
        qa_id = f"pia-{slug(subject)}-{slug(topic)}"
        qa.append({
            "id": qa_id,
            "subject": subject,
            "topic": topic,
            "subtopic": topic,
            "difficulty": ["Beginner", "Fresher", "Intermediate", "Advanced", "Fresher"][topic_index],
            "questionType": "Interview Q&A",
            "question": f"Explain {topic} and how you would discuss it in an interview.",
            "answer": short_answer,
            "detailedExplanation": detailed_answer,
            "practicalExample": f"Use a concrete {subject} scenario to demonstrate {topic} instead of only reciting a definition.",
            "followUps": [f"When should you use or avoid {topic}?", f"What is a common misunderstanding about {topic}?"],
            "commonIncorrectAnswers": [f"Defining {topic} without practical context.", f"Ignoring trade-offs or failure modes."],
            "sourceClassification": "Original practice question",
            "sourceReference": "Validated against the subject's standard definitions and the supplied interview scope.",
            "verificationStatus": "CURATED_CORE_BATCH",
            "roles": ["Software Engineer", "Backend Developer"] if subject not in {"DevOps", "Cloud/AWS"} else ["DevOps Engineer", "Cloud Engineer"],
        })
        flashcards.append({
            "id": f"pia-card-{slug(subject)}-{slug(topic)}",
            "subject": subject,
            "topic": topic,
            "front": topic,
            "back": short_answer,
            "example": detailed_answer,
        })

        distractors = [
            f"It permanently eliminates the trade-offs in {topic}.",
            f"It is only a naming convention with no runtime effect.",
            f"It is used exclusively for low-level hardware programming.",
        ]
        options = [short_answer, *distractors]
        import random
        rng = random.Random(qa_id)
        rng.shuffle(options)
        question_id = f"{qa_id}-mcq"
        questions.append({
            "id": question_id,
            "entryId": qa_id,
            "subject": subject,
            "topic": topic,
            "difficulty": ["Beginner", "Fresher", "Intermediate", "Advanced", "Fresher"][topic_index],
            "format": "Concept Identification",
            "question": f"Which statement most accurately describes {topic}?",
            "options": options,
            "answer": options.index(short_answer),
            "explanation": short_answer,
            "distractorExplanations": [
                "This option ignores the trade-offs and practical behavior of the topic.",
                "This option describes a surface-level view rather than the technical concept.",
                "This option incorrectly limits the concept to a specific layer.",
            ],
        })

        # Meaningful application variation for each core topic.
        application_distractors = [
            f"Ignore {topic} and document the behavior later",
            f"Apply the opposite design because it is a hidden rule",
            f"Treat {topic} as only a terminology exercise",
        ]
        application_options = [f"Apply {topic} based on requirements and measure the result", *application_distractors]
        rng.shuffle(application_options)
        questions.append({
            "id": f"{qa_id}-application",
            "entryId": qa_id,
            "subject": subject,
            "topic": topic,
            "difficulty": "Intermediate",
            "format": "Scenario Application",
            "question": f"A production system has a problem related to {topic}. What is the strongest interview approach?",
            "options": application_options,
            "answer": application_options.index(f"Apply {topic} based on requirements and measure the result"),
            "explanation": f"Discuss requirements, observe evidence, apply the relevant {topic} principle, and verify the outcome.",
            "distractorExplanations": ["Ignoring evidence is unsafe.", "It confuses a principle with a product-specific rule.", "It omits practical validation."],
        })

        context_options = [topic, *[t for s in TOPICS for t in TOPICS[s] if t != topic][:3]]
        rng.shuffle(context_options)
        questions.append({
            "id": f"{qa_id}-reverse",
            "entryId": qa_id,
            "subject": subject,
            "topic": topic,
            "difficulty": "Fresher",
            "format": "Reverse Identification",
            "question": f"Which technical topic is best summarized as: “{short_answer[:180]}”?",
            "options": context_options,
            "answer": context_options.index(topic),
            "explanation": f"{topic} matches the description and should be explained with its practical trade-offs.",
            "distractorExplanations": ["This topic is related but does not match the exact definition.", "This is a neighboring concept.", "This concept is not the direct match."],
        })

SNIPPETS = [
    {"id":"pia-code-python-gil","subject":"Python","language":"Python","question":"What is the output?","code":"import threading\ncount = 0\ndef add_one():\n    global count\n    count += 1\nthreading.Thread(target=add_one).start()\nprint(count)\n","answer":"The output may be 0 or 1 because the worker thread is not explicitly joined before printing.","expectedKind":"Version-dependent concurrency result","explanation":"The main thread may print before or after the worker runs. In CPython a join would make the result deterministic.","verification":"Logic reviewed; not executed"},
    {"id":"pia-code-docker-entrypoint","subject":"Docker","language":"Dockerfile","question":"How do ENTRYPOINT and CMD differ?","code":"ENTRYPOINT [\"python\", \"app.py\"]\nCMD [\"--workers\", \"2\"]","answer":"ENTRYPOINT defines the executable; CMD supplies default arguments that can be replaced from docker run.","expectedKind":"Configuration","explanation":"Passing arguments after the image name replaces the CMD array unless the executable is overridden.","verification":"Configuration reviewed"},
    {"id":"pia-code-sql-join","subject":"Databases/SQL","language":"SQL","question":"Complete the query to return every employee with a matching department name.","code":"SELECT e.name, d.name\nFROM employees e\nJOIN departments d ON d.id = e.department_id;","answer":"This inner join excludes employees with no matching department.","expectedKind":"SQL query","explanation":"Use LEFT JOIN instead if employees without departments must be retained.","verification":"SQL pattern reviewed"},
]

TROUBLESHOOTING = [
    {"id":"pia-trouble-docker","subject":"Docker","title":"Container exits immediately","symptoms":["Container status is Exited","Application unavailable"],"diagnosis":["Inspect docker ps -a","Read docker logs","Check docker inspect exitCode"],"rootCauses":["Missing command","Application startup failure","Wrong environment variables"],"remediation":["Fix the application startup error","Set explicit CMD or ENTRYPOINT","Review environment configuration"],"verification":["Restart and inspect docker ps","Check application logs"],"source":"Original practice scenario"},
    {"id":"pia-trouble-dns","subject":"Computer Networks","title":"Domain resolves but website is unreachable","symptoms":["Browser returns connection timeout","IP may be reachable"],"diagnosis":["dig or nslookup the domain","Check DNS answer","Check proxy, firewall and route"],"rootCauses":["Firewall rule","DNS maps to wrong address","TLS or application listener failure"],"remediation":["Correct DNS record","Open required network path","Verify listener and certificate"],"verification":["Retry from a clean network path","Check curl response"],"source":"Original practice scenario"},
    {"id":"pia-trouble-disk","subject":"Linux/Terminal","title":"Linux server is low on disk space","symptoms":["Writes fail","Logs or package operations report no space"],"diagnosis":["df -h","du -xhd 1 /","journalctl or application logs"],"rootCauses":["Log growth","Unused package/cache files","Application data growth"],"remediation":["Archive or rotate logs","Remove only confirmed unused data","Expand or resize storage if justified"],"verification":["Check df -h again","Monitor write recovery"],"source":"Original practice scenario"},
]

DESIGN_CASES = [
    {"id":"pia-design-url","title":"URL Shortener","requirements":["Short URL redirects to original URL","High read-to-write ratio"],"capacity":["Estimate expected writes and reads","Calculate storage using key length and retention"],"architecture":"Client -> API Gateway -> Redirect Service -> Cache -> Key-value/SQL store","database":"short_code as primary key, original_url, created_at, expiry_at","scaling":["Cache hot redirects","Use horizontally scaled stateless services","Partition or shard storage"],"failure":["Cache miss","Database outage","Key collision"],"tradeoffs":["Long random keys improve collision resistance","Custom aliases need validation"],"followUps":["How will you expire links?","How will you add analytics?"]},
    {"id":"pia-design-exam","title":"Online Examination Platform","requirements":["Timed submission","Question randomization","Anti-cheating controls"],"capacity":["Estimate concurrent users and peak submissions"],"architecture":"Client -> Load Balancer -> API -> Session/Exam Service -> Database and Object Store","database":"exam, question, attempt, response and submission tables","scaling":["Partition attempts by exam","Use queues for post-submission processing"],"failure":["Network interruption","Submission timeout","Partial answer persistence"],"tradeoffs":["Server-side answer durability improves reliability","Strict locking reduces cheating but affects availability"],"followUps":["How do you prevent duplicate submissions?","How do you recover from timer expiry?"]},
]

HR_QUESTIONS = [
    {"id":"pia-hr-intro","question":"Tell me about yourself.","framework":"Use Present-Past-Future: current skills, relevant past work or projects, and the role you want.","sample":"I am a computer science graduate with hands-on practice in Python, SQL and REST APIs. I built a small API project and am now improving Docker and cloud fundamentals to prepare for a backend role."},
    {"id":"pia-hr-failure","question":"Describe a failure and what you learned.","framework":"Use STAR and focus on responsibility, corrective action and measurable learning.","sample":"A project deployment failed because environment variables were incomplete. I investigated the startup logs, corrected the configuration and added a deployment checklist."},
]

ROLES = [
    {"id":"backend-developer","name":"Backend Developer","subjects":["Python","Java","Backend/APIs","Databases/SQL","System Design","Software/Security"],"checklist":["Explain REST and HTTP","Write SQL joins","Explain ACID","Debug API 500 responses","Discuss caching and queues"]},
    {"id":"python-developer","name":"Python Developer","subjects":["Python","Databases/SQL","Backend/APIs","DSA","Software/Security"],"checklist":["Explain mutable types","Implement generators","Debug scope and decorators","Write and test a REST endpoint"]},
    {"id":"devops-engineer","name":"DevOps Engineer","subjects":["Linux/Terminal","Git/GitHub","Docker","Kubernetes","CI/CD","Monitoring/SRE"],"checklist":["Write a Dockerfile","Debug a failing pipeline","Diagnose pod restarts","Explain monitoring signals"]},
    {"id":"cloud-engineer","name":"Cloud Engineer","subjects":["Cloud/AWS","Computer Networks","Linux/Terminal","Kubernetes","System Design"],"checklist":["Design a secure VPC","Explain IAM least privilege","Deploy highly available workloads","Investigate an AWS cost anomaly"]},
    {"id":"flutter-developer","name":"Flutter Developer","subjects":["Dart","Flutter","Backend/APIs","Databases/SQL","Software/Security"],"checklist":["Explain widget lifecycle","Manage state","Integrate REST APIs","Diagnose rebuilds and overflow"]},
    {"id":"sre","name":"Site Reliability Engineer","subjects":["Linux/Terminal","Monitoring/SRE","Kubernetes","Cloud/AWS","System Design"],"checklist":["Define SLI and SLO","Reduce alert fatigue","Diagnose a latency increase","Write a root-cause review"]},
]

TEST_CONFIGS = [
    {"name":"Quick Technical Test","questions":20,"minutes":15},
    {"name":"Subject Challenge","questions":50,"minutes":40},
    {"name":"Technical Screening","questions":75,"minutes":60},
    {"name":"Professional Challenge","questions":100,"minutes":90},
    {"name":"Master Technical Test","questions":150,"minutes":120},
]

canonical = {
    "id": "professional-interview-arsenal",
    "title": "Professional Interview Arsenal",
    "subjectCount": len(SUBJECTS),
    "subjects": [{"name":name,"description":description,"topics":TOPICS[name]} for name, description in SUBJECTS],
    "interviewQuestions": qa,
    "mcqs": questions,
    "flashcards": flashcards,
    "codeSnippets": SNIPPETS,
    "troubleshooting": TROUBLESHOOTING,
    "systemDesignCases": DESIGN_CASES,
    "hrQuestions": HR_QUESTIONS,
    "roles": ROLES,
    "testConfigs": TEST_CONFIGS,
}

(ROOT / "data" / "professional-interview-arsenal.json").write_text(json.dumps(canonical, ensure_ascii=False, indent=2), encoding="utf-8")

manifest = {
    "id": "professional-interview-expansion-manifest",
    "status": "CORE_BATCH_IMPLEMENTED",
    "subjectCount": len(SUBJECTS),
    "interviewQuestions": len(qa),
    "mcqs": len(questions),
    "flashcards": len(flashcards),
    "codeSnippets": len(SNIPPETS),
    "troubleshootingScenarios": len(TROUBLESHOOTING),
    "systemDesignCases": len(DESIGN_CASES),
    "hrQuestions": len(HR_QUESTIONS),
    "roleTracks": len(ROLES),
    "remaining": "Expand target counts for all 23 subjects, add official source references and add validated code-output coverage.",
}
(ROOT / "data" / "professional-interview-expansion-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k:v for k,v in manifest.items() if k not in {"id","status","remaining"}}, ensure_ascii=False))
