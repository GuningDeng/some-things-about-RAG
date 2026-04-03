from openai import OpenAI
import json

client = OpenAI(
    api_key="your_api_key", 
    base_url="YOUR_API_URL"
)

def run_native_agent(query, tools_map, tools_schema):
    # initialize messages to save history
    messages = [{"role": "user", "content": query}]

    while step < max_steps:
        # 1. call LLM and handle ReAct logic. note! some LLMs do not integrate ReAct.
        response = client.chat.completions.create(
            model="YOUR_MODEL",
            messages=messages,
            tools=tools_schema,
        )

        msg = response.choices[0].message

        # 2. termination condition: if there are no tool call requests, this is the final answer.
        if not msg.tool_calls:
            return msg.content
        
        # 3. recording intent: pushing the model's "want to use tools" decision into history
        messages.append(msg)

        # 4. acting + observation
        for tool in msg.tool_calls:
            # 
            fun_name = tool.function.name
            args = json.loads(tool.function.arguments)

            # execute native code
            result = tools_map[fun_name](**args)

            # closed loop: recoding results using the "tool" role.
            messages.append({
                "role": "tool",
                "tool_call_id": tool.id,
                "content": str(result)
            })

