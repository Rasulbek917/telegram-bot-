import sys
import os

# Add the 'restaurant_bot' directory to the Python path
# so that python can find the 'app' module
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
bot_dir = os.path.join(parent_dir, 'restaurant_bot')
sys.path.append(bot_dir)

from app import create_app

app = create_app()

# This exposes the Flask 'app' object to Vercel's serverless environment
