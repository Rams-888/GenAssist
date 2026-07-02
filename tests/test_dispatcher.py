from automation.dispatcher import dispatch

commands = [

    {
        "intent": "OPEN_NOTEPAD",
        "parameters": {}
    },

    {
        "intent": "SEARCH_GOOGLE",
        "parameters": {
            "query": "Python"
        }
    },

    {
        "intent": "TYPE_TEXT",
        "parameters": {
            "text": "Hello GenAssist"
        }
    }

]

for command in commands:
    dispatch(command)