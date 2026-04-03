def list_results(args=None):
    try:
        return "results"
    except Exception as e:
        return "error"

def search_element(args):
    try:
        return "search_results"
    except Exception as e:
        return "fetching error"
    
# function mapper (called by main)
available_functions = {
    "list_files": list_results,
    "move_file": search_element
}

# define tools (readed by LLM)
tools_schema = [
    {
        "type": "function",
        "function": {
            "name": "list_results",
            "description": "about the function",
            "parameters": {
                "type": "object", 
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_element",
            "description": "about the function",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string", 
                        "description": "Search for items that include this field."
                    },
                    "category": {
                        "type": "string", 
                        "description": "Search scope."
                    }
                },
                "required": ["field", "scope"]
            }
        }
    }
]

