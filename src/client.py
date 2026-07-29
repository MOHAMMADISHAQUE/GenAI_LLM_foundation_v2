from dotenv import load_dotenv
from anthropic import Anthropic

import os

load_dotenv()

def get_client():
    return Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

