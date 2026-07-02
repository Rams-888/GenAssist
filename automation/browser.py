import webbrowser
from urllib.parse import quote_plus


def open_url(url):
    """Open any website."""

    if not url.startswith("http"):
        url = "https://" + url

    webbrowser.open(url)

    return True


def search_google(query):
    """Search Google."""

    url = f"https://www.google.com/search?q={quote_plus(query)}"

    webbrowser.open(url)

    return True


def search_youtube(query):
    """Search YouTube."""

    url = f"https://www.youtube.com/results?search_query={quote_plus(query)}"

    webbrowser.open(url)

    return True


def search_github(query):

    url = f"https://github.com/search?q={quote_plus(query)}"

    webbrowser.open(url)

    return True


def search_stackoverflow(query):

    url = f"https://stackoverflow.com/search?q={quote_plus(query)}"

    webbrowser.open(url)

    return True