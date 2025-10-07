import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    BOT_TOKEN = os.getenv('BOT_TOKEN', '7966325522:AAFSMMAAdWpxFpKt5UKKOWV3rsC4LffNuJ8')
    ADMIN_IDS = [123456789, 987654321]  # Замените на ID администраторов
    DATABASE_URL = 'nicotin_club.db'


    PRICES = {
        'standard': 150,
        'premium': 250,
        'vip': 350
    }

    LOYALTY_REWARDS = {
        'hourly_points': 10,
        'tournament_points': 50,
        'referral_points': 100,
        'content_points': 30
    }