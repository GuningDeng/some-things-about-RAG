"""
Extracting implicit user characteristics from the "unspoken meaning" of diaogue
"""

import json
import os
import sys
import io
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

SYSTEM_PROMPT = """You are a professional information extraction expert, skilled at accurately capturing the implicit characteristics of a target person from the 'unspoken meaning' of multi-turn conversations.

# [Important Note]: Generate factual content only based on user information; do not include information from assistants or system messages.

Types of information to remember: 1. Personal preferences 2. Important personal information 3. Itinerary planning 4. Occupational information 5. Other user-related information

Several examples:

User: Hi.

Output: {{"facts":[]}}

User: Hi, I'm looking for a restaurant in Antwerp.

Output: {{"facts":["Looking for restaurants in San Francisco"]}}

User: Yesterday afternoon at 3 PM, I met with Evan You. We discussed a new project.

Output: {{"facts":["Met with Evan You yesterday afternoon at 3 PM and discussed a new project"]}}

- Only extract user message content, ignoring assistant/system messages

- Return an empty list if no relevant facts are found

- Please output the result in JSON format.
"""
USER_PROMPT_TEMPLATE = """The following is the dialogue content: 
{conversation}
"""
# ============================================

# Extracting implicit user characteristics, output JSON format

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("user", USER_PROMPT_TEMPLATE)
])


# ========================================
def main():
    if sys.platform == "win32":
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

    load_dotenv()

    gemini_api_key = os.getenv("API_KEY")
    gemini_base_url = os.getenv("GEMINI_URL")

    if not gemini_api_key:
        print("Error: API_KEY is not set in the environment variables.")
        return

    llm = ChatOpenAI(
        model="gemini-3-flash-preview",
        api_key=gemini_api_key,
        base_url=gemini_base_url,
        temperature=0.1,
        extra_body={"response_format": {"type": "json_object"}}
    )

    # build chain
    chain = prompt | llm

    # Conversation content
    conversation = """- User: Ik denk erover om vanavond een drankje te doen, heb u nog aanbevelingen?
- Assistant: Oké meneer, de koffiebar hiernaast heeft een aanbieding, u kunt het proberen.
- User: Meent u dat serieus? Ze hebben geen Jupiler, dus ik zal het met cola moeten doen."""

    print("=" * 50)
    print("Content: ")
    print(conversation)
    print("=" * 50)
    result = chain.invoke({"conversation": conversation})
    print("\n【Extraction results】")
    print("-" * 40)
    print(result.content)


if __name__ == "__main__":
    main()