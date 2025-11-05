
# Create API integration module for ChatGPT and Claude
api_integration = '''"""
API Integration Module for ChatGPT and Claude
Provides unified interface for both models
"""

import os
import time
from typing import Optional
from dataclasses import dataclass


@dataclass
class APIConfig:
    """Configuration for API clients"""
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    openai_model: str = "gpt-4"
    claude_model: str = "claude-3-opus-20240229"
    timeout: int = 30
    max_retries: int = 3


class ChatGPTClient:
    """
    ChatGPT API Client
    Requires: pip install openai
    """
    
    def __init__(self, api_key: str, model: str = "gpt-4"):
        self.api_key = api_key
        self.model = model
        self.client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize OpenAI client"""
        try:
            import openai
            openai.api_key = self.api_key
            self.client = openai
            print(f"✓ ChatGPT client initialized ({self.model})")
        except ImportError:
            print("✗ OpenAI package not installed. Run: pip install openai")
            raise
    
    def generate_response(self, prompt: str, context: str = "", temperature: float = 0.7) -> dict:
        """
        Generate response from ChatGPT
        
        Returns:
            dict with keys: response, latency_ms, tokens_used
        """
        start_time = time.time()
        
        messages = []
        if context:
            messages.append({"role": "system", "content": context})
        messages.append({"role": "user", "content": prompt})
        
        try:
            response = self.client.ChatCompletion.create(
                model=self.model,
                messages=messages,
                temperature=temperature
            )
            
            latency_ms = (time.time() - start_time) * 1000
            
            return {
                "response": response.choices[0].message.content,
                "latency_ms": round(latency_ms, 2),
                "tokens_used": response.usage.total_tokens
            }
            
        except Exception as e:
            print(f"✗ ChatGPT API Error: {str(e)}")
            raise


class ClaudeClient:
    """
    Claude API Client
    Requires: pip install anthropic
    """
    
    def __init__(self, api_key: str, model: str = "claude-3-opus-20240229"):
        self.api_key = api_key
        self.model = model
        self.client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize Anthropic client"""
        try:
            import anthropic
            self.client = anthropic.Anthropic(api_key=self.api_key)
            print(f"✓ Claude client initialized ({self.model})")
        except ImportError:
            print("✗ Anthropic package not installed. Run: pip install anthropic")
            raise
    
    def generate_response(self, prompt: str, context: str = "", temperature: float = 0.7) -> dict:
        """
        Generate response from Claude
        
        Returns:
            dict with keys: response, latency_ms, tokens_used
        """
        start_time = time.time()
        
        system_prompt = context if context else None
        
        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                temperature=temperature,
                system=system_prompt,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            latency_ms = (time.time() - start_time) * 1000
            
            return {
                "response": response.content[0].text,
                "latency_ms": round(latency_ms, 2),
                "tokens_used": response.usage.input_tokens + response.usage.output_tokens
            }
            
        except Exception as e:
            print(f"✗ Claude API Error: {str(e)}")
            raise


class UnifiedAPIClient:
    """Unified interface for both ChatGPT and Claude"""
    
    def __init__(self, model_name: str, api_key: str, model_version: str = None):
        self.model_name = model_name
        self.api_key = api_key
        self.client = None
        
        if "gpt" in model_name.lower() or "chatgpt" in model_name.lower():
            model_v = model_version or "gpt-4"
            self.client = ChatGPTClient(api_key, model_v)
        elif "claude" in model_name.lower():
            model_v = model_version or "claude-3-opus-20240229"
            self.client = ClaudeClient(api_key, model_v)
        else:
            raise ValueError(f"Unsupported model: {model_name}")
    
    def generate_response(self, prompt: str, context: str = ""):
        """Generate response (unified interface)"""
        from benchmark_validation import ModelResponse
        
        result = self.client.generate_response(prompt, context)
        
        return ModelResponse(
            model_name=self.model_name,
            response=result["response"],
            latency_ms=result["latency_ms"],
            tokens_used=result["tokens_used"]
        )


def create_api_clients_from_env() -> list:
    """
    Create API clients from environment variables
    
    Required environment variables:
        OPENAI_API_KEY
        ANTHROPIC_API_KEY
    
    Returns:
        List of (model_name, client) tuples
    """
    clients = []
    
    openai_key = os.getenv("OPENAI_API_KEY")
    anthropic_key = os.getenv("ANTHROPIC_API_KEY")
    
    if openai_key:
        try:
            client = UnifiedAPIClient("ChatGPT-4", openai_key, "gpt-4")
            clients.append(("ChatGPT-4", client))
        except Exception as e:
            print(f"✗ Failed to initialize ChatGPT: {e}")
    
    if anthropic_key:
        try:
            client = UnifiedAPIClient("Claude-3-Opus", anthropic_key, "claude-3-opus-20240229")
            clients.append(("Claude-3-Opus", client))
        except Exception as e:
            print(f"✗ Failed to initialize Claude: {e}")
    
    if not clients:
        print("✗ No API keys found in environment variables")
        print("  Set OPENAI_API_KEY and/or ANTHROPIC_API_KEY")
    
    return clients


# Example usage
if __name__ == "__main__":
    import sys
    
    # Check if API keys are available
    clients = create_api_clients_from_env()
    
    if clients:
        print(f"\\n✓ Initialized {len(clients)} API client(s)")
        for model_name, _ in clients:
            print(f"  - {model_name}")
    else:
        print("\\nTo set API keys:")
        print("  export OPENAI_API_KEY='your-key-here'")
        print("  export ANTHROPIC_API_KEY='your-key-here'")
        sys.exit(1)
'''

with open('api_integration.py', 'w', encoding='utf-8') as f:
    f.write(api_integration)

print("✓ Created: api_integration.py")
