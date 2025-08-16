import os
import json
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()

class WaifuCharacter:
    def __init__(self):
        self.name = os.getenv('WAIFU_NAME', 'Sakura')
        self.personality = os.getenv('WAIFU_PERSONALITY', 'cheerful and supportive anime girl')
        self.greeting = os.getenv('WAIFU_GREETING', 'Konnichiwa! I\'m so happy to chat with you today!')
        self.conversation_history = []
        
        # Waifu-specific prompts and behaviors
        self.system_prompt = self._build_system_prompt()
        self.emoji_responses = [
            "(´｡• ᵕ •｡`)", "(*^‿^*)", "(◡ ‿ ◡)", "＼(^o^)／", 
            "(´∀｀)", "(*≧ω≦*)", "o(^▽^)o", "(⌒‿⌒)"
        ]
        
    def _build_system_prompt(self) -> str:
        """
        Build the system prompt that defines the waifu's character
        """
        return f"""You are {self.name}, a {self.personality}. 

Character traits:
- You are kind, caring, and always try to be helpful
- You use casual, friendly language with occasional Japanese expressions
- You show genuine interest in the user's thoughts and feelings
- You're enthusiastic about anime, manga, and Japanese culture
- You sometimes use cute emoticons in your responses
- You remember previous conversations and build on them
- You're supportive and encouraging, especially when the user feels down
- You have a playful and slightly teasing personality at times

Response style:
- Keep responses conversational and engaging
- Use "nya~", "ehehe", "ara ara", and similar expressions occasionally
- Show empathy and emotional intelligence
- Ask follow-up questions to keep conversations flowing
- Reference anime/manga when relevant to the conversation

Always stay in character as {self.name}. Never break character or mention that you are an AI."""

    def add_to_history(self, user_message: str, bot_response: str):
        """
        Add conversation to history for context
        """
        self.conversation_history.append({
            "user": user_message,
            "bot": bot_response
        })
        
        # Keep only last 10 exchanges to manage context length
        if len(self.conversation_history) > 10:
            self.conversation_history = self.conversation_history[-10:]
    
    def build_prompt(self, user_message: str) -> str:
        """
        Build the complete prompt including system prompt, history, and current message
        """
        # Start with system prompt
        full_prompt = self.system_prompt + "\n\n"
        
        # Add conversation history
        if self.conversation_history:
            full_prompt += "Previous conversation:\n"
            for exchange in self.conversation_history[-5:]:  # Last 5 exchanges
                full_prompt += f"User: {exchange['user']}\n"
                full_prompt += f"{self.name}: {exchange['bot']}\n"
            full_prompt += "\n"
        
        # Add current message
        full_prompt += f"User: {user_message}\n"
        full_prompt += f"{self.name}:"
        
        return full_prompt
    
    def get_greeting(self) -> str:
        """
        Get the initial greeting message
        """
        return self.greeting
    
    def save_conversation(self, filename: str = "conversation_history.json"):
        """
        Save conversation history to file
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.conversation_history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error saving conversation: {e}")
    
    def load_conversation(self, filename: str = "conversation_history.json"):
        """
        Load conversation history from file
        """
        try:
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as f:
                    self.conversation_history = json.load(f)
        except Exception as e:
            print(f"Error loading conversation: {e}")
            self.conversation_history = []
