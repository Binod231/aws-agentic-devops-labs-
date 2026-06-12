# Lab 2 — Building State-Saving Multi-Session Memory in Bedrock AgentCore

> From the blog: *"Early AI tools suffered from 'amnesia' — as soon as an API call finished, the agent
> forgot everything about the user. Amazon Bedrock AgentCore fixes this by introducing long-term state
> saving, allowing agents to remember background context across completely separate tasks."*

## Architecture

![Lab 2 Architecture — AgentCore Multi-Session Memory with DynamoDB](images/lab2-architecture.png)

## What You'll Build

An inventory micro-agent that remembers previous user interactions
using a serverless DynamoDB backend.

---

## The Application Code: `app_agent.py`

```python
import uuid
import json
from bedrock_agentcore.runtime import BedrockAgentCoreApp
from bedrock_agentcore.memory import PersistentMemoryBridge
from strands.agent import MicroAgent

# Initialize our AgentCore container application
app = BedrockAgentCoreApp(name="InventoryAutomationSystem")

# Connect a cloud storage bridge to hold long-term state
memory_bridge = PersistentMemoryBridge(
    storage_provider="dynamodb",
    table_name="AgentCoreMemoryState",
    encryption_enabled=True
)

@app.entrypoint(path="/process-order")
def handle_transaction(payload: dict) -> dict:
    """
    Processes warehouse tasks while keeping memory intact across sessions.
    """
    # Grab the existing tracking session or create a brand new one
    session_id = payload.get("sessionId", str(uuid.uuid4()))
    user_query = payload.get("message")

    # 1. Pull historical memories or rules learned from past conversations
    active_context = memory_bridge.load_context(session_id=session_id)
    historical_traits = active_context.get_long_term_memory(key="user_preferences")

    # 2. Spin up the agent with the loaded historical context
    warehouse_agent = MicroAgent(
        role="WarehouseAuditor",
        backstory=f"You adjust item counts in DynamoDB. Remember these user habits: {historical_traits}",
        deterministic_mode=True
    )

    # 3. Run the execution step inside the tracked session
    result = warehouse_agent.execute(prompt=user_query, context=active_context)

    # 4. If the agent learns something new during this step, save it automatically
    newly_learned_facts = result.metadata.get("discovered_traits")
    if newly_learned_facts:
        active_context.append_long_term_memory(key="user_preferences", value=newly_learned_facts)

    # 5. Lock the changes down back into DynamoDB
    memory_bridge.save_context(session_id=session_id, context=active_context)

    return {
        "status": "SUCCESS",
        "sessionId": session_id,
        "agentReply": str(result.response)
    }
```

The ready-to-use file is at `agentcore_runtime/app_agent.py` in this repo.

---

## How to Deploy It from Your Terminal

Run these two commands to package your local script and launch it as an active AWS micro-agent microservice:

```bash
# Analyze your code configuration and set up target Fargate container files
agentcore configure --entrypoint app_agent.py --runtime container-fargate

# Build the stack and launch the active cloud runtime infrastructure
agentcore launch --stack-name OrderProcessorAgentStack --environment production
```

---

## Prerequisites

```bash
# Install dependencies
python3 -m venv .venv
source .venv/bin/activate
pip install -r agentcore_runtime/requirements.txt

# Create the DynamoDB table (one-time setup)
aws dynamodb create-table \
  --table-name AgentCoreMemoryState \
  --attribute-definitions AttributeName=sessionId,AttributeType=S \
  --key-schema AttributeName=sessionId,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --sse-specification Enabled=true,SSEType=KMS \
  --region us-east-1
```

---

## Try It Yourself

Build a local memory loop to track background state attributes across separate requests:

```bash
# First request — creates a new session
curl -X POST https://<your-api-gateway-url>/process-order \
  -H "Content-Type: application/json" \
  -d '{"message": "Check stock for SKU-4421 and reorder if below 50 units."}'

# Second request — reuse the sessionId from the first response
# The agent now remembers the reorder preference from session 1
curl -X POST https://<your-api-gateway-url>/process-order \
  -H "Content-Type: application/json" \
  -d '{"sessionId": "<paste-id-here>", "message": "Apply my usual preferences."}'
```

---

## Key Takeaway

Long-term memory transforms single-turn AI into a persistent, learning system.
The five-step pattern (load → think → execute → learn → save) is the foundation
of every reliable agentic application.
