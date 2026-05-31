from dotenv import load_dotenv
import os
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"))
response = llm.invoke("Say: Agent system online.")
print(response.content)