import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(model="gpt-4o", openai_api_key=openai_api_key)

result = llm.invoke("What is the current time in India?")

print(result)

