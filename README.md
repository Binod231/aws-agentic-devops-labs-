# 🚀 AWS Agentic DevOps Labs

> **Part 2 Hands-On Lab** — Implementing AWS Kiro Specs, AgentCore Memory, and ATX Rewrites  
> A production-ready reference implementation for the **2026 Agentic DevOps Stack**.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![AWS](https://img.shields.io/badge/AWS-Bedrock%20AgentCore-orange?logo=amazon-aws)](https://aws.amazon.com/bedrock/)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python)](https://python.org)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## 📖 What This Is

This repository is the companion code for the blog post **"Part 2: Hands-On Lab—Implementing AWS Kiro Specs, AgentCore Memory, and ATX Rewrites"**.

It covers three real, working labs that turn AI from an erratic assistant into a **highly governed engineering asset**:

| Lab | What You Build | Key Technology |
|-----|---------------|----------------|
| **Lab 1** | Deterministic spec-driven pipeline with pre-commit guardrails | AWS Kiro + EARS Syntax |
| **Lab 2** | State-saving multi-session memory micro-agent | Bedrock AgentCore + DynamoDB |
| **Lab 3** | Legacy Java servlet → AWS Lambda automated rewrite | AWS Transform Custom (ATX) |

---

## 🗂️ Repository Structure

```
aws-agentic-devops-labs/
│
├── .kiro/
│   ├── hooks/
│   │   └── pre-commit-guardrail.kiro.hook   ← Kiro Pre-Commit Security Hook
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
│   ├── architecture.md                      ← System architecture overview
│   ├── lab1-kiro-specs.md                   ← Lab 1 deep-dive guide
│   ├── lab2-agentcore-memory.md             ← Lab 2 deep-dive guide
│   └── lab3-atx-rewrites.md                 ← Lab 3 deep-dive guide
│
├── examples/
│   ├── sample-payload.json                  ← Example API request payload
│   └── legacy-servlet-example/
│       └── BillingServlet.java              ← Sample legacy Java code to transform
│
├── CONTRIBUTING.md                          ← How to contribute
├── CHANGELOG.md                             ← Version history
├── LICENSE                                  ← MIT License
└── README.md                                ← You are here
```

---

## ⚡ Quick Start

### Prerequisites

- AWS CLI configured with appropriate permissions
- Python 3.11+
- AWS Kiro IDE extension installed
- Java 11+ (for Lab 3 legacy code example)

### 1. Clone the Repository

```bash
git clone https://github.com/Binod231/aws-agentic-devops-labs-.git
cd aws-agentic-devops-labs-
```

### 2. Set Up the Python Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r agentcore_runtime/requirements.txt
```

### 3. Run the Labs

Jump directly to the lab you want:

- **[Lab 1 →](docs/lab1-kiro-specs.md)** Write your first deterministic spec
- **[Lab 2 →](docs/lab2-agentcore-memory.md)** Build a memory-persistent agent
- **[Lab 3 →](docs/lab3-atx-rewrites.md)** Modernize legacy code with ATX

---

## 🧪 Labs Overview

### Lab 1 — Deterministic Specs with AWS Kiro

AWS Kiro forces every agent action to be traceable back to an immutable **EARS specification**:

```
WHEN [Trigger Event] THE SYSTEM SHALL [Expected Result]
```

The `specs/requirements.md` file in this repo defines a Multi-Region EventBridge pipeline with explicit routing rules for EU and US traffic, plus validation guardrails.

The `.kiro/hooks/pre-commit-guardrail.kiro.hook` embeds an autonomous security agent directly into your Git workflow — blocking any commit that contains wildcard IAM policies.

### Lab 2 — Multi-Session Memory with Bedrock AgentCore

`agentcore_runtime/app_agent.py` shows how to build an inventory micro-agent that:

- Persists long-term user context in **DynamoDB** across separate API sessions
- Loads historical preferences before every agent execution
- Saves newly discovered facts back to memory after each run
- Deploys as a containerized **AWS Fargate** microservice via `agentcore launch`

### Lab 3 — Legacy Code Modernization with ATX

`atx_blueprints/modernization-blueprint.atx.yaml` is a structural rewrite blueprint that:

- Reads your source directory's **Abstract Syntax Tree (AST)**
- Rewrites `javax.servlet.http.HttpServlet.doPost` → `AWS Lambda handleRequest`
- Injects CloudWatch logger fields automatically into Spring components
- Runs compilation verification after every transformation step

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Developer Workflow                        │
│                                                             │
│  Code Change → Kiro Pre-Commit Hook → IAM Policy Scan      │
│       ↓               ↓                      ↓             │
│  EARS Spec     Autonomous Agent Scan    Block / Rewrite     │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                   AgentCore Runtime                         │
│                                                             │
│  API Request → Load Memory (DynamoDB) → MicroAgent Exec    │
│       ↓               ↓                      ↓             │
│  sessionId    Historical Context         Save New Facts     │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    ATX Transform Engine                     │
│                                                             │
│  Legacy Java → AST Parser → Rule Matching → Code Rewrite   │
│       ↓            ↓             ↓               ↓         │
│  Servlet      Syntax Tree   Blueprint YAML   Lambda Handler │
└─────────────────────────────────────────────────────────────┘
```

---

## 🤝 Contributing

Contributions are welcome and encouraged. This repo is designed to be a community reference implementation.

See **[CONTRIBUTING.md](CONTRIBUTING.md)** for guidelines on:
- Adding new lab examples
- Improving ATX blueprints
- Adding new EARS spec patterns
- Fixing bugs or improving documentation

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 👤 Author

**Binod Prasad Joshi**  
AWS Community Builder | Agentic DevOps Advocate

- Blog: [Part 2 — AWS Agentic DevOps Hands-On Lab](#)
- GitHub: [@Binod231](https://github.com/Binod231)

---

## ⭐ If This Helped You

Star this repo and share it with your team. The goal is to make spec-driven, governed AI development the new default for every engineering team.
