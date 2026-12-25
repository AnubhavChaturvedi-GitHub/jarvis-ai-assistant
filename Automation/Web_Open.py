import webbrowser
from Automation.Web_Data import websites


def find_websites(text):
    """All website names from the list that are in the sentence, the longest names first."""
    found, rest = [], f" {text.lower()} "
    for name in sorted(websites, key=len, reverse=True):
        if f" {name} " in rest:
            found.append(name)
            rest = rest.replace(f" {name} ", " ")
    return sorted(found, key=text.lower().find)


def openweb(text):
    names = find_websites(text)
    for name in names:
        url = websites[name]
        webbrowser.open(url if url.startswith("http") else "https://" + url)
    return names
