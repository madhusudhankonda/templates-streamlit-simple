#!/usr/bin/env python3
"""
Simple script to run the Streamlit application.
This can be used as an alternative to running 'streamlit run app.py' directly.
"""

import subprocess
import sys
import os

def check_requirements():
    """Check if required packages are installed."""
    try:
        import streamlit
        import pandas
        import numpy
        import plotly
        return True
    except ImportError as e:
        print(f"❌ Missing required package: {e.name}")
        print("📦 Please install requirements: pip install -r requirements.txt")
        return False

def main():
    """Main function to run the Streamlit app."""
    print("🚀 Starting Streamlit Template Application...")
    
    # Check if we're in the right directory
    if not os.path.exists("app.py"):
        print("❌ Error: app.py not found. Make sure you're in the correct directory.")
        sys.exit(1)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    print("✅ All requirements satisfied!")
    print("🌐 Starting Streamlit server...")
    print("📍 Application will be available at: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Run Streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.headless", "false",
            "--server.runOnSave", "true"
        ])
    except KeyboardInterrupt:
        print("\n⏹️  Server stopped by user")
    except Exception as e:
        print(f"❌ Error running Streamlit: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
