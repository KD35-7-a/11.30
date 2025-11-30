#!/usr/bin/env python3
"""
Simple verification script to check if the scraper module loads correctly
"""

import sys
import os

print("Python version:", sys.version)
print("Current directory:", os.getcwd())
print("Python path:", sys.path)

try:
    # Test basic imports
    print("\nTesting basic imports...")
    import requests
    print("✅ requests imported successfully")
    
    from bs4 import BeautifulSoup
    print("✅ BeautifulSoup imported successfully")
    
    import csv
    print("✅ csv imported successfully")
    
    import json
    print("✅ json imported successfully")
    
    # Test scraper import
    print("\nTesting scraper module...")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from scraper import QuoteScraper
    print("✅ QuoteScraper imported successfully")
    
    # Test initialization
    scraper = QuoteScraper(delay=0.1)
    print("✅ QuoteScraper initialized successfully")
    
    print("\n✅ All imports successful! The scraper is ready to use.")
    print("Run: python main.py")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Please install requirements: pip install -r requirements.txt")
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()