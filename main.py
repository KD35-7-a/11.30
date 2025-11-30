#!/usr/bin/env python3
"""
Quote Scraper - Main Entry Point

A web scraper for quotes.toscrape.com that extracts quotes, authors, tags, and author URLs.
Supports both CSV and JSON output formats.
"""

import argparse
import sys
import os
from scraper import QuoteScraper


def main():
    """Main function to handle command line arguments and run the scraper"""
    parser = argparse.ArgumentParser(
        description='Scrape quotes from quotes.toscrape.com',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                    # Scrape and save to CSV (default)
  python main.py --format json      # Scrape and save to JSON
  python main.py --output myfile.csv  # Custom output filename
  python main.py --delay 3          # Set 3-second delay between requests
        """
    )
    
    parser.add_argument(
        '--format', '-f',
        choices=['csv', 'json'],
        default='csv',
        help='Output format (default: csv)'
    )
    
    parser.add_argument(
        '--output', '-o',
        type=str,
        help='Output filename (default: data/quotes.csv or data/quotes.json)'
    )
    
    parser.add_argument(
        '--delay', '-d',
        type=float,
        default=2.0,
        help='Delay between requests in seconds (default: 2.0)'
    )
    
    parser.add_argument(
        '--url',
        type=str,
        default='https://quotes.toscrape.com',
        help='Base URL to start scraping (default: https://quotes.toscrape.com)'
    )
    
    args = parser.parse_args()
    
    # Validate delay
    if args.delay < 0:
        print("Error: Delay must be non-negative")
        sys.exit(1)
    
    # Create output directory if it doesn't exist
    output_dir = os.path.dirname(args.output) if args.output else 'data'
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    print("=" * 50)
    print("Quote Scraper - Starting...")
    print(f"Base URL: {args.url}")
    print(f"Output format: {args.format.upper()}")
    print(f"Request delay: {args.delay} seconds")
    print("=" * 50)
    
    try:
        # Initialize scraper
        scraper = QuoteScraper(base_url=args.url, delay=args.delay)
        
        # Run scraping
        success = scraper.run(output_format=args.format, output_file=args.output)
        
        if success:
            print("\n✅ Scraping completed successfully!")
            sys.exit(0)
        else:
            print("\n❌ Scraping failed!")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Scraping interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()