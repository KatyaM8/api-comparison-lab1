import os
from dotenv import load_dotenv


load_dotenv()

YANDEX_API_KEY: str = os.getenv("YANDEX_API_KEY","")
YANDEX_URL: str = os.getenv("YANDEX_URL","")
FOLDER_ID: str = os.getenv("FOLDER_ID", "")


MYMEMORY_KEY: str = os.getenv("MYMEMORY_KEY", "")
MYMEMORY_URL: str = os.getenv("MYMEMORY_URL", "")