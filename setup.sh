#!/bin/bash

# Setup script for RVCTelegram

echo "Setting up RVCTelegram..."

# Create virtual environment
echo "Creating Python 3.10 virtual environment..."
python3.10 -m venv venv310

# Activate venv
source venv310/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt
pip install rvc-python

# Install system dependencies
echo "Installing system dependencies..."
sudo apt update
sudo apt install -y ffmpeg python3-dev build-essential

# Optional GPU support
echo "Installing GPU support (optional)..."
pip install torch==2.1.1+cu118 torchaudio==2.1.1+cu118 --index-url https://download.pytorch.org/whl/cu118

# Download RVC model
echo "Downloading RVC model..."
mkdir -p rvc_model
wget -O rvc_model/zetaTest.zip "https://huggingface.co/megaaziib/my-rvc-models-collection/resolve/main/zetaTest.zip?download=true"
cd rvc_model
unzip zetaTest.zip
cd ..

echo "Setup complete! Run 'source venv310/bin/activate && python bot.py' to start the bot."