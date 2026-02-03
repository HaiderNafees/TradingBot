"""
Configuration Module
Stores bot settings and API credentials

IMPORTANT: Replace the placeholder values with your actual Telegram bot details
"""

# Telegram Bot Configuration
TELEGRAM_TOKEN = "YOUR_BOT_TOKEN_HERE"  # Get from @BotFather on Telegram
CHAT_ID = "YOUR_CHAT_ID_HERE"  # Get from @userinfobot on Telegram

# Flask Server Configuration
FLASK_HOST = "0.0.0.0"  # Listen on all network interfaces
FLASK_PORT = 5000  # Port for the webhook server
FLASK_DEBUG = False  # Set to True for development, False for production

# Trading Configuration
VALID_SESSIONS = ["London", "New York"]  # Allowed trading sessions
MIN_SCORE_THRESHOLD = 5  # Minimum score to consider a trade
HIGH_PROBABILITY_THRESHOLD = 7  # Score threshold for high probability trades

# Logging Configuration
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR
LOG_FILE = "trading_bot.log"  # Log file name
