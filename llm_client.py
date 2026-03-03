import os
import json
import requests
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Constants
OLLAMA_BASE_URL = "http://localhost:11434/v1"
DEFAULT_OLLAMA_MODEL = "llama3.1" 
DEFAULT_GROQ_MODEL = "llama3-70b-8192"
DEFAULT_GEMINI_MODEL = "gemini-1.5-pro"
DEFAULT_OPENAI_MODEL = "gpt-4o"

class LLMClient:
    def __init__(self):
        # Determine the provider based on available API keys
        self.api_key = os.getenv("GROQ_API_KEY")
        if self.api_key:
            self.provider = "groq"
            self.base_url = "https://api.groq.com/openai/v1"
            self.model = DEFAULT_GROQ_MODEL
            return

        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key:
            self.provider = "openai"
            self.base_url = "https://api.openai.com/v1"
            self.model = DEFAULT_OPENAI_MODEL
            return

        self.api_key = os.getenv("GEMINI_API_KEY")
        if self.api_key:
            self.provider = "gemini"
            # Gemini offers an OpenAI-compatible endpoint now
            self.base_url = "https://generativelanguage.googleapis.com/v1beta/openai" 
            self.model = DEFAULT_GEMINI_MODEL
            return

        # Default to local Ollama if no keys are found
        self.provider = "ollama"
        self.base_url = OLLAMA_BASE_URL
        self.model = DEFAULT_OLLAMA_MODEL
        self.api_key = None

    def get_provider_info(self) -> str:
        return f"Provider: {self.provider.upper()} | Model: {self.model}"

    def chat_completion(
        self, 
        messages: List[Dict[str, Any]], 
        tools: Optional[List[Dict[str, Any]]] = None
    ) -> Dict[str, Any]:
        """
        Sends a chat completion request to the LLM.
        """
        url = f"{self.base_url}/chat/completions"
        payload = {
            "model": self.model,
            "messages": messages,
        }
        
        headers = {
            "Content-Type": "application/json"
        }
        
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        if tools:
            # Format the tools for the OpenAI schema
            payload["tools"] = tools

        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"\n[red]Error communicating with LLM ({self.provider}):[/red] {e}")
            if hasattr(e, 'response') and e.response is not None:
                print(f"Response body: {e.response.text}")
                
            if self.provider == "ollama" and "not found" in str(e).lower():
                print(f"\n[yellow]Hint: It looks like you haven't pulled the '{self.model}' model yet.")
                print(f"Run this command in your terminal first: ollama run {self.model}[/yellow]")
            elif self.provider != "ollama" and response.status_code == 401:
                print(f"\n[yellow]Hint: Your {self.provider.upper()} API Key seems invalid or expired.[/yellow]")
                
            raise e
