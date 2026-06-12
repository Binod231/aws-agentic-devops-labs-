---
inclusion: auto
---

# AWS Security Policy — IAM Least-Privilege Standards

This document defines the security rules that all Kiro agents must follow when
generating, reviewing, or modifying AWS infrastructure code in this repository.

## Core Principle

**Never use wildcard permissions.** Every IAM policy must grant the minimum set
of actions required for the task and nothing more.

## Forbidden Patterns

The following patterns must NEVER appear in committed infrastructure files:

```json
// ❌ FORBIDDEN — wildcard action
{ "Action": "*" }

// ❌ FORBIDDEN — wildcard resource
{ "Resource": "*" }

// ❌ FORBIDDEN — combined wildcard
{ "Effect": "Allow", "Action": "*", "Resource": "*" }
```

## Required Patterns

Every IAM statement must specify:
1. **Explicit actions** — list only the exact API calls needed (e.g., `dynamodb:GetItem`, `s3:PutObject`)
2. **Explicit resources** — use full ARN with account ID and region where possible
3. **Conditions** — add `Condition` blocks for extra constraint (e.g., source IP, MFA required)

```json
// ✅ CORRECT — explicit least-privilege statement
{
  "Effect": "Allow",
  "Action": [
    "dynamodb:GetItem",
    "dynamodb:PutItem",
    "dynamodb:UpdateItem"
  ],
  "Resource": "arn:aws:dynamodb:us-east-1:123456789012:table/AgentCoreMemoryState",
  "Condition": {
    "StringEquals": {
      "aws:RequestedRegion": ["us-east-1", "eu-west-1"]
    }
  }
}
```

## Service-Specific Rules

### DynamoDB
- Allowed: `dynamodb:GetItem`, `dynamodb:PutItem`, `dynamodb:UpdateItem`, `dynamodb:Query`
- Never allowed: `dynamodb:*`

### S3
- Allowed: `s3:GetObject`, `s3:PutObject`, `s3:DeleteObject` (scope to specific bucket ARN)
- Never allowed: `s3:*`

### Lambda
- Allowed: `lambda:InvokeFunction` (scope to specific function ARN)
- Never allowed: `lambda:*`

### CloudWatch Logs
- Allowed: `logs:CreateLogGroup`, `logs:CreateLogStream`, `logs:PutLogEvents`
- Never allowed: `logs:*`

## Enforcement

This policy is enforced automatically by the pre-commit hook at:
`.kiro/hooks/pre-commit-guardrail.kiro.hook`

Any violation blocks the commit and triggers an automated rewrite suggestion.
