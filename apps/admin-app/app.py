from flask import Flask, jsonify, render_template_string
import os
import psutil
from datetime import datetime

app = Flask(__name__)

ADMIN_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Admin Panel</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: #2c3e50; color: white; }
        .container { max-width: 1000px; margin: 0 auto; background: #34495e; padding: 30px; border-radius: 10px; }
        .header { color: #e74c3c; text-align: center; }
        .dashboard { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin: 20px 0; }
        .card { background: #2c3e50; padding: 20px; border-radius: 8px; border-left: 4px solid #e74c3c; }
        .card h4 { margin-top: 0; color: #e74c3c; }
        .stats { background: #16a085; padding: 15px; border-radius: 5px; margin: 10px 0; text-align: center; }
        .actions { text-align: center; margin: 30px 0; }
        .btn { display: inline-block; margin: 0 10px; padding: 10px 20px; 
               background: #e74c3c; color: white; text-decoration: none; border-radius: 5px; }
        .btn:hover { background: #c0392b; }
        .back-btn { background: #3498db; }
        .back-btn:hover { background: #2980b9; }
    </style>
</head>
<body>
    <div class="container">
        <h1 class="header">⚙️ Admin Dashboard</h1>
        
        <div class="dashboard">
            <div class="card">
                <h4>🖥️ System Info</h4>
                <p><strong>Pod:</strong> {{ pod_name }}</p>
                <p><strong>Service:</strong> admin-service</p>
                <p><strong>Uptime:</strong> {{ uptime }}</p>
            </div>
            
            <div class="card">
                <h4>📊 Resource Usage</h4>
                <div class="stats">CPU: {{ cpu_percent }}%</div>
                <div class="stats">Memory: {{ memory_percent }}%</div>
            </div>
        </div>
        
        <div class="actions">
            <a href="/admin/logs" class="btn">📋 View Logs</a>
            <a href="/admin/stats" class="btn">📈 Statistics</a>
            <a href="/admin/config" class="btn">⚙️ Configuration</a>
            <a href="/" class="btn back-btn">🏠 Back to Home</a>
        </div>
        
        <div class="card">
            <h4>🔧 Admin Functions</h4>
            <ul>
                <li><strong>/admin</strong> - This admin dashboard</li>
                <li><strong>/admin/logs</strong> - Application logs</li>
                <li><strong>/admin/stats</strong> - System statistics</li>
                <li><strong>/admin/config</strong> - Configuration management</li>
            </ul>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def admin_dashboard():
    try:
        cpu_percent = psutil.cpu_percent()
        memory_percent = psutil.virtual_memory().percent
        uptime = str(datetime.now() - datetime.fromtimestamp(psutil.boot_time())).split('.')[0]
    except:
        cpu_percent = "N/A"
        memory_percent = "N/A"
        uptime = "N/A"
    
    return render_template_string(
        ADMIN_TEMPLATE, 
        pod_name=os.environ.get('HOSTNAME', 'unknown'),
        cpu_percent=cpu_percent,
        memory_percent=memory_percent,
        uptime=uptime
    )

@app.route('/logs')
def admin_logs():
    return jsonify({
        "service": "admin-service",
        "pod": os.environ.get('HOSTNAME', 'unknown'),
        "logs": [
            {"timestamp": "2024-01-01 10:00:00", "level": "INFO", "message": "Admin service started"},
            {"timestamp": "2024-01-01 10:01:00", "level": "INFO", "message": "Health check passed"},
            {"timestamp": "2024-01-01 10:02:00", "level": "DEBUG", "message": "Processing admin request"}
        ]
    })

@app.route('/stats')
def admin_stats():
    return jsonify({
        "service": "admin-service",
        "pod": os.environ.get('HOSTNAME', 'unknown'),
        "statistics": {
            "total_requests": 1250,
            "active_users": 45,
            "error_rate": "0.2%",
            "avg_response_time": "120ms"
        }
    })

@app.route('/config')
def admin_config():
    return jsonify({
        "service": "admin-service",
        "pod": os.environ.get('HOSTNAME', 'unknown'),
        "configuration": {
            "environment": "production",
            "debug_mode": False,
            "max_connections": 1000,
            "cache_enabled": True
        }
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "service": "admin-service",
        "pod": os.environ.get('HOSTNAME', 'unknown')
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=False)