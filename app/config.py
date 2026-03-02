
import os
# from openai import OpenAI
from google import genai
import stripe

# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY")
# STRIPE_PRICE_ID = os.getenv("STRIPE_PRICE_ID")
GEMINI_API_KEY = "AIzaSyBNQV0QlXG1XWf0W1B7YmcGe-_jFfCFJKg"
# OPENAI_API_KEY = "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"
STRIPE_SECRET_KEY = "sk_test_51N8n9sHh7qj2mL1Xo5u3Zt0aQyK7vVh6z5g9s8f7e6d5c4b3a2n1m0l9k8j7i6h5g4f3e2d1c0b9a8s7d6f5g4h3j2k1l0m9n8o7p6q5r4s3t2u1v0w9x8y7z6A"
STRIPE_PRICE_ID = "price_1T11EiFJgKrA3W67YDlU9hdj"
# client = OpenAI(api_key=OPENAI_API_KEY)
client = genai.Client(api_key=GEMINI_API_KEY)

stripe.api_key = STRIPE_SECRET_KEY