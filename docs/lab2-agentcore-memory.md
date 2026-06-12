# Lab 2 — Building Multi-Session Memory with Bedrock AgentCore

## What You'll Build

An inventory micro-agent that remembers user preferences and behavioral patterns
across completely separate API sessions using a serverless DynamoDB backend.

## Why This Matters

Without persistent memory, every AI interaction starts from zero. Your agent
forgets the user's preferred reorder thresholds, discount rules, and supplier
preferences the moment the API call ends. AgentCore fixes this.

---

## Step 1: Prerequisites

You need:
- AWS CLI configured (`aws configure`)
- A DynamoDB table named `AgentCoreMemoryState` with encryption enabled
- AgentCore CLI installed (`pip install bedrock-agentcore`)

```bash
# Create the DynamoDB table
aws dynamodb create-table \
  --table-name AgentCoreMemoryState \
  --attribute-definitions AttributeName=sessionId,AttributeType=S \
  --key-schema AttributeName=sessionId,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --sse-specification Enabled=true,SSEType=KMS \
  --region us-east-1
```

---

## Step 2: Review the Agent Code

Open `agentcore_runtime/app_agent.py`. The five-step flow is:

```
1. Extract sessionId (or generate a new UUID)
2. Load historical context from DynamoDB
3. Initialize MicroAgent with loaded preferences
4. Execute the task in deterministic mode
5. Save any newly learned facts back to DynamoDB
```

The critical design decision: **step 2 happens before the agent thinks, step 5 happens after**.
This guarantees the agent always has full context and never forgets what it learned.

---

## Step 3: Install Dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r agentcore_runtime/requirements.txt
```

---

## Step 4: Run Locally

```bash
python3 agentcore_runtime/app_agent.py
```

This runs a local test payload (defined at the bottom of `app_agent.py`) and
prints the JSON response. The `sessionId` is fixed to `local-dev-test-001` so
you can run it multiple times and observe the memory building up.

---

## Step 5: Deploy to AWS Fargate

```bash
# Step 1: Configure the container runtime
agentcore configure \
  --entrypoint agentcore_runtime/app_agent.py \
  --runtime container-fargate

# Step 2: Build and launch the live AWS microservice
agentcore launch \
  --stack-name OrderProcessorAgentStack \
  --environment production
```

AgentCore generates the Dockerfile, ECR repository, ECS task definition, and
API Gateway endpoint automatically.

---

## Step 6: Test the Deployed Agent

```bash
# First request — creates a new session
curl -X POST https://<your-api-gateway-url>/process-order \
  -H "Content-Type: application/json" \
  -d @examples/sample-payload.json

# Second request — reuse the sessionId from the first response
# The agent will remember what it learned in session 1
curl -X POST https://<your-api-gateway-url>/process-order \
  -H "Content-Type: application/json" \
  -d '{"sessionId": "<paste-session-id-here>", "message": "Apply my usual preferences"}'
```

---

## Key Takeaways

- Long-term memory transforms single-turn AI into a persistent, learning system
- DynamoDB's atomic writes prevent partial state corruption
- `deterministic_mode=True` on MicroAgent ensures the same input always produces consistent output
- Session context is scoped per user — no cross-contamination between sessions
