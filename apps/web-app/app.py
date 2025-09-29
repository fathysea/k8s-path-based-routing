from flask import Flask, jsonify, render_template_string
import os

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Web Application</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: #f0f8ff; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; }
        .header { color: #2c3e50; text-align: center; }
        .info { background: #ecf0f1; padding: 15px; border-radius: 5px; margin: 20px 0; }
        .links { text-align: center; margin: 30px 0; }
        .links a { display: inline-block; margin: 0 15px; padding: 10px 20px; 
                  background: #3498db; color: white; text-decoration: none; border-radius: 5px; }
        .links a:hover { background: #2980b9; }
    </style>
</head>
<body>
    <div class="container">
        <h1 class="header">🌐 Web Application</h1>
        <div class="info">
            <h3>Welcome to the main web application!</h3>
            <p><strong>Service:</strong> web-service</p>
            <p><strong>Pod:</strong> {{ pod_name }}</p>
            <p><strong>Path:</strong> / (root path)</p>
        </div>
        
        <div class="links">
            <a href="/api">🔗 API Service</a>
            <a href="/admin">⚙️ Admin Panel</a>
            <a href="/health">❤️ Health Check</a>
        </div>
        
        <div class="info">
            <h4>Available Endpoints:</h4>
            <ul>
                <li><strong>/</strong> - This web interface</li>
                <li><strong>/api</strong> - API service endpoints</li>
                <li><strong>/admin</strong> - Admin management panel</li>
            </ul>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE, pod_name=os.environ.get('HOSTNAME', 'unknown'))

@app.route('/json')
def json_response():
    return jsonify({
        "service": "web-service",
        "message": "Welcome to the web application!",
        "pod": os.environ.get('HOSTNAME', 'unknown'),
        "path": "/",
        "endpoints": ["/", "/json", "/health"]
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "service": "web-service",
        "pod": os.environ.get('HOSTNAME', 'unknown')
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80, debug=False)