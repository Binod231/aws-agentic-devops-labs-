# Changelog

All notable changes to this project will be documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
This project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] — 2026-06-12

### Added
- `specs/requirements.md` — EARS specification for Multi-Region EventBridge pipeline (4 rules)
- `.kiro/hooks/pre-commit-guardrail.kiro.hook` — IAM least-privilege pre-commit enforcement
- `.kiro/steering/security-policy.md` — agent security policy reference document
- `agentcore_runtime/app_agent.py` — Bedrock AgentCore inventory micro-agent with DynamoDB memory
- `agentcore_runtime/requirements.txt` — pinned Python dependencies
- `atx_blueprints/modernization-blueprint.atx.yaml` — ATX blueprint for Java servlet → Lambda rewrite
- `examples/sample-payload.json` — sample API request/response payloads
- `examples/legacy-servlet-example/BillingServlet.java` — legacy Java code for ATX demo
- `docs/architecture.md` — system architecture diagrams for all three labs
- `docs/lab1-kiro-specs.md` — Lab 1 step-by-step guide
- `docs/lab2-agentcore-memory.md` — Lab 2 step-by-step guide
- `docs/lab3-atx-rewrites.md` — Lab 3 step-by-step guide
- `CONTRIBUTING.md` — contribution guidelines
- `LICENSE` — MIT License
- `README.md` — full project overview and quick start guide
