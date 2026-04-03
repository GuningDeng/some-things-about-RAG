from agent_tools import available_functions, tools_schema
from openai import OpenAI

client = OpenAI(
    api_key="your_api_key", 
    base_url="YOUR_API_URL"
)

# example of Function Calling
def run_agent():
    
    messages = [
        {"role": "system", "content": "system_prompt"},
        {"role": "user", "content": "I need accuracy data"}
    ]

    response = client.chat.completions.create(
        model="YOUR_MODEL",
        messages=messages,
        tools=tools_schema,
    )

    ai_message = response.choices[0].message
    messages.append(ai_message) # add the feedback for AI to history

    """
    handler: check if functions are called
    
    """