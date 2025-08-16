#!/usr/bin/env python3
"""
Command-line interface for the Waifu Chat Ollama Pipeline
"""

import asyncio
import os
import sys
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt
from colorama import Fore, Back, Style, init
from dotenv import load_dotenv

# Import our custom modules
from ollama_client import OllamaClient
from waifu_character import WaifuCharacter

# Initialize colorama for Windows
init(autoreset=True)

class WaifuChatCLI:
    def __init__(self):
        load_dotenv()
        self.console = Console()
        self.ollama_client = OllamaClient()
        self.waifu = WaifuCharacter()
        self.running = False
    
    def display_banner(self):
        """Display the welcome banner"""
        banner = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                          🌸 WAIFU CHAT - OLLAMA PIPELINE 🌸                  ║
║                                                                              ║
║  Character: {self.waifu.name:<20}                                                   ║
║  Model: {self.ollama_client.model:<24}                                              ║
║                                                                              ║
║  Commands: /help, /status, /clear, /quit                                    ║
╚══════════════════════════════════════════════════════════════════════════════╝
        """
        print(Fore.MAGENTA + banner)
    
    def check_system_status(self):
        """Check and display system status"""
        self.console.print("\n[bold yellow]🔍 Checking System Status...[/bold yellow]")
        
        # Check Ollama connection
        ollama_status = self.ollama_client.check_connection()
        if ollama_status:
            self.console.print("✅ Ollama server: [bold green]Connected[/bold green]")
            
            # List available models
            models = self.ollama_client.list_models()
            if models:
                self.console.print(f"📚 Available models: [cyan]{', '.join(models)}[/cyan]")
            else:
                self.console.print("⚠️  No models found. Please install a model with: [yellow]ollama pull llama2[/yellow]")
        else:
            self.console.print("❌ Ollama server: [bold red]Not connected[/bold red]")
            self.console.print("💡 Please start Ollama with: [yellow]ollama serve[/yellow]")
            return False
        
        return True
    
    def display_help(self):
        """Display help information"""
        help_panel = Panel.fit(
            "[bold cyan]Available Commands:[/bold cyan]\n\n"
            "[yellow]/help[/yellow] - Show this help message\n"
            "[yellow]/status[/yellow] - Check system status\n"
            "[yellow]/clear[/yellow] - Clear conversation history\n"
            "[yellow]/models[/yellow] - List available models\n"
            "[yellow]/switch <model>[/yellow] - Switch to a different model\n"
            "[yellow]/save[/yellow] - Save conversation to file\n"
            "[yellow]/quit[/yellow] - Exit the chat\n\n"
            "[bold green]Just type your message to chat with your waifu![/bold green]",
            title="📚 Help",
            border_style="cyan"
        )
        self.console.print(help_panel)
    
    def process_command(self, user_input: str) -> bool:
        """Process user commands. Returns True if should continue, False if should quit"""
        command = user_input.lower().strip()
        
        if command == '/quit' or command == '/exit':
            self.console.print(f"\n[bold magenta]{self.waifu.name}:[/bold magenta] [italic]Sayonara! Thank you for chatting with me! (´｡• ᵕ •｡`)[/italic]")
            return False
        
        elif command == '/help':
            self.display_help()
        
        elif command == '/status':
            self.check_system_status()
        
        elif command == '/clear':
            self.waifu.conversation_history = []
            self.waifu.save_conversation()
            self.console.print("[bold green]✅ Conversation history cleared![/bold green]")
        
        elif command == '/models':
            models = self.ollama_client.list_models()
            if models:
                self.console.print(f"[cyan]Available models: {', '.join(models)}[/cyan]")
                self.console.print(f"[yellow]Current model: {self.ollama_client.model}[/yellow]")
            else:
                self.console.print("[red]No models found![/red]")
        
        elif command.startswith('/switch '):
            model_name = command.split(' ', 1)[1]
            self.ollama_client.model = model_name
            self.console.print(f"[green]Switched to model: {model_name}[/green]")
        
        elif command == '/save':
            self.waifu.save_conversation()
            self.console.print("[bold green]✅ Conversation saved![/bold green]")
        
        else:
            self.console.print("[red]Unknown command. Type /help for available commands.[/red]")
        
        return True
    
    async def chat_loop(self):
        """Main chat loop"""
        self.running = True
        
        # Display greeting
        greeting = self.waifu.get_greeting()
        self.console.print(f"\n[bold magenta]{self.waifu.name}:[/bold magenta] [italic]{greeting}[/italic]\n")
        
        while self.running:
            try:
                # Get user input
                user_input = Prompt.ask(f"[bold cyan]You[/bold cyan]", default="").strip()
                
                if not user_input:
                    continue
                
                # Check if it's a command
                if user_input.startswith('/'):
                    if not self.process_command(user_input):
                        break
                    continue
                
                # Show typing indicator
                with self.console.status(f"[bold magenta]{self.waifu.name} is thinking...[/bold magenta]", spinner="dots"):
                    # Build prompt and get response
                    prompt = self.waifu.build_prompt(user_input)
                    response = self.ollama_client.generate_response(prompt)
                
                # Display response
                self.console.print(f"\n[bold magenta]{self.waifu.name}:[/bold magenta] [italic]{response}[/italic]\n")
                
                # Add to conversation history
                self.waifu.add_to_history(user_input, response)
                
            except KeyboardInterrupt:
                self.console.print(f"\n\n[bold magenta]{self.waifu.name}:[/bold magenta] [italic]Ah! Don't leave so suddenly! (´･ω･`) Bye bye![/italic]")
                break
            except EOFError:
                break
            except Exception as e:
                self.console.print(f"[red]Error: {e}[/red]")
        
        # Save conversation before exiting
        self.waifu.save_conversation()

def main():
    """Main entry point"""
    cli = WaifuChatCLI()
    
    # Display banner
    cli.display_banner()
    
    # Check system status
    if not cli.check_system_status():
        cli.console.print("\n[bold red]❌ Cannot start chat - Ollama is not running![/bold red]")
        cli.console.print("[yellow]Please run 'ollama serve' in another terminal first.[/yellow]")
        return
    
    # Load previous conversation
    cli.waifu.load_conversation()
    
    # Start chat loop
    try:
        asyncio.run(cli.chat_loop())
    except KeyboardInterrupt:
        cli.console.print("\n[bold yellow]Chat interrupted.[/bold yellow]")

if __name__ == "__main__":
    main()
