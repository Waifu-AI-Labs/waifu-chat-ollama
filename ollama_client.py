import requests
import json
import os
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

class OllamaClient:
    def __init__(self):
        self.api_url = os.getenv('OLLAMA_API_URL', 'http://localhost:11434/api/generate')
        self.model = os.getenv('OLLAMA_MODEL', 'llama2')
    
    def generate_response(self, prompt: str, context: str = "") -> str:
        """
        Generate a response from Ollama using the specified model
        """
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.8,
                "top_p": 0.9,
                "max_tokens": 512
            }
        }
        
        try:
            response = requests.post(self.api_url, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            return result.get('response', 'Sorry, I couldn\'t generate a response.')
            
        except requests.exceptions.RequestException as e:
            print(f"Error communicating with Ollama: {e}")
            return "Sorry, I'm having trouble connecting to my brain right now! (´･ω･`)"
        except json.JSONDecodeError as e:
            print(f"Error parsing Ollama response: {e}")
            return "I received a confusing response from my brain... (・_・;)"
    
    def check_connection(self) -> bool:
        """
        Check if Ollama server is running and accessible
        """
        try:
            # Test endpoint to check if Ollama is running
            test_url = self.api_url.replace('/api/generate', '/api/version')
            response = requests.get(test_url, timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def list_models(self) -> list:
        """
        List available models in Ollama
        """
        try:
            models_url = self.api_url.replace('/api/generate', '/api/tags')
            response = requests.get(models_url, timeout=10)
            response.raise_for_status()
            
            result = response.json()
            return [model['name'] for model in result.get('models', [])]
        except:
            return []
