# System Architecture

Visual architecture diagrams for all three labs.

## Overall System Architecture

![Overall System Architecture](images/architecture-overview.png)

---

## Lab 1 — Kiro Spec-Driven Pre-Commit Workflow

![Lab 1 Architecture — Kiro Spec-Driven Pre-Commit Workflow](images/lab1-architecture.png)

Every `git commit` touching infrastructure files triggers an autonomous Claude 3.5 Sonnet v2 scan.
Wildcard IAM policies are blocked and rewritten before they reach your AWS account.

→ [Lab 1 Step-by-Step Guide](lab1-kiro-specs.md)

---

## Lab 2 — AgentCore Multi-Session Memory

![Lab 2 Architecture — AgentCore Multi-Session Memory with DynamoDB](images/lab2-architecture.png)

The five-step memory pattern: load context → initialize agent → execute task → learn new facts → save back to DynamoDB.
Every session is scoped and encrypted at rest.

→ [Lab 2 Step-by-Step Guide](lab2-agentcore-memory.md)

---

## Lab 3 — ATX Legacy Code Modernization

![Lab 3 Architecture — ATX Transform Pipeline (Updated)](images/lab3-architecture-updated.png)

![Lab 3 Architecture — Blueprint Overview](images/lab3-architecture.png)

AST-level transforms rewrite Java EJB servlets into AWS Lambda handlers. The pipeline
compiles and verifies the result automatically after every rule application.

→ [Lab 3 Step-by-Step Guide](lab3-atx-rewrites.md)
