import requests

def fetch_page(url : str) -> str | None:

    """
    Args:
        url (str): The URL of the page to fetch.

    Returns:
        str | None: The HTML content of the page if the request is successful, otherwise None.
    """


    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.Timeout:
        print(f"Request timed out.")
        return None
    except requests.exceptions.RequestException:
        print(f"An error occurred while making the request.")
        return None
    except requests.exceptions.ConnectionError as error:
        print(f"Connection error: {error}")
        return None

    if response.status_code == 200:
        return response.text
    
    print(f"Failed to fetch the page. Status code: {response.status_code}")
    return None


url = "alligareimoveis.com.br"

html = fetch_page(url)

if html is not None:
    print(html[:500])
    