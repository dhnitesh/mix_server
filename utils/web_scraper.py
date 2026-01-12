import requests
from bs4 import BeautifulSoup
from typing import Dict, List, Optional


def scrape_website(url: str) -> Dict[str, any]:
    """
    Scrape a website and return structured information.

    Args:
        url: The URL to scrape (e.g., 'https://example.com')

    Returns:
        A dictionary containing scraped information
    """
    try:
        # Add headers to avoid being blocked
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Parse HTML
        soup = BeautifulSoup(response.content, 'lxml')

        # Extract basic information
        title = soup.title.string if soup.title else "No title found"

        # Get all headings
        headings = {
            'h1': [h.get_text(strip=True) for h in soup.find_all('h1')],
            'h2': [h.get_text(strip=True) for h in soup.find_all('h2')],
            'h3': [h.get_text(strip=True) for h in soup.find_all('h3')],
        }

        # Get all links
        links = []
        for link in soup.find_all('a', href=True):
            links.append({
                'text': link.get_text(strip=True),
                'url': link['href']
            })

        # Get all paragraphs
        paragraphs = [p.get_text(strip=True) for p in soup.find_all('p') if p.get_text(strip=True)]

        # Get meta description
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        description = meta_desc['content'] if meta_desc and meta_desc.get('content') else "No description"

        return {
            'url': url,
            'status_code': response.status_code,
            'title': title,
            'description': description,
            'headings': headings,
            'links_count': len(links),
            'links': links[:10],  # Return first 10 links
            'paragraphs_count': len(paragraphs),
            'paragraphs': paragraphs[:5],  # Return first 5 paragraphs
        }

    except requests.RequestException as e:
        return {
            'error': f"Failed to scrape {url}: {str(e)}"
        }


def get_page_text(url: str) -> str:
    """
    Get all text content from a webpage.

    Args:
        url: The URL to scrape

    Returns:
        Plain text content of the page
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'lxml')

        # Remove script and style elements
        for script in soup(['script', 'style']):
            script.decompose()

        # Get text
        text = soup.get_text()

        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = '\n'.join(chunk for chunk in chunks if chunk)

        return text

    except requests.RequestException as e:
        return f"Error: Failed to get text from {url}: {str(e)}"
