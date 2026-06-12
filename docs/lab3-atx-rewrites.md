# Lab 3 — Modernizing Legacy Apps with AWS Transform Custom (ATX)

> From the blog: *"When converting messy legacy code (like old Java EJB frameworks) into modern
> serverless code, regular text search-and-replace fails completely. AWS Transform Custom (ATX) reads
> your source code directory, maps the structural tree (Abstract Syntax Tree, or AST), and swaps out
> old code nodes for modern AWS patterns automatically."*

## Architecture

![Lab 3 Architecture — ATX Legacy Code Modernization Pipeline](images/lab3-architecture-updated.png)

> Initial blueprint overview:
>
> ![Lab 3 Blueprint Overview](images/lab3-architecture.png)

## What You'll Build

An automated pipeline that rewrites a legacy Java servlet codebase into
modern AWS Lambda handlers — no manual find-and-replace required.

---

## Step 1: Define Your Structural Rewrite Blueprint

Create a file named `modernization-blueprint.atx.yaml`. This blueprint tells the ATX engine
exactly how to dismantle a bulky, legacy Java servlet method and rewrite it into a clean,
modern AWS Lambda handler.

```yaml
version: "2026.4"
blueprintId: "servlet-to-lambda-native-rewrite"

engineSpec:
  minAtxVersion: "1.2.0"
  executionPipeline: "strict-ast-rewrite"

astMappingContext:
  sourceRootNode: "javax.servlet.http.HttpServlet"
  targetRootNode: "com.amazonaws.services.lambda.runtime.RequestHandler"

transformationRules:
  - id: "rewrite-lifecycle-methods"
    type: "MethodSignatureRestructuring"
    targetNodeCriteria:
      methodName: "doPost"
      accessModifier: "public"
      parameterTypes:
        - "javax.servlet.http.HttpServletRequest"
        - "javax.servlet.http.HttpServletResponse"
    rewritePattern:
      accessModifier: "public"
      returnType: "com.amazonaws.services.lambda.runtime.events.APIGatewayProxyResponseEvent"
      methodName: "handleRequest"
      parameterTypes:
        - "com.amazonaws.services.lambda.runtime.events.APIGatewayProxyRequestEvent"
        - "com.amazonaws.services.lambda.runtime.Context"

  - id: "inject-cloudwatch-logger"
    type: "FieldInjection"
    targetClassCriteria:
      hasAnnotation: "org.springframework.stereotype.Component"
    injectionPayload:
      annotation: "@Autowired"
      statement: "private com.amazonaws.services.lambda.runtime.LambdaLogger logger;"
```

The ready-to-use file is at `atx_blueprints/modernization-blueprint.atx.yaml` in this repo.

---

## Step 2: Run the Transformation Campaign

Execute the transformation engine directly against your technical debt repository from the command line:

```bash
# Run the transformation blueprint and compile the code immediately to verify changes
atx custom def exec \
  --project-path ./legacy-billing-service \
  --strategy-blueprint ./atx_blueprints/modernization-blueprint.atx.yaml \
  --execute-pipelines \
  --auto-fix-compilation-errors
```

The `examples/legacy-billing-service/BillingServlet.java` file in this repo is a representative
example of the legacy code that this command targets.

---

## What the Two Rules Do

| Rule ID | Type | What It Transforms |
|---------|------|--------------------|
| `rewrite-lifecycle-methods` | `MethodSignatureRestructuring` | `doPost(HttpServletRequest, HttpServletResponse)` → `handleRequest(APIGatewayProxyRequestEvent, Context)` |
| `inject-cloudwatch-logger` | `FieldInjection` | Injects `LambdaLogger` field into every `@Component` class |

---

## Try It Yourself

Point the blueprint at any legacy servlet project in your organization:

```bash
atx custom def exec \
  --project-path ./your-legacy-service \
  --strategy-blueprint ./atx_blueprints/modernization-blueprint.atx.yaml \
  --execute-pipelines \
  --auto-fix-compilation-errors
```

---

## Key Takeaway

AST-level rewrites are correct by construction — they understand code structure, not text patterns.
The same blueprint YAML is reusable across every servlet project in your organization.
