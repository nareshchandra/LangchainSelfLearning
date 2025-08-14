from langchain_community.tools.tavily_search import TavilySearchResults


def get_profile_url_tavily(name: str):
    """
    Looks up a person's LinkedIn profile based on their name using Tavily Search.

    Args:
        name (str): The name of the person to look up.

    Returns:
        str: The LinkedIn profile URL of the person.
    """
    search = TavilySearchResults()
    
    results = search.run("{name}")
    
    return results