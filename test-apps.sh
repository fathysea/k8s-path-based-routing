#!/bin/bash

# Script to test path-based routing

echo "Testing Path-Based Routing..."
echo "============================="

NODE_PORT="31705"
HOST="www.example.com"

echo ""
echo "Testing root path (/) - Web Service:"
curl -s -H "Host: ${HOST}" http://192.168.150.141:${NODE_PORT}/json | jq .

echo ""
echo "Testing API path (/api) - API Service:"
curl -s -H "Host: ${HOST}" http://192.168.150.141:${NODE_PORT}/api | jq .

echo ""
echo "Testing API users endpoint (/api/users):"
curl -s -H "Host: ${HOST}" http://192.168.150.141:${NODE_PORT}/api/users | jq .

echo ""
echo "Testing API products endpoint (/api/products):"
curl -s -H "Host: ${HOST}" http://192.168.150.141:${NODE_PORT}/api/products | jq .

echo ""
echo "Testing Admin path (/admin/stats) - Admin Service:"
curl -s -H "Host: ${HOST}" http://192.168.150.141:${NODE_PORT}/admin/stats | jq .

echo ""
echo "Testing Admin logs (/admin/logs):"
curl -s -H "Host: ${HOST}" http://192.168.150.141:${NODE_PORT}/admin/logs | jq .

echo ""
echo "Testing with domain name (requires /etc/hosts entry):"
echo "Root: curl http://www.example.com:${NODE_PORT}/"
echo "API:  curl http://www.example.com:${NODE_PORT}/api"  
echo "Admin: curl http://www.example.com:${NODE_PORT}/admin"