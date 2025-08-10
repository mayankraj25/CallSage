from langchain_community.chat_models import ChatOllama
from langchain.prompts import PromptTemplate

qa_prompt = PromptTemplate.from_template("""
You are a QA auditor for customer support calls.
Rate the call on:
- Did agent greet the user?
- Was the user's problem understood?
- Was a resolution or follow-up offered?
- And any other relevant factors.

Call:
{text}

Give a QA score from 1 to 10 and justify it.
""")

def score_call(text):
    chat=ChatOllama(model="llama3",temperature=0.3)
    response=chat.invoke(qa_prompt.format(text=text))
    return response.content.strip()