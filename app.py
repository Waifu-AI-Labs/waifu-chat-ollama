from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os
from dotenv import load_dotenv
from ollama_client import OllamaClient
from waifu_character import WaifuCharacter

load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize components
ollama_client = OllamaClient()
waifu = WaifuCharacter()

@app.route('/')
def index():
    """
    Serve the main chat interface
    """
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Handle chat messages from the user
    """
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        # Build prompt with character context
        prompt = waifu.build_prompt(user_message)
        
        # Generate response using Ollama
        response = ollama_client.generate_response(prompt)
        
        # Add to conversation history
        waifu.add_to_history(user_message, response)
        
        # Save conversation periodically
        waifu.save_conversation()
        
        return jsonify({
            'response': response,
            'character': waifu.name,
            'status': 'success'
        })
        
    except Exception as e:
        return jsonify({
            'error': f'An error occurred: {str(e)}',
            'status': 'error'
        }), 500

@app.route('/api/greeting', methods=['GET'])
def get_greeting():
    """
    Get the initial greeting from the waifu
    """
    return jsonify({
        'greeting': waifu.get_greeting(),
        'character': waifu.name,
        'status': 'success'
    })

@app.route('/api/status', methods=['GET'])
def check_status():
    """
    Check if Ollama is running and the system is ready
    """
    ollama_status = ollama_client.check_connection()
    available_models = ollama_client.list_models()
    
    return jsonify({
        'ollama_connected': ollama_status,
        'current_model': ollama_client.model,
        'available_models': available_models,
        'character': waifu.name,
        'status': 'success' if ollama_status else 'warning'
    })

@app.route('/api/clear', methods=['POST'])
def clear_conversation():
    """
    Clear conversation history
    """
    waifu.conversation_history = []
    waifu.save_conversation()
    
    return jsonify({
        'message': 'Conversation cleared',
        'status': 'success'
    })

if __name__ == '__main__':
    # Load conversation history
    waifu.load_conversation()
    
    # Check Ollama connection on startup
    if not ollama_client.check_connection():
        print("⚠️  Warning: Cannot connect to Ollama. Make sure Ollama is running!")
        print("   Run: ollama serve")
    
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    print(f"🌸 Starting {waifu.name}'s chat server...")
    print(f"🔗 Access at: http://localhost:{port}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)
