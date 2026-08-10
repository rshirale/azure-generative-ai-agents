#!/usr/bin/env python3
"""
Example 1: Chat completion using Azure AI Foundry / Azure OpenAI Model Catalog
Demonstrates calling deployed models via OpenAI-compatible Responses API.
"""

import os
import sys

# Ensure src/ is in python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from azure_ai_agents.client import get_azure_openai_client, load_environment


def main():
    load_environment()
    deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o")

    print("⚡ Initializing Azure OpenAI Client...")
    try:
        client = get_azure_openai_client()
    except Exception as e:
        print(f"❌ Setup Error: {e}")
        print("Please configure your .env file with valid Azure OpenAI credentials.")
        return

    prompt = "Explain what an Azure AI Agent is in 3 concise bullet points."
    print(f"\n💬 Sending Prompt to deployment '{deployment_name}':\n   \"{prompt}\"\n")

    try:
        response = client.chat.completions.create(
            model=deployment_name,
            messages=[
                {"role": "system", "content": "You are a helpful Azure AI assistant."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
            max_tokens=300,
        )

        reply = response.choices[0].message.content
        print("🤖 Response from Model:\n")
        print(reply)

    except Exception as e:
        print(f"❌ API Call Error: {e}")


if __name__ == "__main__":
    main()
