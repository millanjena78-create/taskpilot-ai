from langchain_groq import ChatGroq
from config import settings

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=settings.groq_api_key
)