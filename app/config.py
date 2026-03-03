
import os
# from openai import OpenAI
from google import genai
import stripe

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY")
STRIPE_PRICE_ID = os.getenv("STRIPE_PRICE_ID")

# client = OpenAI(api_key=OPENAI_API_KEY)
client = genai.Client(api_key=GEMINI_API_KEY)

stripe.api_key = STRIPE_SECRET_KEY

#remove hardcoded keys