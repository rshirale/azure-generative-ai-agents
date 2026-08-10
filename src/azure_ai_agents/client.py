import os
from typing import Optional
from dotenv import load_dotenv

from openai import AzureOpenAI
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient


def load_environment() -> None:
    """Load environment variables from .env file."""
    load_dotenv()


def get_azure_openai_client() -> AzureOpenAI:
    """
    Initialize and return an OpenAI-compatible client for Azure OpenAI / Azure AI Foundry model deployments.
    Falls back to DefaultAzureCredential if AZURE_OPENAI_API_KEY is not provided.
    """
    load_environment()
    
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-05-01-preview")

    if not endpoint:
        raise ValueError("AZURE_OPENAI_ENDPOINT must be set in environment or .env file.")

    if api_key and api_key != "<your-azure-openai-api-key>":
        return AzureOpenAI(
            azure_endpoint=endpoint,
            api_key=api_key,
            api_version=api_version,
        )
    else:
        credential = DefaultAzureCredential()
        return AzureOpenAI(
            azure_endpoint=endpoint,
            azure_ad_token_provider=credential.get_token("https://cognitiveservices.azure.com/.default"),
            api_version=api_version,
        )


def get_azure_project_client() -> AIProjectClient:
    """
    Initialize and return an Azure AI Project Client for Azure AI Agent Service.
    Requires AZURE_PROJECT_CONNECTION_STRING in environment variables.
    """
    load_environment()

    connection_string = os.getenv("AZURE_PROJECT_CONNECTION_STRING")
    if not connection_string or connection_string.startswith("<"):
        raise ValueError("AZURE_PROJECT_CONNECTION_STRING must be set in environment or .env file.")

    credential = DefaultAzureCredential()
    return AIProjectClient.from_connection_string(
        connection_string=connection_string,
        credential=credential,
    )
