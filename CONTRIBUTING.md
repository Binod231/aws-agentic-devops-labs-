# Contributing to aws-agentic-devops-labs

Thank you for your interest in contributing. This repository is designed to be a
community reference implementation for spec-driven, governed AI development on AWS.

All contributions are welcome — new lab examples, better ATX blueprints, additional
EARS patterns, bug fixes, and documentation improvements.

---

## How to Contribute

### 1. Fork and Clone

```bash
git clone https://github.com/<your-username>/aws-agentic-devops-labs-.git
cd aws-agentic-devops-labs-
```

### 2. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-description
```

### 3. Make Your Changes

Follow the conventions below, then commit:

```bash
git add <specific-files>
git commit -m "feat: add EARS rule for rate limiting"
```

### 4. Open a Pull Request

Push to your fork and open a PR against `main`. Include:
- **What** you changed and **why**
- Which lab(s) your change affects
- Whether you tested it end-to-end

---

## Contribution Types

### New Lab Examples
Add to `examples/` with a matching documentation file in `docs/`.
Follow the existing lab structure: overview → prerequisites → step-by-step guide → key takeaways.

### New EARS Rules
Add to `specs/requirements.md`. Every rule must follow the pattern:
```
WHEN [Trigger Event] THE SYSTEM SHALL [Expected Result]
```
Include acceptance criteria for each rule.

### New ATX Blueprints
Add YAML files to `atx_blueprints/`. Include:
- Clear `description` fields on every rule
- `verificationPipeline` steps
- A corresponding example in `examples/`

### Bug Fixes
Reference the issue number in your commit message:
```
fix: correct DynamoDB table ARN format in security policy (#42)
```

---

## Code Standards

- **Python**: Follow PEP 8. Use type hints. Add docstrings to all public functions.
- **YAML**: 2-space indentation. Comment every non-obvious field.
- **Java**: Follow Google Java Style. Use descriptive variable names.
- **Markdown**: One sentence per line for clean diffs.

---

## Commit Message Convention

```
type: short description (max 72 chars)

Optional longer explanation of what changed and why.
Reference issues: Fixes #123
```

Types: `feat`, `fix`, `docs`, `chore`, `refactor`, `test`

---

## Code of Conduct

Be respectful, constructive, and inclusive. Technical disagreements are fine —
personal attacks are not. Contributions that violate this will be removed.

---

## Questions?

Open a [GitHub Discussion](https://github.com/Binod231/aws-agentic-devops-labs-/discussions)
or leave a comment on the blog post.
