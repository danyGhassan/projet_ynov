import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    APP_NAME = "Ynov Basket"
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", os.urandom(24).hex())

    API_BASE = "https://api.balldontlie.io/v1"
    BALLDONTLIE_API_KEY = os.getenv("BALLDONTLIE_API_KEY", "")
