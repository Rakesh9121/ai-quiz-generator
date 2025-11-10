import requests
from bs4 import BeautifulSoup

def scrape_wikipedia(url: str):
    try:
        response = requests.get(url, headers={'User-Agent': 'DeepKlarity-Quiz-App/1.0'})
        response.raise_for_status() # Raise an exception for bad status codes
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return None, None

    soup = BeautifulSoup(response.content, 'html.parser')

    # 1. Get the title
    title_tag = soup.find('h1', id='firstHeading')
    title = title_tag.text if title_tag else "Untitled"

    # 2. Get the main content
    content_div = soup.find('div', id='mw-content-text')
    
    if not content_div:
        return title, ""

    # 3. Clean the content
    
    # Remove unwanted elements like tables, reference links, etc.
    for tag in content_div.find_all(['table', 'sup', 'div.reflist', 'div.navbox', 'div.noprint']):
        tag.decompose()

    parser_output = content_div.find('div', class_='mw-parser-output')
    search_area = parser_output if parser_output else content_div

    # Extract text from paragraphs
    paragraphs = content_div.find_all('p') # Only direct children
    
    clean_text = ""
    for p in paragraphs:
        text = p.get_text().strip()
        # Add a paragraph break if the paragraph is not empty
        if text:
            clean_text += text + "\n\n"
    
    # Limit to a reasonable length for the LLM context
    max_length = 8000 # Approx. 2000 tokens
    return title, clean_text[:max_length]