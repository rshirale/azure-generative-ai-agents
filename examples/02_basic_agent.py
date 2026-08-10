#!/usr/bin/env python3
"""
Example 2: Azure AI Agent Creation and Thread Execution
Demonstrates creating a stateful agent using Azure AI Agent Service (AIProjectClient).
"""

import os
import sys
import time

# Ensure src/ is in python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from azure_ai_agents.client import get_azure_project_client, load_environment


def main():
    load_environment()
    model_deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o")

    print("⚡ Connecting to Azure AI Project...")
    try:
        project_client = get_azure_project_client()
    except Exception as e:
        print(f"❌ Project Client Error: {e}")
        print("Please configure AZURE_PROJECT_CONNECTION_STRING in your .env file.")
        return

    print("🤖 Creating Azure AI Agent...")
    try:
        agent = project_client.agents.create_agent(
            model=model_deployment,
            name="cloud-tutor-agent",
            instructions=(
                "You are an expert tutor for Azure AI services. "
                "Help developers understand AI Foundry, model deployments, and agent workflows clearly."
            ),
        )
        print(f"✅ Agent created! ID: {agent.id}")

        # Create a thread for conversation
        thread = project_client.agents.create_thread()
        print(f"🧵 Thread created! ID: {thread.id}")

        # Add message to thread
        user_prompt = "What is the key difference between Azure OpenAI Chat Completions API and Azure AI Agent Service?"
        print(f"\n💬 User Question: {user_prompt}\n")

        project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_prompt,
        )

        # Run the agent on the thread
        run = project_client.agents.create_run(
            thread_id=thread.id,
            assistant_id=agent.id,
        )
        print(f"🚀 Run started! ID: {run.id}. Polling for completion...")

        # Poll run status
        while run.status in ["queued", "in_progress"]:
            time.sleep(2)
            run = project_client.agents.get_run(thread_id=thread.id, run_id=run.id)
            print(f"   Status: {run.status}")

        if run.status == "completed":
            messages = project_client.agents.list_messages(thread_id=thread.id)
            print("\n📬 Agent Messages:\n")
            for msg in messages.data:
                if msg.role == "assistant":
                    for content_block in msg.content:
                        if hasattr(content_block, "text"):
                            print(f"🤖 Assistant: {content_block.text.value}")
        else:
            print(f"⚠️ Run failed with status: {run.status}")

        # Clean up agent
        project_client.agents.delete_agent(agent.id)
        print(f"\n🧹 Cleanup: Agent {agent.id} deleted.")

    except Exception as e:
        print(f"❌ Agent Service Error: {e}")


if __name__ == "__main__":
    main()
