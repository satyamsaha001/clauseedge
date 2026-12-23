#!/usr/bin/env python3
"""
Test script to verify Python environment setup
"""

import sys
import os

def main():
    print("Python Environment Test")
    print("=" * 30)
    
    print(f"Python executable: {sys.executable}")
    print(f"Python version: {sys.version}")
    print(f"Working directory: {os.getcwd()}")
    
    # Check if we're in virtual environment
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("✓ Successfully activated virtual environment")
    else:
        print("⚠ Virtual environment not detected")
        
    # List current packages
    print("\nInstalled packages:")
    try:
        import pkg_resources
        installed_packages = [d for d in pkg_resources.working_set]
        for package in sorted(installed_packages, key=lambda p: p.project_name.lower()):
            print(f"  {package.project_name} {package.version}")
    except Exception as e:
        print(f"Could not list packages: {e}")
        
    print("\nEnvironment test completed successfully!")

if __name__ == "__main__":
    main()