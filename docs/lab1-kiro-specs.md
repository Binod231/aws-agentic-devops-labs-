# Lab 1 — Writing Your First Deterministic Spec with AWS Kiro

> From the blog: *"AWS Kiro doesn't let an AI agent guess what you want. It forces the agent to read
> an immutable specification file written in EARS (Easy Approach to Requirements Syntax)."*

## Architecture

![Lab 1 Architecture — Kiro Spec-Driven Pre-Commit Workflow](images/lab1-architecture.png)

## What You'll Build

A Multi-Region EventBridge routing pipeline governed by an EARS specification,
with an automated pre-commit agent that blocks insecure IAM policies before they
ever reach your AWS account.

---

## The Core Secret of EARS

Every requirement must follow this exact pattern:

```
WHEN [Trigger Event] THE SYSTEM SHALL [Expected Result]
```

This is the contract between you and the agent. If it's not in the spec, the agent won't build it.

---

## Step 1: Create the Project Specification File

Create a file named `requirements.md` in your project root directory. This tells Kiro
exactly how to build a regional routing pipeline without drifting off track.

```markdown
# Module: Multi-Region Event Bridge Pipeline

## Functional Specifications (EARS Syntax)

### Rule 1: Payload Validation

* **Trigger & Action:** WHEN a new JSON payload arrives via the REST API,
  THE SYSTEM SHALL verify that the `version_id` field uses correct Semantic
  Versioning (e.g., 1.0.4).

* **Failure Exception:** WHEN the validation fails, THE SYSTEM SHALL block
  the request, log a warning to CloudWatch, and return an HTTP 422 error code.

### Rule 2: Compliance-Based Routing Boundaries

* **Trigger & Action:** WHEN the incoming payload's `origin_country` field
  equals 'EU', THE SYSTEM SHALL route the traffic exclusively to the `eu-west-1` region.

* **Trigger & Action:** WHEN the incoming payload's `origin_country` field
  equals 'US', THE SYSTEM SHALL route the traffic exclusively to the `us-east-1` region.
```

The ready-to-use file is at `specs/requirements.md` in this repo.

---

## Step 2: Configure the Automated Kiro Pre-Commit Hook

To make sure no developer accidentally pushes a wide-open security group or a
messy IAM policy, we embed an agent directly into the Git workflow using a `.kiro.hook` file.

Create a file at `.kiro/hooks/pre-commit-guardrail.kiro.hook`:

```json
{
  "hookVersion": "2026.1.0",
  "meta": {
    "name": "IAM Least-Privilege Verification",
    "description": "Enforces strict security boundaries on newly written AWS infrastructure code."
  },
  "lifecycle": {
    "stage": "pre-commit",
    "trigger": "on-file-change",
    "pattern": "**/*.tf|**/*.json|**/template.yaml"
  },
  "action": {
    "type": "autonomousAgentScan",
    "engine": "claude-3-5-sonnet-v2",
    "parameters": {
      "strictMode": true,
      "maxAgentRetries": 3,
      "steeringReferences": [
        "#[[file:.kiro/steering/security-policy.md]]"
      ]
    },
    "instructions": "Scan all modified infrastructure files. If you find a wildcard ('*') inside an IAM 'Action' or 'Resource' block, block the commit. Rewrite the code using explicit permissions, and automatically run unit tests to confirm everything still passes."
  }
}
```

The ready-to-use file is at `.kiro/hooks/pre-commit-guardrail.kiro.hook` in this repo.

---

## Try It Yourself

**1. Add your own EARS rule** — open `specs/requirements.md` and add:

```markdown
### Rule 3: Rate Limiting

* **Trigger & Action:** WHEN any single client IP sends more than 100 requests per minute,
  THE SYSTEM SHALL return HTTP 429 and temporarily block that IP for 60 seconds.
```

**2. Test the pre-commit hook** — try to commit a file with a wildcard IAM policy:

```bash
# Create a deliberately insecure IAM policy
cat > test-policy.json << 'EOF'
{
  "Version": "2012-10-17",
  "Statement": [{ "Effect": "Allow", "Action": "*", "Resource": "*" }]
}
EOF

git add test-policy.json
git commit -m "test: Kiro should block this"
# The pre-commit hook fires — commit is blocked and rewritten automatically
```

---

## Key Takeaway

EARS specs eliminate ambiguity between what you want and what the agent builds.
Pre-commit hooks turn security from a manual review step into an automated, zero-effort guardrail.
