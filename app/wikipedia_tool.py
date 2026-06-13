import wikipedia

def search_wikipedia(query: str) -> str:
    try:
        return wikipedia.summary(query, sentences=2)
    except Exception as e:
        return str(e)