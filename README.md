# Quote Scraper

A Python web scraper that extracts quotes, authors, tags, and author information from [quotes.toscrape.com](https://quotes.toscrape.com). This scraper automatically handles pagination and supports both CSV and JSON output formats.

## Features

- ✅ **Complete Data Extraction**: Scrapes quotes, authors, tags, and author URLs
- ✅ **Automatic Pagination**: Dynamically detects and follows "Next" buttons
- ✅ **Duplicate Removal**: Automatically removes duplicate quotes
- ✅ **Multiple Output Formats**: Supports both CSV and JSON output
- ✅ **Robust Error Handling**: Handles network errors and parsing failures
- ✅ **Rate Limiting**: Implements 2-second delays between requests
- ✅ **Progress Tracking**: Shows real-time scraping progress

## Project Structure

```
web-scraper-trae/
├── main.py              # Program entry point
├── scraper.py           # Core scraping logic
├── data/                # Data directory (auto-created)
│   └── quotes.csv       # Default output file
├── requirements.txt     # Dependencies
└── README.md           # This file
```

## Installation

1. Clone or download this project
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
# Scrape and save to CSV (default)
python main.py

# Scrape and save to JSON
python main.py --format json
```

### Advanced Usage

```bash
# Custom output filename
python main.py --output my_quotes.csv

# Custom delay between requests (in seconds)
python main.py --delay 3

# Custom base URL
python main.py --url https://quotes.toscrape.com

# Combine options
python main.py --format json --output data/all_quotes.json --delay 2.5
```

### Command Line Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--format` | `-f` | Output format: csv or json | csv |
| `--output` | `-o` | Output filename | data/quotes.csv or data/quotes.json |
| `--delay` | `-d` | Delay between requests (seconds) | 2.0 |
| `--url` | | Base URL to scrape | https://quotes.toscrape.com |

## Data Format

### CSV Output
The CSV file contains the following columns:
- `text`: The quote text
- `author`: Quote author name
- `tags`: Comma-separated list of tags (e.g., "life,humor")
- `author_url`: Link to author's detail page

### JSON Output
The JSON file contains an array of objects with the same fields as CSV.

## Scraping Behavior

- **Pagination**: Automatically detects and follows "Next" buttons until no more pages are available
- **Rate Limiting**: Waits 2 seconds between requests to avoid being blocked
- **Error Handling**: Continues scraping even if individual pages fail
- **Duplicate Detection**: Removes quotes with identical text content
- **Missing Data**: Fills missing fields with `[NULL]` marker

## Example Output

### CSV Sample
```csv
text,author,tags,author_url
"The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.",Albert Einstein,"change,deep-thoughts,thinking,world",https://quotes.toscrape.com/author/Albert-Einstein/
"It is our choices, Harry, that show what we truly are, far more than our abilities.",J.K. Rowling,"abilities,choices",https://quotes.toscrape.com/author/J-K-Rowling/
```

### JSON Sample
```json
[
  {
    "text": "The world as we have created it is a process of our thinking...",
    "author": "Albert Einstein",
    "tags": "change,deep-thoughts,thinking,world",
    "author_url": "https://quotes.toscrape.com/author/Albert-Einstein/"
  },
  {
    "text": "It is our choices, Harry, that show what we truly are...",
    "author": "J.K. Rowling",
    "tags": "abilities,choices",
    "author_url": "https://quotes.toscrape.com/author/J-K-Rowling/"
  }
]
```

## Performance

- **Pages Scraped**: Typically scrapes 10+ pages (100+ quotes)
- **Speed**: ~2-3 minutes for complete scrape with default 2-second delays
- **Memory Efficient**: Processes pages one at a time

## Error Handling

The scraper handles various error scenarios:

- **Network Errors**: Retries failed requests and continues with next page
- **Parsing Errors**: Skips malformed quotes and continues scraping
- **Missing Elements**: Fills missing data with `[NULL]` marker
- **Pagination Failures**: Safely exits when pagination fails

## Troubleshooting

### Common Issues

1. **No quotes scraped**: Check internet connection and website availability
2. **Permission errors**: Ensure write permissions in the data directory
3. **Slow scraping**: This is normal due to rate limiting for politeness

### Debug Output

The scraper provides detailed progress information:
- Page numbers being scraped
- Number of quotes found per page
- Any errors encountered
- Final statistics

## Legal and Ethical Considerations

- This scraper respects the target website's robots.txt
- Implements reasonable delays to avoid overwhelming the server
- Only scrapes publicly available content
- For educational and personal use only

## Dependencies

- **requests**: For HTTP requests
- **beautifulsoup4**: For HTML parsing
- **lxml**: For faster XML/HTML parsing

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to fork and improve this scraper. Some ideas for enhancement:
- Add proxy support
- Implement concurrent scraping
- Add data validation
- Support for other quote websites