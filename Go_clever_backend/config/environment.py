# config/environment.py

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Environment:

    # -------------------------------
    # Firebase Configuration
    # -------------------------------
    FIREBASE_PROJECT_ID = os.getenv("FIREBASE_PROJECT_ID")

    # -------------------------------
    # Amadeus API
    # -------------------------------
    AMADEUS_API_KEY = os.getenv("AMADEUS_API_KEY")
    AMADEUS_API_SECRET = os.getenv("AMADEUS_API_SECRET")

    # -------------------------------
    # RapidAPI
    # -------------------------------
    RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")

    # -------------------------------
    # Google Maps API
    # -------------------------------
    GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

    # -------------------------------
    # Razorpay Sandbox
    # -------------------------------
    RAZORPAY_KEY_ID = os.getenv("RAZORPAY_KEY_ID")
    RAZORPAY_KEY_SECRET = os.getenv("RAZORPAY_KEY_SECRET")

    # -------------------------------
    # Flask Secret
    # -------------------------------
    FLASK_SECRET_KEY = os.getenv("FLASK_SECRET_KEY")

    @staticmethod
    def validate():
        """
        Ensures all required environment variables are set.
        Raises error if any are missing.
        """
        required_vars = [
            Environment.FIREBASE_PROJECT_ID,
            Environment.AMADEUS_API_KEY,
            Environment.AMADEUS_API_SECRET,
            Environment.RAPIDAPI_KEY,
            Environment.GOOGLE_MAPS_API_KEY,
            Environment.RAZORPAY_KEY_ID,
            Environment.RAZORPAY_KEY_SECRET,
            Environment.FLASK_SECRET_KEY
        ]

        if not all(required_vars):
            raise EnvironmentError("❌ One or more environment variables are missing.")

        print("✅ All environment variables loaded successfully.")