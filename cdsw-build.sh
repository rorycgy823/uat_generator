#!/bin/bash

# CDSW Build Script for UAT Generator
# This script sets up the environment for Cloudera Data Science Workbench

echo "🚀 Setting up UAT Generator for CDSW..."

# Update system packages
echo "📦 Updating system packages..."
pip install --upgrade pip

# Install Python dependencies
echo "📋 Installing Python dependencies..."
pip install -r requirements.txt

# Create necessary directories
echo "📁 Creating application directories..."
mkdir -p logs
mkdir -p temp
mkdir -p config

# Set proper permissions
echo "🔐 Setting file permissions..."
chmod +x app_final.py
chmod +x cdsw-build.sh

# Verify installation
echo "✅ Verifying installation..."
python -c "import flask, yaml, psutil; print('All dependencies installed successfully')"

echo "🎉 CDSW setup complete!"
echo "📊 To start the application, run: python app_final.py"
