from langchain_community.chat_models import ChatOllama
from langchain.prompts import PromptTemplate

sentiment_prompt = PromptTemplate.from_template("""
You are a sentiment analyst.
Given this call excerpt:

{text}

Return the overall sentiment (positive, negative, neutral) and one-line explanation.
""")
def analyze_sentiment(text):
    chat=ChatOllama(model="llama3",temperature=0.3)
    response=chat.invoke(sentiment_prompt.format(text=text))
    return response.content.strip()