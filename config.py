from dotenv import load_dotenv
from openai import OpenAI
import os

# Load environment variables
load_dotenv()

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

DEFAULT_MODEL = "openai/gpt-oss-120b"

# Groq Endpoint
BASE_URL = "https://api.groq.com/openai/v1"

# Client
client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url=BASE_URL
)