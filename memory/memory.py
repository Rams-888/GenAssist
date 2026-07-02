memory = {

    "last_intent": None,

    "last_app": None,

    "last_query": None,

    "last_text": None

}


def update(data):

    if "intent" in data:
        memory["last_intent"] = data["intent"]

    if "query" in data:
        memory["last_query"] = data["query"]

    if "text" in data:
        memory["last_text"] = data["text"]

    if data.get("intent") == "OPEN_BROWSER":
        memory["last_app"] = "browser"

    elif data.get("intent") == "OPEN_NOTEPAD":
        memory["last_app"] = "notepad"


def get():

    return memory