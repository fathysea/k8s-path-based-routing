#!/bin/bash

# Script to deploy applications to Kubernetes

echo "Deploying path-based routing applications to Kubernetes..."

# Apply all Kubernetes manifests
kubectl apply -f k8s-manifests/web-app.yaml
kubectl apply -f k8s-manifests/api-app.yaml
kubectl apply -f k8s-manifests/admin-app.yaml
kubectl apply -f k8s-manifests/ingress.yaml

echo "Waiting for deployments to be ready..."
kubectl wait --for=condition=available --timeout=300s deployment/web-app-deployment
kubectl wait --for=condition=available --timeout=300s deployment/api-app-deployment
kubectl wait --for=condition=available --timeout=300s deployment/admin-app-deployment

echo "Checking pod status..."
kubectl get pods -l "app in (web-app,api-app,admin-app)"

echo ""
echo "Checking services..."
kubectl get svc

echo ""
echo "Checking ingress..."
kubectl get ingress web-ingress
kubectl describe ingress web-ingress

echo ""
echo "Deployment completed!"
echo ""
echo "Update your /etc/hosts file with:"
echo "192.168.150.141 www.example.com"
echo ""
echo "Then test:"
echo "  curl http://www.example.com:31705/"
echo "  curl http://www.example.com:31705/api"
echo "  curl http://www.example.com:31705/admin"