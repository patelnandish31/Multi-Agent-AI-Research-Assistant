import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from tavily import TavilyClient
from langchain.tools import tool
from rich import print

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query : str) -> str:
    """search the web for recent and reliable information on a topic. Returns Titles, URLs and snipets of the top 5 results."""
    response = tavily.search(query = query, search_depth="advanced")

    results = []
    for item in response["results"]:
        results.append(f"Title: {item['title']}\nURL: {item['url']}\nSnippet: {item['content']}")
    return "\n----\n".join(results)


@tool
def scrape_url(url: str) -> str:
    """Scrape the content of a given URL and return the text."""
    try:
        response = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")
        for tag in soup(["script", "style", "header", "footer", "nav", "aside"]):
            tag.decompose()
        text = soup.get_text(separator=" ", strip=True)[ : 3000]
        return text
    except requests.exceptions.RequestException as e:
        return f"Error fetching the URL: {e}"