# Setup configuration for Football Match Animator

import subprocess
import sys

def setup():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("\n✅ Setup complete!")
        print("\nTo run the app, execute:")
        print("   streamlit run app.py")
    except subprocess.CalledProcessError:
        print("\n❌ Error installing packages. Please try manually:")
        print("   pip install -r requirements.txt")
        sys.exit(1)

if __name__ == "__main__":
    setup()