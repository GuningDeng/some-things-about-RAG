import os
import json
import sys
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field

client = OpenAI(
    api_key="your_api_key", 
    base_url="YOUR_API_URL"
)

"""
1, define the structure of output
"""
class AccountItem(BaseModel):
    amount: float = Field(description="The transaction amount must be a number. If no amount is mentioned, the default value is 0.0.")
    category: str = Field(description="Transaction categories can only be selected from the following:[Dining, Transportation, Shopping, Tour Guides, Tickets, Entertainment, Other]")
    product: str = Field(description="Specific product or service name")
    sentiment: str = Field(description="The emotions experienced during consumption, such as happiness, regret, heartache, anticipation, indifference, etc., can be summarized by oneself.")
    # AI feedback
    ai_comment: str = Field(description="Provide a brief response based on the user's spending habits and mood. If it's reckless spending, offer humorous commentary; if it's necessary spending, offer affirmation; if it's a bad mood, offer comfort.")

"""
2, handle function
"""
def smart_handler(user_input):
    # JSONSchema: convert to standard JSONSchema
    schema_str = json.dumps(AccountItem.model_json_schema(), ensure_ascii=False)

    system_prompt = f"""
    You are a helpful assistant who not only keeps accurate records but also understands psychology.
    Please analyze the user's input, extract key information, and provide emotional feedback.
    
    【Important Rules】
    1. Automatically infer categories based on common sense.
    2. Strictly adhere to the following JSON Schema format when outputting JSON data; do not include markdown:
    {schema_str}
    """

    try:
        response = client.chat.completions.create(
            model="your_model", 
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            # response_format: The output format is restricted to JSON.
            response_format={"type": "json_object"} 
        )

        json_str = response.choices[0].message.content
        data = json.loads(json_str)
        item = AccountItem(**data) # !! if the retured data does not conform to the designed JSONSchema format, it will throw an error, thereby blocking dirty data, ect.
        return item
        
    except Exception as e:
        print(f"\n❌ Parsing failed: {e}")
        return None




