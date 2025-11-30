import requests
from bs4 import BeautifulSoup
import csv
import json
import time
import os
from urllib.parse import urljoin


class QuoteScraper:
    def __init__(self, base_url='https://quotes.toscrape.com', delay=2):
        self.base_url = base_url
        self.delay = delay
        self.quotes_data = []
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def fetch_page(self, url):
        """Fetch a single page with error handling"""
        try:
            response = self.session.get(url)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    def parse_quote(self, quote_element):
        """Parse a single quote element"""
        try:
            # Extract quote text
            text_elem = quote_element.find('span', class_='text')
            text = text_elem.get_text(strip=True) if text_elem else '[NULL]'
            
            # Extract author
            author_elem = quote_element.find('small', class_='author')
            author = author_elem.get_text(strip=True) if author_elem else '[NULL]'
            
            # Extract tags
            tags_elem = quote_element.find('div', class_='tags')
            tags = []
            if tags_elem:
                tag_elems = tags_elem.find_all('a', class_='tag')
                tags = [tag.get_text(strip=True) for tag in tag_elems]
            tags_str = ','.join(tags) if tags else '[NULL]'
            
            # Extract author URL
            author_link_elem = quote_element.find('a', href=True, text='(about)')
            author_url = '[NULL]'
            if author_link_elem:
                author_url = urljoin(self.base_url, author_link_elem['href'])
            
            return {
                'text': text,
                'author': author,
                'tags': tags_str,
                'author_url': author_url
            }
        except Exception as e:
            print(f"Error parsing quote: {e}")
            return None
    
    def parse_page(self, html_content):
        """Parse a page and extract quotes"""
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            quotes = soup.find_all('div', class_='quote')
            
            page_quotes = []
            for quote in quotes:
                parsed_quote = self.parse_quote(quote)
                if parsed_quote:
                    page_quotes.append(parsed_quote)
            
            return page_quotes
        except Exception as e:
            print(f"Error parsing page: {e}")
            return []
    
    def get_next_page_url(self, html_content):
        """Extract next page URL if exists"""
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            next_button = soup.find('li', class_='next')
            
            if next_button:
                next_link = next_button.find('a', href=True)
                if next_link and 'disabled' not in next_link.get('class', []):
                    return urljoin(self.base_url, next_link['href'])
            
            return None
        except Exception as e:
            print(f"Error finding next page: {e}")
            return None
    
    def scrape_all_pages(self, start_url=None):
        """Scrape all pages starting from the given URL"""
        if start_url is None:
            start_url = self.base_url
        
        current_url = start_url
        page_count = 0
        total_quotes = 0
        
        print("Starting web scraping...")
        
        while current_url:
            page_count += 1
            print(f"Scraping page {page_count}: {current_url}")
            
            # Fetch page
            html_content = self.fetch_page(current_url)
            if not html_content:
                print(f"Failed to fetch page {page_count}, stopping...")
                break
            
            # Parse quotes
            page_quotes = self.parse_page(html_content)
            if page_quotes:
                self.quotes_data.extend(page_quotes)
                total_quotes += len(page_quotes)
                print(f"  Found {len(page_quotes)} quotes on this page")
            else:
                print(f"  No quotes found on page {page_count}")
            
            # Check for next page
            next_url = self.get_next_page_url(html_content)
            if not next_url:
                print("No more pages to scrape")
                break
            
            current_url = next_url
            
            # Respect delay
            if current_url:
                time.sleep(self.delay)
        
        print(f"\nScraping completed!")
        print(f"Total pages scraped: {page_count}")
        print(f"Total quotes collected: {total_quotes}")
        
        return page_count, total_quotes
    
    def remove_duplicates(self):
        """Remove duplicate quotes based on text content"""
        seen = set()
        unique_quotes = []
        
        for quote in self.quotes_data:
            quote_text = quote['text']
            if quote_text not in seen:
                seen.add(quote_text)
                unique_quotes.append(quote)
        
        duplicates_removed = len(self.quotes_data) - len(unique_quotes)
        if duplicates_removed > 0:
            print(f"Removed {duplicates_removed} duplicate quotes")
        
        self.quotes_data = unique_quotes
        return len(unique_quotes)
    
    def save_to_csv(self, filename):
        """Save quotes to CSV file"""
        try:
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['text', 'author', 'tags', 'author_url']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for quote in self.quotes_data:
                    writer.writerow(quote)
            
            print(f"Data saved to CSV: {filename}")
            return True
        except Exception as e:
            print(f"Error saving to CSV: {e}")
            return False
    
    def save_to_json(self, filename):
        """Save quotes to JSON file"""
        try:
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            
            with open(filename, 'w', encoding='utf-8') as jsonfile:
                json.dump(self.quotes_data, jsonfile, ensure_ascii=False, indent=2)
            
            print(f"Data saved to JSON: {filename}")
            return True
        except Exception as e:
            print(f"Error saving to JSON: {e}")
            return False
    
    def run(self, output_format='csv', output_file=None):
        """Main method to run the scraper"""
        # Scrape all pages
        pages, total_quotes = self.scrape_all_pages()
        
        if total_quotes == 0:
            print("No quotes were scraped. Exiting...")
            return False
        
        # Remove duplicates
        unique_count = self.remove_duplicates()
        
        # Save data
        if output_format.lower() == 'json':
            if output_file is None:
                output_file = 'data/quotes.json'
            success = self.save_to_json(output_file)
        else:
            if output_file is None:
                output_file = 'data/quotes.csv'
            success = self.save_to_csv(output_file)
        
        if success:
            print(f"Scraping completed successfully!")
            print(f"Final data saved with {unique_count} unique quotes")
            return True
        else:
            print("Failed to save data")
            return False