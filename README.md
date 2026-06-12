# 🚀 AWS Agentic DevOps Labs

> **Part 2 Hands-On Lab** — Implementing AWS Kiro Specs, AgentCore Memory, and ATX Rewrites  
> A reference implementation for the **2026 Agentic DevOps Stack**.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![AWS](https://img.shields.io/badge/AWS-Bedrock%20AgentCore-orange?logo=amazon-aws)](https://aws.amazon.com/bedrock/)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python)](https://python.org)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## 📖 About

Companion code for the blog post **"Part 2: Hands-On Lab — Implementing AWS Kiro Specs, AgentCore Memory, and ATX Rewrites"**.

We are skipping the slide decks. We are opening our terminals and building a real, working
implementation of the 2026 agentic DevOps stack.

> *"Builders want predictable, secure code, not random guesses from an LLM."*

---

## 🧪 What's Inside

| Lab | What You Build | Key Technology |
|-----|---------------|----------------|
| **Lab 1** | Deterministic spec-driven pipeline + pre-commit IAM guardrail | AWS Kiro + EARS Syntax |
| **Lab 2** | State-saving multi-session memory micro-agent | Bedrock AgentCore + DynamoDB |
| **Lab 3** | Legacy Java servlet → AWS Lambda automated rewrite | AWS Transform Custom (ATX) |

![Overall System Architecture](docs/images/architecture-overview.png)

---

## 🗂️ Repository Structure

```
aws-agentic-devops-labs/
│
├── .kiro/
│   ├── hooks/
│   │   └── pre-commit-guardrail.kiro.hook    ← Kiro Pre-Commit Security Hook
│   └── steering/
│       └── security-policy.md               ← IAM Least-Privilege Policy Rules
│
├── agentcore_runtime/
│   ├── app_agent.py                          ← Bedrock AgentCore Inventory Agent
│   └── requirements.txt                     ← Python dependencies
│
├── atx_blueprints/
│   └── modernization-blueprint.atx.yaml     ← ATX AST Rewrite Blueprint
│
├── specs/
│   └── requirements.md                      ← EARS Specification (Kiro-compatible)
│
├── docs/
│   ├── architecture.md                      ← System architecture diagrams
│   ├── lab1-kiro-specs.md                   ← Lab 1 step-by-step guide
│   ├── lab2-agentcore-memory.md             ← Lab 2 step-by-step guide
│   └── lab3-atx-rewrites.md                 ← Lab 3 step-by-step guide
│
├── examples/
│   ├── sample-payload.json                  ← Example API request payloads
│   └── legacy-billing-service/
│       └── BillingServlet.java              ← Legacy Java code for ATX demo
│
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE
└── README.md
```

---

## ⚡ Quick Start

### Prerequisites

- AWS CLI configured (`aws configure`)
- Python 3.11+
- AWS Kiro IDE extension
- Java 11+ (for Lab 3 only)

### Clone and Set Up

```bash
git clone https://github.com/Binod231/aws-agentic-devops-labs-.git
cd aws-agentic-devops-labs-

python3 -m venv .venv
source .venv/bin/activate
pip install -r agentcore_runtime/requirements.txt
```

---

## Lab 1 — Deterministic Specs with AWS Kiro

![Lab 1 Architecture](docs/images/lab1-architecture.png)

AWS Kiro forces every agent action to be traceable back to an immutable EARS specification.

**Core EARS pattern:**
```
WHEN [Trigger Event] THE SYSTEM SHALL [Expected Result]
```

The `specs/requirements.md` file defines a Multi-Region EventBridge pipeline — payload
validation with HTTP 422 on failure, and compliance-based routing to `eu-west-1` or
`us-east-1` based on `origin_country`.

The `.kiro/hooks/pre-commit-guardrail.kiro.hook` embeds Claude 3.5 Sonnet v2 directly
into your Git workflow. Any commit touching `*.tf`, `*.json`, or `template.yaml` is
automatically scanned. Wildcard IAM policies (`"Action": "*"`) are blocked and rewritten
before they can reach your AWS account.

→ **[Full Lab 1 Guide](docs/lab1-kiro-specs.md)**

---

## Lab 2 — Multi-Session Memory with Bedrock AgentCore

![Lab 2 Architecture](docs/images/lab2-architecture.png)

`agentcore_runtime/app_agent.py` implements the five-step memory pattern:

```
1. Load existing session context from DynamoDB
2. Initialize MicroAgent with historical preferences
3. Execute the warehouse task in deterministic mode
4. If new facts discovered → append to long-term memory
5. Atomically save context back to DynamoDB
```

**Deploy to AWS Fargate:**

```bash
# Analyze your code configuration and set up target Fargate container files
agentcore configure --entrypoint app_agent.py --runtime container-fargate

# Build the stack and launch the active cloud runtime infrastructure
agentcore launch --stack-name OrderProcessorAgentStack --environment production
```

→ **[Full Lab 2 Guide](docs/lab2-agentcore-memory.md)**

---

## Lab 3 — Legacy Code Modernization with ATX

![Lab 3 Architecture](docs/images/lab3-architecture-updated.png)

`atx_blueprints/modernization-blueprint.atx.yaml` rewrites Java EJB servlets into Lambda handlers:

- `rewrite-lifecycle-methods` — `doPost(HttpServletRequest, HttpServletResponse)` → `handleRequest(APIGatewayProxyRequestEvent, Context)`
- `inject-cloudwatch-logger` — replaces SLF4J with `LambdaLogger` via `@Autowired` injection

**Run the transformation:**

```bash
# Run the transformation blueprint and compile the code immediately to verify changes
atx custom def exec \
  --project-path ./legacy-billing-service \
  --strategy-blueprint ./atx_blueprints/modernization-blueprint.atx.yaml \
  --execute-pipelines \
  --auto-fix-compilation-errors
```

→ **[Full Lab 3 Guide](docs/lab3-atx-rewrites.md)**

---

## 🏗️ Architecture

```
Developer Workflow (Lab 1)
──────────────────────────
Code Change → git commit → Kiro Pre-Commit Hook → IAM Scan → Block/Pass

AgentCore Runtime (Lab 2)
──────────────────────────
API Request → Load DynamoDB Context → MicroAgent Execute → Save New Facts → Response

ATX Transform Pipeline (Lab 3)
──────────────────────────────
Legacy Java → AST Parse → Blueprint Rules → Code Rewrite → Compile Verify → Lambda Handler
```

→ **[Full Architecture Diagrams with Images](docs/architecture.md)**

---

## 💬 Discussion

From the blog:

> *"Are you focusing on building local spec-driven guardrails first, or are you prioritizing
> cleaning up legacy systems on your team using ATX blueprints?"*

Share your answer in [GitHub Discussions](https://github.com/Binod231/aws-agentic-devops-labs-/discussions)
or in the comments on the blog post.

---

## 🤝 Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on adding
new lab examples, EARS patterns, ATX blueprints, and documentation improvements.

---

## 📄 License

MIT — see [LICENSE](LICENSE).

---

## 👤 Author

**Binod Prasad Joshi** — AWS Community Builder | Agentic DevOps Advocate  
GitHub: [@Binod231](https://github.com/Binod231)

---

⭐ Star this repo if it helped you, and share it with your team.
