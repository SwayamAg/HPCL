from backend.llm_client import call_llm

SYSTEM = "Say OK only."
USER = "Ping"

print(call_llm(SYSTEM, USER))

# from dotenv import load_dotenv
# from pathlib import Path
# import os

# load_dotenv(Path(__file__).resolve().parents[2] / ".env")

# print("ENDPOINT =", os.getenv("AZURE_OPENAI_ENDPOINT"))
# print("DEPLOYMENT =", os.getenv("AZURE_OPENAI_DEPLOYMENT"))
# print("API VERSION =", os.getenv("AZURE_OPENAI_API_VERSION"))

