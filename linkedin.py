import os
import requests
from dotenv import load_dotenv

load_dotenv()

def get_linkedin_profile_info(linkedin_url: str, mock: bool = False) :
    """
    Fetches LinkedIn profile information from a given URL.
    
    Args:
        linkedin_url (str): The LinkedIn profile URL.
        mock (bool): If True, returns mock data instead of making an API call.
    
    """
    if mock:
        # Replace with actual API call logic
        response = requests.get(linkedin_url, timeout= 10)
    else:
        print("mock:", mock)
        api_endpoint = "https://api.scrapin.io/enrichment/profile"
        params = {
            "apikey": os.environ.get("SCRAPIN_API_KEY"),
            "linkedinUrl": linkedin_url
        }
        response = requests.get(api_endpoint, params=params, timeout= 10)

    data = response.json().get("person")

    return data
    
    
if __name__ == "__main__":
    linkedin_url = "https://gist.githubusercontent.com/nareshchandra/6b238ffd3945564693e81047feb5ebe4/raw/ef6f6e42ae0a4c1bc6cbaefb802816fb3251b0ca/naresh_linkedin.json"
    try:
        profile_info = get_linkedin_profile_info(linkedin_url, mock=False)
        print("Profile Information:", profile_info)
    except Exception as e:
        print("Error:", e)