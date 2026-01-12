# tools/scraping_tools.py

from server import mcp
from utils.web_scraper import scrape_website, get_page_text

@mcp.tool()
def scrape_url(url: str) -> str:
    """
    Scrape a website and return structured information about its content.

    Args:
        url: The URL to scrape (e.g., 'https://example.com')

    Returns:
        A formatted summary of the webpage including title, headings, links, and content
    """
    result = scrape_website(url)

    if 'error' in result:
        return result['error']

    # Format the response nicely
    output = [
        f"URL: {result['url']}",
        f"Status: {result['status_code']}",
        f"Title: {result['title']}",
        f"Description: {result['description']}",
        "",
        "Headings:",
    ]

    # Add headings
    for level, headings in result['headings'].items():
        if headings:
            output.append(f"  {level.upper()}: {', '.join(headings[:3])}")

    output.append("")
    output.append(f"Links Found: {result['links_count']}")
    output.append("Sample Links:")
    for link in result['links'][:5]:
        if link['text']:
            output.append(f"  - {link['text']}: {link['url']}")

    output.append("")
    output.append(f"Paragraphs Found: {result['paragraphs_count']}")
    output.append("First Few Paragraphs:")
    for i, para in enumerate(result['paragraphs'][:3], 1):
        if len(para) > 150:
            para = para[:150] + "..."
        output.append(f"  {i}. {para}")

    return "\n".join(output)


@mcp.tool()
def get_webpage_text(url: str) -> str:
    """
    Extract all text content from a webpage.

    Args:
        url: The URL to extract text from (e.g., 'https://example.com')

    Returns:
        Plain text content of the webpage
    """
    return get_page_text(url)
