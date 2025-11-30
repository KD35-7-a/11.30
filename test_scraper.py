#!/usr/bin/env python3
"""
Simple test script to verify the scraper functionality
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from scraper import QuoteScraper
    print("✅ Successfully imported QuoteScraper")
    
    # Test basic functionality
    scraper = QuoteScraper(delay=1)  # 1 second delay for testing
    print("✅ QuoteScraper initialized successfully")
    
    # Test a single page fetch
    print("Testing single page fetch...")
    html_content = scraper.fetch_page('https://quotes.toscrape.com')
    
    if html_content:
        print("✅ Successfully fetched the main page")
        
        # Test parsing
        quotes = scraper.parse_page(html_content)
        print(f"✅ Found {len(quotes)} quotes on the first page")
        
        if quotes:
            print("\nSample quote:")
            sample = quotes[0]
            print(f"Text: {sample['text'][:100]}...")
            print(f"Author: {sample['author']}")
            print(f"Tags: {sample['tags']}")
            print(f"Author URL: {sample['author_url']}")
            
            # Test next page detection
            next_url = scraper.get_next_page_url(html_content)
            if next_url:
                print(f"✅ Found next page: {next_url}")
            else:
                print("⚠️  No next page found")
            
            print("\n✅ All tests passed! The scraper is working correctly.")
            print("You can now run: python main.py")
        else:
            print("❌ No quotes found in the page content")
    else:
        print("❌ Failed to fetch the page")
        
except ImportError as e:
    print(f"❌ Failed to import scraper module: {e}")
    print("Make sure scraper.py is in the same directory")
except Exception as e:
    print(f"❌ Error during testing: {e}")
    import traceback
    traceback.print_exc()