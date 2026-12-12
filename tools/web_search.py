import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

API_KEY=os.getenv("TAVILY_API_KEY")
client=TavilyClient(api_key=API_KEY)

def web_search(query):
    response=client.search(
        query=query,
        search_depth="basic",
        max_results=5
    )
    return response["results"]