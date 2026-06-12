"""
app_agent.py — Bedrock AgentCore Inventory Micro-Agent
======================================================
An inventory micro-agent that remembers previous user interactions
using a serverless DynamoDB backend.

Lab 2: Building State-Saving Multi-Session Memory in Bedrock AgentCore
Blog : Part 2 — Hands-On Lab: Implementing AWS Kiro Specs, AgentCore Memory, and ATX Rewrites
Author: Binod Prasad Joshi

Deploy:
    # Analyze your code configuration and set up target Fargate container files
    agentcore configure --entrypoint app_agent.py --runtime container-fargate

    # Build the stack and launch the active cloud runtime infrastructure
    agentcore launch --stack-name OrderProcessorAgentStack --environment production
"""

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
