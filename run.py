#!/usr/bin/env python3
"""
Quick start script for the AI Lead Qualification Bot.
This script handles environment setup and launches the application.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python version: {sys.version.split()[0]}")

def check_virtual_environment():
    """Check if virtual environment is activated."""
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("⚠️  Warning: Virtual environment not detected")
        print("It's recommended to use a virtual environment:")
        print("  python -m venv myenv")
        print("  myenv\\Scripts\\activate  # Windows")
        print("  source myenv/bin/activate  # macOS/Linux")
        return False
    print("✅ Virtual environment detected")
    return True

def check_dependencies():
    """Check if required dependencies are installed."""
    try:
        import gradio
        import transformers
        import torch
        import sentence_transformers
        print("✅ All required dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def setup_environment():
    """Set up environment variables."""
    # Check if .env file exists
    env_file = Path(".env")
    if not env_file.exists():
        template_file = Path("env_template.txt")
        if template_file.exists():
            print("📝 Creating .env file from template...")
            with open(template_file, 'r') as f:
                template_content = f.read()
            with open(env_file, 'w') as f:
                f.write(template_content)
            print("✅ Created .env file. Edit it to add your API keys if needed.")
        else:
            print("⚠️  No .env file found. API keys will use default values.")
    
    # Load environment variables
    try:
        from dotenv import load_dotenv
        load_dotenv()
        print("✅ Environment variables loaded")
    except ImportError:
        print("⚠️  python-dotenv not installed. Environment variables may not load properly.")

def create_directories():
    """Create necessary directories if they don't exist."""
    directories = [
        "logs",
        "data/vector_store",
        "models/trained_models"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    
    print("✅ Directories created")

def main():
    """Main function to run the application."""
    print("🚀 Starting AI Lead Qualification Bot...")
    print("=" * 50)
    
    # Pre-flight checks
    check_python_version()
    check_virtual_environment()
    
    if not check_dependencies():
        print("\n❌ Please install dependencies and try again.")
        sys.exit(1)
    
    # Setup
    setup_environment()
    create_directories()
    
    print("\n" + "=" * 50)
    print("🎯 Starting the application...")
    print("📱 The UI will be available at: http://localhost:7860")
    print("🛑 Press Ctrl+C to stop the application")
    print("=" * 50)
    
    try:
        # Import and run the main application
        from app import main as app_main
        app_main()
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        print("Please check the logs for more details")
        sys.exit(1)

if __name__ == "__main__":
    main()
