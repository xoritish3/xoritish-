from flask import Flask, render_template_string, request, jsonify
import random
import string
import os

app = Flask(__name__)

# Cool Dark Theme HTML Template with Your Branding
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🔑 Key Generator Pro - Ritish</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Orbitron', monospace;
            background: linear-gradient(135deg, #0c0c0c 0%, #1a1a2e 50%, #16213e 100%);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            color: #00ff88;
            overflow-x: hidden;
        }
        
        .container {
            background: rgba(0, 20, 40, 0.95);
            backdrop-filter: blur(20px);
            border: 2px solid #00ff88;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 0 50px rgba(0, 255, 136, 0.3);
            text-align: center;
            max-width: 500px;
            width: 90%;
            animation: glow 2s ease-in-out infinite alternate;
        }
        
        @keyframes glow {
            from { box-shadow: 0 0 50px rgba(0, 255, 136, 0.3); }
            to { box-shadow: 0 0 80px rgba(0, 255, 136, 0.6); }
        }
        
        .name-header {
            font-size: 2.5em;
            font-weight: 900;
            background: linear-gradient(45deg, #00ff88, #00d4ff, #ff00ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 10px;
            text-shadow: 0 0 30px rgba(0, 255, 136, 0.5);
        }
        
        .tagline {
            color: #ff00ff;
            font-size: 1.1em;
            margin-bottom: 30px;
            font-weight: 700;
        }
        
        .key-input {
            width: 100%;
            padding: 15px;
            font-size: 1.2em;
            border: 2px solid #00ff88;
            border-radius: 10px;
            background: rgba(0, 0, 0, 0.8);
            color: #00ff88;
            font-family: 'Orbitron', monospace;
            text-align: center;
            margin: 20px 0;
            transition: all 0.3s ease;
        }
        
        .key-input:focus {
            outline: none;
            border-color: #00d4ff;
            box-shadow: 0 0 20px rgba(0, 212, 255, 0.5);
        }
        
        .btn {
            background: linear-gradient(45deg, #00ff88, #00d4ff);
            border: none;
            padding: 15px 40px;
            font-size: 1.1em;
            font-weight: 700;
            border-radius: 50px;
            color: #000;
            cursor: pointer;
            font-family: 'Orbitron', monospace;
            transition: all 0.3s ease;
            margin: 10px;
            text-transform: uppercase;
            letter-spacing: 2px;
        }
        
        .btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 30px rgba(0, 255, 136, 0.4);
        }
        
        .key-display {
            background: rgba(0, 0, 0, 0.9);
            border: 2px solid #ff00ff;
            border-radius: 10px;
            padding: 20px;
            font-size: 1.5em;
            font-family: monospace;
            word-break: break-all;
            margin: 20px 0;
            color: #ff00ff;
            text-shadow: 0 0 10px rgba(255, 0, 255, 0.5);
            min-height: 60px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .footer {
            margin-top: 30px;
            padding: 20px;
            border-top: 1px solid #00ff88;
            opacity: 0.8;
        }
        
        .contact-item {
            display: block;
            margin: 10px 0;
            color: #00d4ff;
            text-decoration: none;
            font-family: monospace;
            font-size: 0.95em;
        }
        
        .contact-item:hover {
            color: #ff00ff;
            text-shadow: 0 0 10px rgba(255, 0, 255, 0.5);
        }
        
        .copy-btn {
            background: linear-gradient(45deg, #ff00ff, #ff8800);
            font-size: 0.9em;
            padding: 10px 20px;
        }
        
        .particles {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: -1;
        }
        
        @media (max-width: 600px) {
            .container { padding: 30px 20px; }
            .name-header { font-size: 2em; }
        }
    </style>
</head>
<body>
    <div class="particles"></div>
    <div class="container">
        <h1 class="name-header">🔑 Ritish Key Generator</h1>
        <div class="tagline">Pro Edition - Secure & Fast</div>
        
        <input type="number" id="keyLength" class="key-input" value="20" min="8" max="100" placeholder="Key Length">
        <br>
        <button class="btn" onclick="generateKey()">⚡ Generate Key</button>
        <button class="btn copy-btn" onclick="copyKey()" id="copyBtn" style="display:none;">📋 Copy Key</button>
        <div class="key-display" id="keyDisplay">Click Generate to create your key!</div>
        
        <div class="footer">
            <div>Made by: <strong>Ritish</strong></div>
            <a href="https://t.me/xoritish" class="contact-item" target="_blank">📱 Telegram: @xoritish</a>
            <a href="mailto:xoritish@gmail.com" class="contact-item">✉️ Email: xoritish@gmail.com</a>
        </div>
    </div>

    <script>
        function generateKey() {
            const length = document.getElementById('keyLength').value;
            fetch(`/generate-key/${length}`)
                .then(response => response.json())
                .then(data => {
                    document.getElementById('keyDisplay').textContent = data.api_key;
                    document.getElementById('copyBtn').style.display = 'inline-block';
                });
        }
        
        function copyKey() {
            navigator.clipboard.writeText(document.getElementById('keyDisplay').textContent);
            const btn = document.getElementById('copyBtn');
            const original = btn.textContent;
            btn.textContent = '✅ Copied!';
            setTimeout(() => btn.textContent = original, 2000);
        }
        
        // Particle effect
        function createParticle() {
            const particle = document.createElement('div');
            particle.style.cssText = `
                position: fixed;
                width: 4px;
                height: 4px;
                background: #00ff88;
                border-radius: 50%;
                pointer-events: none;
                z-index: 10;
                left: ${Math.random() * 100}vw;
                animation: float 6s linear infinite;
            `;
            document.querySelector('.particles').appendChild(particle);
            setTimeout(() => particle.remove(), 6000);
        }
        
        const style = document.createElement('style');
        style.textContent = `
            @keyframes float {
                0% { transform: translateY(100vh) rotate(0deg); opacity: 1; }
                100% { transform: translateY(-100px) rotate(360deg); opacity: 0; }
            }
        `;
        document.head.appendChild(style);
        
        setInterval(createParticle, 300);
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/generate-key/<int:length>')
def generate_key(length):
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    key = ''.join(random.choice(characters) for _ in range(length))
    return jsonify({'api_key': key})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)