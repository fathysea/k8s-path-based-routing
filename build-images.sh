#!/bin/bash

# Script to build and push Docker images to Docker Hub
DOCKERHUB_USERNAME="khaledhawil"

echo "Building and pushing applications to Docker Hub..."

# Build and push web-app
echo "Building web-app..."
cd apps/web-app
docker build -t ${DOCKERHUB_USERNAME}/web-app:latest .
docker push ${DOCKERHUB_USERNAME}/web-app:latest
cd ../..

# Build and push api-app
echo "Building api-app..."
cd apps/api-app
docker build -t ${DOCKERHUB_USERNAME}/api-app:latest .
docker push ${DOCKERHUB_USERNAME}/api-app:latest
cd ../..

# Build and push admin-app
echo "Building admin-app..."
cd apps/admin-app
docker build -t ${DOCKERHUB_USERNAME}/admin-app:latest .
docker push ${DOCKERHUB_USERNAME}/admin-app:latest
cd ..

echo "All images built and pushed successfully!"