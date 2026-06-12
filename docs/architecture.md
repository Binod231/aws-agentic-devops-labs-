# System Architecture

This document describes the high-level architecture of the three labs in this repository.

---

## Lab 1 — Kiro Spec-Driven Development

```
Developer Workflow
─────────────────

  Write Code
      │
      ▼
  git commit
      │
      ▼
  ┌─────────────────────────────────────┐
  │  .kiro/hooks/pre-commit-guardrail   │
  │  ─────────────────────────────────  │
  │  Trigger: any *.tf / *.json /       │
  │           template.yaml change      │
  │                                     │
  │  Engine: Claude 3.5 Sonnet v2       │
  │  Mode:   Strict / Block & Rewrite   │
  └──────────────┬──────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
   IAM wildcard?     No wildcard?
        │                 │
        ▼                 ▼
   BLOCK commit      ✅ Commit passes
   + auto-rewrite
   + run tests
```

**Key files:**
- `specs/requirements.md` — EARS specification (the source of truth)
- `.kiro/hooks/pre-commit-guardrail.kiro.hook` — automated enforcement
- `.kiro/steering/security-policy.md` — agent instructions

---

## Lab 2 — AgentCore Memory Architecture

```
                       ┌────────────────────────┐
  HTTP POST            │  AWS Fargate Container  │
  /process-order  ───► │  agentcore_runtime/     │
                       │  app_agent.py           │
                       └──────────┬─────────────┘
                                  │
                    ┌─────────────┼─────────────┐
                    │             │             │
                    ▼             ▼             ▼
              Load Context    MicroAgent    Save Context
                    │         Execute           │
                    ▼             │             ▼
             ┌──────────┐        │        ┌──────────┐
             │ DynamoDB │        │        │ DynamoDB │
             │ Memory   │◄───────┘        │ Memory   │
             │ (Read)   │  learned facts  │ (Write)  │
             └──────────┘                └──────────┘
```

**Data flow:**
1. Request arrives → `sessionId` extracted or generated
2. Load historical `user_preferences` from DynamoDB
3. MicroAgent runs with loaded context (deterministic mode)
4. If new facts discovered → append to long-term memory
5. Atomic save back to DynamoDB
6. Return `SUCCESS` + `agentReply`

---

## Lab 3 — ATX Code Modernization Pipeline

```
  Legacy Java Repository
          │
          ▼
  ┌───────────────────┐
  │   ATX Engine      │
  │   AST Parser      │  ← Reads source tree
  └────────┬──────────┘
           │
           ▼
  ┌───────────────────┐
  │ Blueprint Rules   │  ← modernization-blueprint.atx.yaml
  │ ─────────────────│
  │ Rule 1: Method    │  javax.servlet.doPost → Lambda.handleRequest
  │ Rule 2: Logger    │  SLF4J → LambdaLogger
  │ Rule 3: Response  │  setStatus() → APIGatewayProxyResponseEvent
  │ Rule 4: EJB       │  @Stateless/@EJB → removed
  └────────┬──────────┘
           │
           ▼
  ┌───────────────────┐
  │ Verification      │
  │ ─────────────────│
  │ mvn compile       │
  │ mvn test          │
  │ mvn package       │
  └────────┬──────────┘
           │
           ▼
  Modern AWS Lambda Handler  🚀
```

---

## Infrastructure Overview

| Component | Service | Region Strategy |
|-----------|---------|-----------------|
| Agent Runtime | AWS Fargate | Multi-region (us-east-1, eu-west-1) |
| Memory Store | DynamoDB | Regional tables per compliance zone |
| Logging | CloudWatch Logs | Same region as agent |
| CI/CD Guard | Kiro Pre-Commit Hook | Developer workstation |
| Legacy Migration | ATX Engine | One-time migration job |
