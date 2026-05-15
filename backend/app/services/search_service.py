import requests
from googlesearch import search
from urllib.parse import urlparse

TRUSTED_DOMAINS = [
    "bbc.com",
    "reuters.com",
    "apnews.com",
    "nytimes.com",
    "theguardian.com",
    "cnn.com",
    "aljazeera.com",
    "washingtonpost.com",
    "bloomberg.com",
    "npr.org",
    "indianexpress.com",
    "thehindu.com",
    "ndtv.com",
    "zeenews.india.com",
    "timesofindia.indiatimes.com",
    "x.com ",
    "economictimes.indiatimes.com"
]

def verify_on_web(text: str, num_results: int = 5):
    """
    Searches the web for the given text and checks if it appears in trusted news sources.
    Returns a list of trusted sources found.
    """
    # Extract a headline-like query (first 100 chars or first sentence)
    query = text.split('\n')[0][:150]
    
    print(f"Searching web for: {query}")
    
    trusted_matches = []
    
    try:
        # Perform search
        # Note: googlesearch.search returns a generator of URLs
        results = search(query, num_results=num_results)
        
        for url in results:
            domain = urlparse(url).netloc.lower()
            # Remove 'www.' if present
            if domain.startswith("www."):
                domain = domain[4:]
            
            if any(trusted in domain for trusted in TRUSTED_DOMAINS):
                trusted_matches.append({
                    "source": domain,
                    "url": url
                })
                
    except Exception as e:
        print(f"Search error: {e}")
        return []
        
    return trusted_matches
