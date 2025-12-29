"""
Simple script to run the Welfare Scheme Chatbot website
"""

import os
import sys
import subprocess
import webbrowser
import time

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import flask
        import flask_cors
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"Missing dependency: {e}")
        print("Installing required packages...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("Dependencies installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("Failed to install dependencies")
            return False

def run_website():
    """Run the Flask website"""
    print("\nStarting Welfare Scheme Chatbot Website...")
    print("="*60)
    
    # Check dependencies
    if not check_dependencies():
        return
    
    # Import after ensuring dependencies are installed
    from flask_app import app
    
    print("\nStarting server...")
    print("Website will be available at: http://localhost:5000")
    print("The browser will open automatically in 3 seconds...")
    print("\nFeatures available:")
    print("   • Interactive chat with the bot")
    print("   • Example scenarios to try")
    print("   • Browse all 18 government schemes")
    print("   • Learn about the system")
    print("\nPress Ctrl+C to stop the server")
    print("="*60)
    
    # Open browser after a short delay
    def open_browser():
        time.sleep(3)
        webbrowser.open('http://localhost:5000')
    
    import threading
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Run Flask app
    try:
        app.run(host='0.0.0.0', port=5000, debug=False)
    except KeyboardInterrupt:
        print("\n\nServer stopped. Thank you for using Welfare Scheme Chatbot!")
    except Exception as e:
        print(f"\nError starting server: {e}")
        print("Please check that port 5000 is available and try again.")

if __name__ == "__main__":
    run_website()