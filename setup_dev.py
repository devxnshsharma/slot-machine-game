#!/usr/bin/env python3
"""Quick start script for development."""

import subprocess
import sys
from pathlib import Path

def run_command(cmd, description):
    """Run a command and report results."""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"{'='*60}")
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print(f"⚠️  {description} failed with code {result.returncode}")
        return False
    print(f"✅ {description} completed")
    return True

def main():
    """Main setup routine."""
    print("🎰 Slot Machine Game - Development Setup\n")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        sys.exit(1)
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected\n")
    
    # Install dependencies
    if not run_command(
        "pip install -r requirements.txt",
        "Install dependencies"
    ):
        sys.exit(1)
    
    # Create directories
    Path("logs").mkdir(exist_ok=True)
    Path("data").mkdir(exist_ok=True)
    print("✅ Directories created")
    
    # Run tests
    if not run_command(
        "python -m pytest tests/ -v",
        "Run unit tests"
    ):
        print("⚠️  Some tests failed, but continuing...")
    
    print("\n" + "="*60)
    print("✅ Setup complete!")
    print("="*60)
    print("\nTo start the game:")
    print("  python main.py")
    print("\nTo run tests:")
    print("  python -m pytest tests/ -v")
    print("\nFor development with debug mode:")
    print("  DEBUG_MODE=true python main.py")
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
