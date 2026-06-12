"""
Bedrock AgentCore — Inventory Automation Agent
===============================================
A production-ready micro-agent that processes warehouse tasks while maintaining
persistent, encrypted long-term memory across separate API sessions via DynamoDB.

Author : Binod Prasad Joshi
Lab     : Part 2 — AWS Agentic DevOps Hands-On
Spec    : ../specs/requirements.md (Rules 3 & 4)

Deploy:
    agentcore configure --entrypoint app_agent.py --runtime container-fargate
    agentcore launch --stack-name OrderProcessorAgentStack --environment production
"""

import uuid
import json
import logging
from typing import Optional

from bedrock_agentcore.runtime import BedrockAgentCoreApp
from bedrock_agentcore.memory import PersistentMemoryBridge
from strands.agent import MicroAgent

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
)
logger = logging.getLogger("agentcore.inventory")

# ---------------------------------------------------------------------------
# Application Bootstrap
# ---------------------------------------------------------------------------
app = BedrockAgentCoreApp(name="InventoryAutomationSystem")

# Connect a persistent cloud storage bridge for long-term session state.
# All data is encrypted at rest using AWS-managed AES-256 keys.
memory_bridge = PersistentMemoryBridge(
    storage_provider="dynamodb",
    table_name="AgentCoreMemoryState",
    encryption_enabled=True,
)


# ---------------------------------------------------------------------------
# Request Handler
# ---------------------------------------------------------------------------
@app.entrypoint(path="/process-order")
def handle_transaction(payload: dict) -> dict:
    """
    Processes warehouse tasks while keeping memory intact across sessions.

    EARS Rule 4:
        WHEN an agent processes a new user request,
        THE SYSTEM SHALL load the existing session context from DynamoDB
        before executing any task.

    Request payload schema:
        {
            "sessionId": "optional-existing-uuid",
            "message":   "user instruction or query"
        }

    Returns:
        {
            "status":     "SUCCESS" | "ERROR",
            "sessionId":  "<uuid>",
            "agentReply": "<agent response text>"
        }
    """
    session_id: str = payload.get("sessionId", str(uuid.uuid4()))
    user_query: Optional[str] = payload.get("message")

    if not user_query:
        logger.warning("Received request with empty 'message' field. session=%s", session_id)
        return {
            "status": "ERROR",
            "sessionId": session_id,
            "agentReply": "No message provided. Please include a 'message' field in your request.",
        }

    logger.info("Handling transaction. session=%s", session_id)

    # ------------------------------------------------------------------
    # Step 1 — Load historical context from DynamoDB
    # ------------------------------------------------------------------
    active_context = memory_bridge.load_context(session_id=session_id)
    historical_traits = active_context.get_long_term_memory(key="user_preferences")

    if historical_traits:
        logger.info("Loaded existing user preferences for session=%s", session_id)
    else:
        logger.info("No prior context found — starting fresh session=%s", session_id)

    # ------------------------------------------------------------------
    # Step 2 — Initialize the MicroAgent with loaded historical context
    # ------------------------------------------------------------------
    warehouse_agent = MicroAgent(
        role="WarehouseAuditor",
        backstory=(
            f"You adjust item counts in DynamoDB. "
            f"Remember these user habits: {historical_traits or 'none yet'}"
        ),
        deterministic_mode=True,  # Ensures repeatable, spec-driven behavior
    )

    # ------------------------------------------------------------------
    # Step 3 — Execute the agent task inside the tracked session
    # ------------------------------------------------------------------
    try:
        result = warehouse_agent.execute(
            prompt=user_query,
            context=active_context,
        )
    except Exception as exc:  # pylint: disable=broad-except
        logger.error("Agent execution failed. session=%s error=%s", session_id, exc)
        return {
            "status": "ERROR",
            "sessionId": session_id,
            "agentReply": f"Agent execution failed: {exc}",
        }

    # ------------------------------------------------------------------
    # Step 4 — Persist newly discovered facts back to DynamoDB
    #
    # EARS Rule 4 (cont.):
    #   WHEN an agent discovers new user preferences or behavioral patterns,
    #   THE SYSTEM SHALL persist those facts to DynamoDB before returning.
    # ------------------------------------------------------------------
    newly_learned_facts = result.metadata.get("discovered_traits")
    if newly_learned_facts:
        active_context.append_long_term_memory(
            key="user_preferences",
            value=newly_learned_facts,
        )
        logger.info(
            "Persisted %d new user preference(s). session=%s",
            len(newly_learned_facts) if isinstance(newly_learned_facts, list) else 1,
            session_id,
        )

    # ------------------------------------------------------------------
    # Step 5 — Atomically save the full context back to DynamoDB
    # ------------------------------------------------------------------
    memory_bridge.save_context(session_id=session_id, context=active_context)
    logger.info("Context saved successfully. session=%s", session_id)

    return {
        "status": "SUCCESS",
        "sessionId": session_id,
        "agentReply": str(result.response),
    }


# ---------------------------------------------------------------------------
# Local development entrypoint
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Simulate a local test request without deploying to AWS
    test_payload = {
        "sessionId": "local-dev-test-001",
        "message": "Check current inventory levels for SKU-9988 and reorder if below threshold.",
    }
    print(json.dumps(handle_transaction(test_payload), indent=2))
