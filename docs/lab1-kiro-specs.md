# Lab 1 — Writing Your First Deterministic Spec with AWS Kiro

## What You'll Build

A Multi-Region EventBridge routing pipeline governed by an EARS specification file,
with an automated pre-commit agent that blocks insecure IAM policies before they
ever reach your AWS account.

## Why This Matters

Traditional AI assistants guess what you want. Kiro reads a specification and
executes against it deterministically. The difference: **predictable, auditable, governed code**.

---

## Step 1: Understand EARS Syntax

EARS (Easy Approach to Requirements Syntax) forces every requirement into a machine-readable pattern:

```
WHEN [Trigger Event] THE SYSTEM SHALL [Expected Result]
```

This is the contract between you and the agent. If it's not in the spec, the agent won't build it.

---

## Step 2: Review the Specification File

Open `specs/requirements.md`. You'll see four rules:

| Rule | Trigger | Expected Result |
|------|---------|----------------|
| 1 | JSON payload arrives | Validate `version_id` is semver |
| 1 (fail) | Validation fails | Block, log to CloudWatch, return 422 |
| 2 | `origin_country` = EU | Route to `eu-west-1` only |
| 2 | `origin_country` = US | Route to `us-east-1` only |
| 3 | Code committed | Scan IAM policies for wildcards |
| 4 | Agent processes request | Load DynamoDB memory first |

---

## Step 3: Set Up the Pre-Commit Hook

The hook file at `.kiro/hooks/pre-commit-guardrail.kiro.hook` is already configured.
When you run `git commit` on any `.tf`, `.json`, or `template.yaml` file, Kiro:

1. Triggers Claude 3.5 Sonnet v2 to scan the diff
2. Checks every IAM statement for wildcard `Action` or `Resource`
3. If found: **blocks the commit** and rewrites to least-privilege
4. Runs unit tests to verify the rewrite didn't break anything

**Test it yourself:**

```bash
# Create a deliberately bad IAM policy
cat > test-policy.json << 'EOF'
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": "*",
    "Resource": "*"
  }]
}
EOF

git add test-policy.json
git commit -m "test: should be blocked"
# Kiro will block this commit automatically
```

---

## Step 4: Add Your Own EARS Rule

Extend `specs/requirements.md` with a new rule:

```markdown
### Rule 5: Rate Limiting

**Trigger & Action:**
WHEN any single client IP sends more than 100 requests per minute,
THE SYSTEM SHALL return HTTP 429 and temporarily block that IP for 60 seconds.
```

Once this is in the spec, point Kiro at the file and it will generate the
infrastructure code needed to implement it.

---

## Key Takeaways

- EARS specs eliminate ambiguity between what you want and what the agent builds
- Pre-commit hooks turn security from a review step into an automated guardrail
- Deterministic spec-driven development makes AI output auditable and predictable
