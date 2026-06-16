import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INCOMING_DIR = os.path.join(BASE_DIR, "incoming_docs")
IN_PROCESS_DIR = os.path.join(BASE_DIR, "in_process")
PROCESSED_DIR = os.path.join(BASE_DIR, "processed_docs")
LOG_DIR = os.path.join(BASE_DIR, "logs")

COPILOT_API_KEY = os.getenv("COPILOT_API_KEY")
