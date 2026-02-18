import requests

def fetch_html(url: str) -> str:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text

def read_html_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
