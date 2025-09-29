#!/bin/bash

# Script to update /etc/hosts file

echo "Updating /etc/hosts file..."
echo "This script requires sudo privileges to modify /etc/hosts"

# Backup current /etc/hosts
sudo cp /etc/hosts /etc/hosts.backup.$(date +%Y%m%d_%H%M%S)

# Remove existing entries if they exist
sudo sed -i '/www.example.com/d' /etc/hosts

# Add new entry
echo "" | sudo tee -a /etc/hosts
echo "# Path-based routing scenario" | sudo tee -a /etc/hosts
echo "192.168.150.141 www.example.com" | sudo tee -a /etc/hosts

echo ""
echo "/etc/hosts updated successfully!"
echo ""
echo "Added entry:"
echo "192.168.150.141 www.example.com"
echo ""
echo "You can now test the applications:"
echo "  Web:   http://www.example.com:31705/"
echo "  API:   http://www.example.com:31705/api"
echo "  Admin: http://www.example.com:31705/admin"