from dotenv import load_dotenv
import os

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCSESS_TOKEN_TIME = int(os.getenv("ACCSESS_TOKEN_TIME", "30"))