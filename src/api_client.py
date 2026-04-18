import requests

def fetch_post():
    # This function calls a sample public API
    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        # Send GET request
        response = requests.get(url, timeout=10)

        # Raise error if request fails
        response.raise_for_status()

        # Convert response to JSON (Python dictionary)
        data = response.json()
        return data

    except requests.RequestException as error:
        return {"error": str(error)}