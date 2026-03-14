import fitz
import anthropic
from dotenv import load_dotenv
import os


load_dotenv()

client = anthropic.Anthropic()

def extracttextfrompdf(pdf_path):

    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return text

def simplifytext(raw_text):
    message = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=4096,
        messages=[
            {
                "role": "user",
                "content": f"""You are turning a dense textbook or book into an engaging, easy-to-listen audiobook. 
:

{raw_text}

"""
            }
        ]
    )
    return message.content[0].text