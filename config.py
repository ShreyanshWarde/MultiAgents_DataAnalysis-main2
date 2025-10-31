# config.py
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

llm_config = {
    "model": "gpt-4",
    "temperature": 0.7,
    "api_key": os.getenv("OPENAI_API_KEY"),
    "max_tokens": 2000
}
#============================================================================
'''
# FILE: config.py
# PURPOSE: Central configuration file for LLM (Large Language Model) settings
# WHY: Separating config from code makes it easy to change models/settings
#       without touching the main logic
# ============================================================================

import os  # Operating system interface - needed for environment variables
from dotenv import load_dotenv  # Loads variables from .env file into environment

# -----------------------------------------------------------------------------
# SECTION 1: Load Environment Variables
# -----------------------------------------------------------------------------
# WHY load_dotenv(): 
# - Reads .env file and loads API keys into os.environ
# - Keeps sensitive data (API keys) out of code
# - Security best practice - never hardcode API keys!
load_dotenv()

# -----------------------------------------------------------------------------
# SECTION 2: LLM Configuration Dictionary
# -----------------------------------------------------------------------------
# WHY dictionary format?
# - Python dicts are perfect for configuration (key-value pairs)
# - Easy to pass around to different agents
# - Can be easily modified or extended

llm_config = {
    # MODEL: Which AI model to use
    # WHY "gpt-4": Most capable OpenAI model (as of this code)
    # SYNTAX: String value - matches OpenAI's API model names
    "model": "gpt-4",
    
    # TEMPERATURE: Controls randomness (0.0 = deterministic, 1.0 = creative)
    # WHY 0.7: Good balance between consistency and creativity for analysis
    # SYNTAX: Float between 0 and 1
    "temperature": 0.7,
    
    # API_KEY: Authentication credential for OpenAI API
    # WHY os.getenv(): Retrieves from environment variables securely
    # SYNTAX: Returns None if key doesn't exist (safe fallback)
    "api_key": os.getenv("OPENAI_API_KEY"),
    
    # MAX_TOKENS: Maximum length of AI response
    # WHY 2000: Long enough for detailed analysis, not too expensive
    # SYNTAX: Integer - each token ≈ 4 characters in English
    "max_tokens": 2000
}
'''