from dotenv import load_dotenv
from openai import OpenAI
import os

# Load environment variables
load_dotenv()

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Models
DEFAULT_MODEL = "llama-3.3-70b-versatile"

# Groq Endpoint
BASE_URL = "https://api.groq.com/openai/v1"

# Client
client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url=BASE_URL
)