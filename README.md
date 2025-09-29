# Kubernetes Path-Based Routing Project - Complete Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [Architecture Explanation](#architecture-explanation)
3. [Project Structure](#project-structure)
4. [Applications Deep Dive](#applications-deep-dive)
5. [Kubernetes Configuration](#kubernetes-configuration)
6. [Deployment Scripts](#deployment-scripts)
7. [Step-by-Step Setup Guide](#step-by-step-setup-guide)
8. [How It All Works Together](#how-it-all-works-together)
9. [Testing and Verification](#testing-and-verification)
10. [Troubleshooting](#troubleshooting)

---

## Project Overview

This project demonstrates **path-based routing** in Kubernetes, where a single domain (`www.example.com`) serves three different applications based on the URL path:

- **`/`** → Web Application (Landing Page)
- **`/api`** → API Service (RESTful endpoints)
- **`/admin`** → Admin Dashboard (Management interface)

### What This Project Teaches You
- How to set up multiple microservices in Kubernetes
- Path-based routing using NGINX Ingress Controller
- Docker containerization of Python Flask applications
- Service discovery and load balancing in Kubernetes
- Health checks and monitoring setup

---

## Architecture Explanation

```
Internet Request → NGINX Ingress → Kubernetes Services → Pods
```

### Flow Breakdown:
1. **User Request**: `http://www.example.com:31705/api/users`
2. **DNS Resolution**: Domain resolves to Kubernetes cluster IP
3. **Ingress Controller**: Routes based on path (`/api`) to `api-service`
4. **Service**: Load balances between available `api-app` pods
5. **Pod**: Processes the request and returns response

### Routing Logic:
```
www.example.com/        → web-service   (port 80)
www.example.com/api/*   → api-service   (port 8080)  
www.example.com/admin/* → admin-service (port 3000)
```

---

## Project Structure

```
k8s-path-based-routing/
├── build-images.sh      # Builds and pushes Docker images
├── deploy-k8s.sh        # Deploys everything to Kubernetes
├── README.md            # Basic project documentation
├── test-apps.sh         # Tests all applications
├── update-hosts.sh      # Updates /etc/hosts for local testing
│
├── apps/                # Application source code
│   ├── web-app/         # Main web application
│   │   ├── app.py           # Flask web server
│   │   ├── Dockerfile       # Container definition
│   │   └── requirements.txt # Python dependencies
│   │
│   ├── api-app/         # RESTful API service
│   │   ├── app.py           # Flask API server
│   │   ├── Dockerfile       # Container definition
│   │   └── requirements.txt # Python dependencies
│   │
│   └── admin-app/       # Admin dashboard
│       ├── app.py           # Flask admin interface
│       ├── Dockerfile       # Container definition
│       └── requirements.txt # Python dependencies
│
└── k8s-manifests/       # Kubernetes configuration files
    ├── admin-app.yaml       # Admin app deployment & service
    ├── api-app.yaml         # API app deployment & service
    ├── ingress.yaml         # Ingress routing configuration
    └── web-app.yaml         # Web app deployment & service
```

---

## Applications Deep Dive

### Web Application (`/`)
**File: `apps/web-app/app.py`**

This is the main landing page that users see when they visit the root path.

#### Key Components Explained:

```python
from flask import Flask, jsonify, render_template_string
import os

app = Flask(__name__)
```
- **Line 1-2**: Import Flask web framework and required modules
- **Line 4**: Create a Flask application instance

```python
HTML_TEMPLATE = """..."""
```
- **Purpose**: Contains the complete HTML template for the web interface
- **Features**: Responsive design, navigation links, system information display
- **Styling**: Inline CSS for a professional blue-themed interface

```python
@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE, pod_name=os.environ.get('HOSTNAME', 'unknown'))
```
- **`@app.route('/')`**: Decorator that handles requests to the root path
- **`pod_name=os.environ.get('HOSTNAME')`**: Gets the Kubernetes pod name for debugging
- **Return**: Renders HTML template with dynamic pod information

```python
@app.route('/json')
def json_response():
    return jsonify({...})
```
- **Purpose**: Provides a JSON API endpoint for programmatic access
- **Returns**: Service information, endpoints, and pod details in JSON format

```python
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80, debug=False)
```
- **`host='0.0.0.0'`**: Allows connections from any IP (required for containers)
- **`port=80`**: Web standard port for HTTP
- **`debug=False`**: Production mode for better performance

---

### API Application (`/api`)
**File: `apps/api-app/app.py`**

A RESTful API service providing user and product data endpoints.

#### Key Components Explained:

```python
# Sample data
users = [
    {"id": 1, "name": "John Doe", "email": "john@example.com"},
    # ... more users
]
products = [
    {"id": 1, "name": "Laptop", "price": 999.99, "category": "Electronics"},
    # ... more products
]
```
- **Purpose**: In-memory data storage (in production, this would be a database)
- **Structure**: Simple dictionaries with realistic sample data

```python
@app.route('/users', methods=['GET', 'POST'])
def handle_users():
    if request.method == 'GET':
        return jsonify({...})
    elif request.method == 'POST':
        # Handle user creation
```
- **Multiple HTTP Methods**: Same endpoint handles both reading and creating users
- **GET**: Returns all users with metadata
- **POST**: Accepts JSON data to create new users

```python
@app.route('/users/<int:user_id>')
def get_user(user_id):
    user = next((u for u in users if u['id'] == user_id), None)
```
- **`<int:user_id>`**: URL parameter that must be an integer
- **`next()` function**: Finds first matching user or returns None
- **Error Handling**: Returns 404 if user doesn't exist

```python
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)
```
- **Port 8080**: Standard port for API services
- **Production Ready**: Debug disabled for performance

---

### Admin Application (`/admin`)
**File: `apps/admin-app/app.py`**

Administrative interface with system monitoring and management features.

#### Key Components Explained:

```python
import psutil
from datetime import datetime
```
- **`psutil`**: Python library for system and process monitoring
- **`datetime`**: For timestamp handling and uptime calculations

```python
ADMIN_TEMPLATE = """..."""
```
- **Dark Theme**: Professional admin interface with dark colors
- **Grid Layout**: Responsive dashboard layout using CSS Grid
- **Real-time Data**: Displays live system metrics

```python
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
```
- **System Monitoring**: Gets real-time CPU and memory usage
- **Error Handling**: Gracefully handles systems where psutil doesn't work
- **Uptime Calculation**: Shows how long the system has been running

```python
@app.route('/logs')
def admin_logs():
    return jsonify({
        "logs": [
            {"timestamp": "2024-01-01 10:00:00", "level": "INFO", "message": "..."},
        ]
    })
```
- **Mock Logs**: Sample log entries (in production, would read from actual logs)
- **Structured Data**: Timestamp, log level, and message format

---

## Kubernetes Configuration

### Ingress Configuration (`k8s-manifests/ingress.yaml`)

The heart of path-based routing - this file tells Kubernetes how to route traffic.

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: web-ingress
  annotations:
    kubernetes.io/ingress.class: nginx
    nginx.ingress.kubernetes.io/rewrite-target: /$2
```

**Line-by-Line Explanation:**
- **`apiVersion`**: Which Kubernetes API version to use
- **`kind: Ingress`**: This is an Ingress resource (routing rules)
- **`name: web-ingress`**: Unique name for this ingress
- **`kubernetes.io/ingress.class: nginx`**: Use NGINX as the ingress controller
- **`nginx.ingress.kubernetes.io/rewrite-target: /$2`**: URL rewriting rule

#### Path Routing Rules Explained:

```yaml
- path: /()(.*)
  pathType: ImplementationSpecific
  backend:
    service:
      name: web-service
      port:
        number: 80
```
- **`/()(.*)` Pattern**: Matches root path `/` and captures everything after
- **Group 1 `()`**: Empty capture group
- **Group 2 `(.*)`**: Captures the rest of the path
- **Rewrite**: `/$2` means pass captured group 2 to the backend service

```yaml
- path: /api(/|$)(.*)
```
- **`/api(/|$)(.*)`**: Matches `/api`, `/api/`, or `/api/anything`
- **`(/|$)`**: Either `/` or end of string
- **Result**: `/api/users` becomes `/users` when sent to api-service

```yaml
- path: /admin(/|$)(.*)
```
- **Similar Logic**: Routes `/admin/*` to admin-service
- **URL Rewriting**: Removes `/admin` prefix when forwarding

### Deployment Configuration (`web-app.yaml` example)

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-app-deployment
  labels:
    app: web-app
```
- **Deployment**: Manages multiple pod instances
- **Labels**: Used for selecting and organizing resources

```yaml
spec:
  replicas: 2
  selector:
    matchLabels:
      app: web-app
```
- **`replicas: 2`**: Always keep 2 pod instances running
- **`selector`**: Identifies which pods this deployment manages

```yaml
template:
  metadata:
    labels:
      app: web-app
  spec:
    containers:
    - name: web-app
      image: khaledhawil/web-app:latest
      ports:
      - containerPort: 80
```
- **Template**: Defines how each pod should look
- **Container Image**: Docker image from Docker Hub
- **Port**: Container exposes port 80

```yaml
livenessProbe:
  httpGet:
    path: /health
    port: 80
  initialDelaySeconds: 30
  periodSeconds: 10
```
- **Liveness Probe**: Checks if the app is still running
- **Health Check**: Calls `/health` endpoint every 10 seconds
- **Initial Delay**: Wait 30 seconds before first check

```yaml
readinessProbe:
  httpGet:
    path: /health
    port: 80
  initialDelaySeconds: 5
  periodSeconds: 5
```
- **Readiness Probe**: Checks if app is ready to receive traffic
- **Faster Checks**: Every 5 seconds with 5-second initial delay

```yaml
---
apiVersion: v1
kind: Service
metadata:
  name: web-service
spec:
  selector:
    app: web-app
  ports:
  - protocol: TCP
    port: 80
    targetPort: 80
  type: ClusterIP
```
- **Service**: Provides stable network endpoint for pods
- **Selector**: Routes traffic to pods with `app: web-app` label
- **Port Mapping**: External port 80 → Container port 80
- **ClusterIP**: Only accessible within Kubernetes cluster

---

## Deployment Scripts

### Build Script (`build-images.sh`)

This script builds Docker images and pushes them to Docker Hub.

```bash
#!/bin/bash
DOCKERHUB_USERNAME="khaledhawil"
```
- **Shebang**: Tells system to use bash interpreter
- **Username**: Docker Hub account name (change this for your account)

```bash
echo "Building web-app..."
cd apps/web-app
docker build -t ${DOCKERHUB_USERNAME}/web-app:latest .
docker push ${DOCKERHUB_USERNAME}/web-app:latest
cd ../..
```
- **`cd apps/web-app`**: Navigate to web app directory
- **`docker build -t ...`**: Build image with specific tag name
- **`docker push ...`**: Upload image to Docker Hub
- **`cd ../..`**: Return to project root

**Why This Is Important:**
- Kubernetes pulls images from Docker Hub (or other registries)
- Each app needs its own image with its code and dependencies
- Images are versioned (`:latest` tag) for updates

### Deploy Script (`deploy-k8s.sh`)

Deploys all applications to Kubernetes cluster.

```bash
kubectl apply -f k8s-manifests/web-app.yaml
kubectl apply -f k8s-manifests/api-app.yaml
kubectl apply -f k8s-manifests/admin-app.yaml
kubectl apply -f k8s-manifests/ingress.yaml
```
- **`kubectl apply`**: Creates or updates Kubernetes resources
- **Order Matters**: Deploy services before ingress

```bash
kubectl wait --for=condition=available --timeout=300s deployment/web-app-deployment
kubectl wait --for=condition=available --timeout=300s deployment/api-app-deployment
kubectl wait --for=condition=available --timeout=300s deployment/admin-app-deployment
```
- **`kubectl wait`**: Pauses script until deployments are ready
- **`--timeout=300s`**: Wait maximum 5 minutes
- **`condition=available`**: All pods are running and ready

```bash
kubectl get pods -l "app in (web-app,api-app,admin-app)"
kubectl get svc
kubectl get ingress web-ingress
```
- **Status Checks**: Display current state of resources
- **Label Selector**: Show only pods for our applications
- **Verification**: Confirm everything deployed correctly

### Test Script (`test-apps.sh`)

Automated testing of all applications and endpoints.

```bash
NODE_PORT="31705"
HOST="www.example.com"
```
- **Configuration**: Port number and hostname for testing
- **NodePort**: Kubernetes service type that exposes apps externally

```bash
curl -s -H "Host: ${HOST}" http://192.168.150.141:${NODE_PORT}/json | jq .
```
- **`curl -s`**: Silent mode (no progress bar)
- **`-H "Host: ..."`**: Set Host header (required for ingress routing)
- **`jq .`**: Pretty-print JSON response
- **IP Address**: Kubernetes node IP (yours will be different)

```bash
curl -s -H "Host: ${HOST}" http://192.168.150.141:${NODE_PORT}/api/users | jq .
```
- **API Testing**: Tests the API service through ingress
- **Path Routing**: Verifies `/api` routes to api-service

### Hosts Update Script (`update-hosts.sh`)

Updates system hosts file for local development.

```bash
sudo cp /etc/hosts /etc/hosts.backup.$(date +%Y%m%d_%H%M%S)
```
- **Backup**: Creates timestamped backup of hosts file
- **Safety**: Allows restoration if something goes wrong

```bash
sudo sed -i '/www.example.com/d' /etc/hosts
```
- **Cleanup**: Removes any existing entries for our domain
- **`sed -i`**: Edit file in place

```bash
echo "192.168.150.141 www.example.com" | sudo tee -a /etc/hosts
```
- **Add Entry**: Maps domain to Kubernetes cluster IP
- **`tee -a`**: Append to file (need sudo for /etc/hosts)

---

## Step-by-Step Setup Guide

### Prerequisites
1. **Kubernetes Cluster**: Running cluster with kubectl access
2. **Docker**: For building images
3. **Docker Hub Account**: For storing images (or change to your registry)
4. **NGINX Ingress Controller**: Installed in cluster

### Complete Setup Process

#### Step 1: Prepare Your Environment
```bash
# Clone or download the project
cd /path/to/k8s-path-based-routing

# Make scripts executable
chmod +x *.sh
```

#### Step 2: Update Docker Hub Username
Edit `build-images.sh` and change:
```bash
DOCKERHUB_USERNAME="your-username"  # Change this!
```

Also update the image references in all YAML files:
```yaml
image: your-username/web-app:latest  # Update these!
```

#### Step 3: Build and Push Images
```bash
# Login to Docker Hub first
docker login

# Build and push all images
./build-images.sh
```

**What Happens:**
- Builds 3 Docker images from the Flask applications
- Tags them with your Docker Hub username
- Pushes them to Docker Hub for Kubernetes to download

#### Step 4: Deploy to Kubernetes
```bash
./deploy-k8s.sh
```

**What Happens:**
- Creates deployments (pods) for each application
- Creates services to expose the pods internally
- Creates ingress for external routing
- Waits for everything to be ready
- Shows status of all resources

#### Step 5: Update Hosts File
```bash
# Find your Kubernetes node IP
kubectl get nodes -o wide

# Update the IP in update-hosts.sh if needed
# Then run:
sudo ./update-hosts.sh
```

**What Happens:**
- Backs up your current hosts file
- Adds entry mapping www.example.com to your cluster
- Allows you to use the domain name for testing

#### Step 6: Test Everything
```bash
./test-apps.sh
```

**What Happens:**
- Tests all applications through the ingress
- Verifies path-based routing works correctly
- Shows JSON responses from each service

#### Step 7: Browser Testing
Open your browser and visit:
- **Web App**: http://www.example.com:31705/
- **API Service**: http://www.example.com:31705/api
- **Admin Panel**: http://www.example.com:31705/admin

---

## How It All Works Together

### Request Flow Diagram

```
[User Browser] 
    ↓ (HTTP Request: www.example.com:31705/api/users)
[Local DNS/Hosts File] 
    ↓ (Resolves to: 192.168.150.141:31705)
[Kubernetes NodePort Service] 
    ↓ (Routes to: NGINX Ingress Controller)
[NGINX Ingress Controller] 
    ↓ (Analyzes path: /api/users)
    ↓ (Matches rule: /api(/|$)(.*))
    ↓ (Rewrites to: /users)
[api-service (ClusterIP)] 
    ↓ (Load balances between available pods)
[api-app Pod] 
    ↓ (Flask processes: GET /users)
    ↓ (Returns: JSON user data)
[Response flows back through same path]
[User Browser] 
    ↓ (Receives: User data in JSON format)
```

### Component Interactions

1. **Docker Images**: 
   - Contain application code and dependencies
   - Stored in Docker Hub for Kubernetes to download
   - Each app has its own image with specific port and code

2. **Kubernetes Pods**:
   - Run the Docker containers
   - Managed by Deployments for reliability
   - Have health checks to ensure they're working

3. **Kubernetes Services**:
   - Provide stable network addresses for pods
   - Load balance between multiple pod instances
   - Abstract the individual pod IP addresses

4. **Ingress Controller**:
   - Acts as reverse proxy and load balancer
   - Implements path-based routing rules
   - Handles SSL termination (if configured)

5. **Domain Name Resolution**:
   - /etc/hosts maps www.example.com to cluster IP
   - In production, this would be real DNS

### Load Balancing and High Availability

Each application runs 2 replicas (pods), providing:
- **Redundancy**: If one pod fails, the other continues serving
- **Load Distribution**: Requests are spread across pods
- **Zero-Downtime Updates**: Can update one pod while other serves traffic

### Health Checking

Each pod has two types of health checks:
- **Liveness Probe**: Restarts pod if it becomes unresponsive
- **Readiness Probe**: Stops sending traffic if pod isn't ready

---

## Testing and Verification

### Manual Testing Commands

```bash
# Test web service
curl -H "Host: www.example.com" http://192.168.150.141:31705/
curl -H "Host: www.example.com" http://192.168.150.141:31705/json

# Test API service
curl -H "Host: www.example.com" http://192.168.150.141:31705/api
curl -H "Host: www.example.com" http://192.168.150.141:31705/api/users
curl -H "Host: www.example.com" http://192.168.150.141:31705/api/products

# Test admin service
curl -H "Host: www.example.com" http://192.168.150.141:31705/admin
curl -H "Host: www.example.com" http://192.168.150.141:31705/admin/stats
curl -H "Host: www.example.com" http://192.168.150.141:31705/admin/logs

# Test health endpoints
curl -H "Host: www.example.com" http://192.168.150.141:31705/health
curl -H "Host: www.example.com" http://192.168.150.141:31705/api/health
curl -H "Host: www.example.com" http://192.168.150.141:31705/admin/health
```

### Kubernetes Debugging Commands

```bash
# Check pod status
kubectl get pods -l "app in (web-app,api-app,admin-app)"

# Check pod logs
kubectl logs -l app=web-app
kubectl logs -l app=api-app
kubectl logs -l app=admin-app

# Check services
kubectl get svc
kubectl describe svc web-service
kubectl describe svc api-service
kubectl describe svc admin-service

# Check ingress
kubectl get ingress
kubectl describe ingress web-ingress

# Check ingress controller logs
kubectl logs -n ingress-nginx -l app.kubernetes.io/name=ingress-nginx
```

### Expected Responses

#### Web Service Response (`/json`):
```json
{
  "service": "web-service",
  "message": "Welcome to the web application!",
  "pod": "web-app-deployment-xyz123",
  "path": "/",
  "endpoints": ["/", "/json", "/health"]
}
```

#### API Service Response (`/api`):
```json
{
  "service": "api-service",
  "message": "RESTful API Service",
  "pod": "api-app-deployment-abc456",
  "path": "/api",
  "version": "1.0.0",
  "endpoints": {
    "users": "/users - GET all users, POST new user",
    "products": "/products - GET all products",
    "health": "/health - Health check"
  }
}
```

#### Admin Service Response (`/admin/stats`):
```json
{
  "service": "admin-service",
  "pod": "admin-app-deployment-def789",
  "statistics": {
    "total_requests": 1250,
    "active_users": 45,
    "error_rate": "0.2%",
    "avg_response_time": "120ms"
  }
}
```

---

## Troubleshooting

### Common Issues and Solutions

#### 1. Images Not Found
**Symptoms**: Pods in `ImagePullBackOff` or `ErrImagePull` status
```bash
kubectl get pods
# Shows: ImagePullBackOff
```

**Solutions**:
```bash
# Check if you're logged into Docker Hub
docker login

# Verify image exists
docker pull khaledhawil/web-app:latest

# Update deployment with correct image name
kubectl edit deployment web-app-deployment
```

#### 2. Ingress Not Working
**Symptoms**: 404 errors or wrong service responses

**Check ingress controller**:
```bash
# Verify NGINX ingress controller is running
kubectl get pods -n ingress-nginx

# Check ingress configuration
kubectl describe ingress web-ingress
```

**Solutions**:
```bash
# Install NGINX ingress controller if missing
kubectl apply -f https://raw.githubusercontent.com/kubernetes/ingress-nginx/controller-v1.8.1/deploy/static/provider/cloud/deploy.yaml

# Verify ingress class
kubectl get ingressclass
```

#### 3. DNS Resolution Issues
**Symptoms**: "Could not resolve host" errors

**Check hosts file**:
```bash
cat /etc/hosts | grep www.example.com
# Should show: 192.168.150.141 www.example.com
```

**Solutions**:
```bash
# Run the update hosts script
sudo ./update-hosts.sh

# Or manually add entry
echo "192.168.150.141 www.example.com" | sudo tee -a /etc/hosts
```

#### 4. Pods Not Ready
**Symptoms**: Pods stuck in `Pending` or `CrashLoopBackOff`

**Debug commands**:
```bash
# Check pod details
kubectl describe pod <pod-name>

# Check logs
kubectl logs <pod-name>

# Check resource usage
kubectl top pods
```

**Common solutions**:
```bash
# If resource issues, check node capacity
kubectl describe nodes

# If health check failures, check endpoint
curl http://pod-ip:port/health
```

#### 5. Wrong IP Address
**Symptoms**: Connection refused errors

**Find correct IP**:
```bash
# Get node IPs
kubectl get nodes -o wide

# Get service details
kubectl get svc -o wide

# Check NodePort
kubectl get svc | grep NodePort
```

#### 6. Port Issues
**Symptoms**: Connection timeouts

**Check ports**:
```bash
# Verify NodePort service
kubectl get svc web-service -o yaml

# Test direct pod access
kubectl port-forward pod/<pod-name> 8080:80
curl http://localhost:8080/health
```

### Advanced Debugging

#### Check Network Connectivity
```bash
# Test from within cluster
kubectl run test-pod --image=busybox -i --tty -- sh
# Inside pod:
nslookup web-service
wget -qO- http://web-service/health
```

#### Verify Path Routing
```bash
# Check ingress controller config
kubectl get ingress web-ingress -o yaml

# Test each path specifically
for path in "" "api" "admin"; do
  echo "Testing /$path"
  curl -H "Host: www.example.com" http://192.168.150.141:31705/$path
done
```

#### Monitor Real-time Logs
```bash
# Watch all pod logs
kubectl logs -f -l "app in (web-app,api-app,admin-app)"

# Watch ingress controller logs
kubectl logs -f -n ingress-nginx -l app.kubernetes.io/name=ingress-nginx
```

---

## Learning Outcomes

After working through this project, you will understand:

1. **Microservices Architecture**: How to split applications into smaller, focused services
2. **Containerization**: Building and managing Docker images for applications
3. **Kubernetes Orchestration**: Deploying and managing containerized applications
4. **Service Discovery**: How services find and communicate with each other
5. **Load Balancing**: Distributing traffic across multiple application instances
6. **Ingress Control**: Advanced routing and traffic management
7. **Health Monitoring**: Implementing application health checks
8. **DevOps Practices**: Automation scripts for building, deploying, and testing

## Next Steps

To extend this project, consider:

1. **Add HTTPS/TLS**: Configure SSL certificates for secure communication
2. **Database Integration**: Replace in-memory data with persistent databases
3. **Monitoring**: Add Prometheus and Grafana for metrics and dashboards
4. **Logging**: Implement centralized logging with ELK stack
5. **CI/CD Pipeline**: Automate building and deployment with GitHub Actions
6. **Scaling**: Add horizontal pod autoscaling based on CPU/memory usage
7. **Security**: Implement authentication and authorization
8. **Multi-environment**: Create development, staging, and production environments

---

## Additional Resources

- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [NGINX Ingress Controller](https://kubernetes.github.io/ingress-nginx/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Docker Documentation](https://docs.docker.com/)
- [kubectl Cheat Sheet](https://kubernetes.io/docs/reference/kubectl/cheatsheet/)

---

*This documentation provides a comprehensive, line-by-line explanation of a Kubernetes path-based routing project. Each component has been explained in simple terms to help you understand not just what the code does, but why it's written that way.*