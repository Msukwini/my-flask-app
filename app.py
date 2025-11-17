from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

# Basic HTML template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>My Flask App on Vercel</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        .container {
            background: rgba(255, 255, 255, 0.1);
            padding: 30px;
            border-radius: 10px;
            backdrop-filter: blur(10px);
        }
        h1 {
            text-align: center;
        }
        .links {
            display: flex;
            gap: 10px;
            justify-content: center;
            margin-top: 20px;
        }
        a {
            color: white;
            text-decoration: none;
            padding: 10px 20px;
            border: 1px solid white;
            border-radius: 5px;
            transition: all 0.3s ease;
        }
        a:hover {
            background: white;
            color: #667eea;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 Welcome to My Flask App!</h1>
        <p>This Flask application is successfully deployed on Vercel!</p>
        <p>Try these endpoints:</p>
        <div class="links">
            <a href="/api/hello">/api/hello</a>
            <a href="/api/data">/api/data</a>
            <a href="/api/time">/api/time</a>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/hello')
def hello():
    return jsonify({"message": "Hello from Flask on Vercel!"})

@app.route('/api/data')
def get_data():
    return jsonify({
        "name": "Flask API",
        "version": "1.0",
        "status": "running",
        "deployed_on": "Vercel"
    })

@app.route('/api/time')
def get_time():
    from datetime import datetime
    return jsonify({
        "current_time": datetime.utcnow().isoformat(),
        "timezone": "UTC"
    })

# Health check endpoint
@app.route('/api/health')
def health_check():
    return jsonify({"status": "healthy", "timestamp": datetime.utcnow().isoformat()})

if __name__ == '__main__':
    app.run(debug=True)