# Azure Generative AI and Agents

A hands-on Python repository for learning and building with **Azure AI Foundry**, **Azure OpenAI**, and the **Azure AI Agent Service**.

This repository corresponds to the Microsoft Learn module: [Get started with generative AI and agents](https://learn.microsoft.com/en-us/training/modules/get-started-with-generative-ai-and-agents/).

---

## 📌 Features & Overview

- **Azure AI Foundry Model Catalog**: Discover, evaluate, and call deployed models using the OpenAI-compatible Responses API.
- **Azure AI Agent Service**: Build persistent, stateful agents using instructions, code interpreter/custom tools, threads, and runs via Azure AI Project API.
- **Enterprise-Ready Authentication**: Powered by `azure-identity` (`DefaultAzureCredential` or API Key authentication).

---

## 🛠️ Setup Instructions

### 1. Prerequisites
- Python 3.10+
- An active **Azure Subscription** with permissions to deploy models in **Azure AI Foundry** or **Azure OpenAI**.
- Optional: [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/) (`az login`) for credential authentication.

### 2. Environment Setup

```bash
# Clone or open this repository
cd /Users/rahulshirale/AntiGravity/azure-generative-ai-agents

# Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Credentials

Copy `.env.example` to `.env` and fill in your Azure AI deployment endpoints:

```bash
cp .env.example .env
```

Edit `.env`:

```ini
# Azure AI Foundry / OpenAI Endpoint Settings
AZURE_OPENAI_ENDPOINT="https://<your-resource-name>.openai.azure.com/"
AZURE_OPENAI_API_KEY="<your-api-key>"
AZURE_OPENAI_DEPLOYMENT_NAME="gpt-4o"
AZURE_OPENAI_API_VERSION="2024-05-01-preview"

# Azure AI Foundry Project Connection String (For Agents Service)
AZURE_PROJECT_CONNECTION_STRING="<your-foundry-project-connection-string>"
```

---

## 🚀 Running Examples

### Example 1: Model Catalog Chat (Responses API)
Interacts with an Azure OpenAI / Foundry model deployment using the standard OpenAI client SDK:

```bash
python examples/01_model_catalog_chat.py
```

### Example 2: Basic Agent (Azure AI Agent Service)
Creates a persistent agent with custom instructions and executes a query thread:

```bash
python examples/02_basic_agent.py
```

---

## 📂 Project Structure

```
azure-generative-ai-agents/
├── README.md
├── .gitignore
├── .env.example
├── requirements.txt
├── pyproject.toml
├── src/
│   └── azure_ai_agents/
│       ├── __init__.py
│       └── client.py
└── examples/
    ├── 01_model_catalog_chat.py
    └── 02_basic_agent.py
```
