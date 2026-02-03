"""
Telegram Bot Module
Handles sending formatted trading signals to Telegram

This module formats and sends trading analysis results to the user's
Telegram chat for real-time notifications.
"""

import requests
import json
from config import TELEGRAM_TOKEN, CHAT_ID


def send_telegram_message(message):
    """
    Send a message to Telegram chat
    
    Args:
        message (str): Message to send
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Telegram Bot API URL
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        
        # Prepare the request payload
        payload = {
            "chat_id": CHAT_ID,
            "text": message,
            "parse_mode": "Markdown",  # Allow basic formatting
            "disable_web_page_preview": True  # Disable link previews
        }
        
        # Send the request
        response = requests.post(url, json=payload, timeout=10)
        
        # Check if request was successful
        if response.status_code == 200:
            print("✅ Telegram message sent successfully")
            return True
        else:
            print(f"❌ Failed to send Telegram message: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error sending Telegram message: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error sending Telegram message: {e}")
        return False


def format_trade_signal(trade_data):
    """
    Format trade analysis data into a readable Telegram message
    
    Args:
        trade_data (dict): Trade analysis results from logic.py
            Expected fields:
            - symbol: Trading pair
            - bias: Market bias
            - score: Analysis score
            - signal: Trading signal
            - explanation: Detailed reasoning
            - session: Trading session
            - timeframe: Chart timeframe
            - price: Current price
    
    Returns:
        str: Formatted message for Telegram
    """
    
    # Create header with emoji based on signal type
    if trade_data.get("signal") == "HIGH PROBABILITY TRADE":
        header = "🚀 *HIGH PROBABILITY SETUP*"
    elif trade_data.get("signal") == "WAIT":
        header = "⏳ *WATCHING MARKET*"
    else:
        header = "❌ *NO TRADE SIGNAL*"
    
    # Build the message
    message = f"""
📊 *SMC AI Trading Assistant*
{header}

🔹 *Symbol*: {trade_data.get('symbol', 'N/A')}
🔹 *Bias*: {trade_data.get('bias', 'N/A')}
🔹 *Score*: {trade_data.get('score', 0)}/9
🔹 *Signal*: {trade_data.get('signal', 'N/A')}
🔹 *Session*: {trade_data.get('session', 'N/A')}
🔹 *Timeframe*: {trade_data.get('timeframe', 'N/A')}
🔹 *Price*: {trade_data.get('price', 'N/A')}

*Analysis:*
{trade_data.get('explanation', 'No explanation available')}
---
🤖 *SMC + ICT AI Trading Bot*
"""
    
    return message


def send_trade_signal(trade_data):
    """
    Send a formatted trade signal to Telegram
    
    Args:
        trade_data (dict): Trade analysis results
    
    Returns:
        bool: True if successful, False otherwise
    """
    # Format the message
    formatted_message = format_trade_signal(trade_data)
    
    # Send to Telegram
    return send_telegram_message(formatted_message)


def test_telegram_connection():
    """
    Test the Telegram bot connection
    
    Returns:
        bool: True if connection works, False otherwise
    """
    test_message = """
🧪 *Test Message*

SMC AI Trading Assistant is online and ready! 🚀

Bot Status: ✅ Connected
Message Format: ✅ Working
Ready to receive TradingView alerts!
"""
    
    return send_telegram_message(test_message)


def get_bot_info():
    """
    Get bot information from Telegram API
    
    Returns:
        dict: Bot information or None if failed
    """
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/getMe"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("ok"):
                return data.get("result")
        
        return None
        
    except Exception as e:
        print(f"Error getting bot info: {e}")
        return None


# Test function for development
def test_telegram_bot():
    """
    Test the Telegram bot functionality
    """
    print("Testing Telegram bot...")
    
    # Test bot info
    bot_info = get_bot_info()
    if bot_info:
        print(f"✅ Bot connected: @{bot_info.get('username')}")
    else:
        print("❌ Failed to connect to bot")
        return False
    
    # Test message sending
    sample_trade = {
        "symbol": "EURUSD",
        "bias": "BULLISH",
        "score": 8,
        "signal": "HIGH PROBABILITY TRADE",
        "session": "London",
        "timeframe": "15m",
        "price": 1.0845,
        "explanation": "Bias: Bullish\nScore: 8\nSignal: HIGH PROBABILITY TRADE\n\nReason:\n✔ Market structure bias: Bullish\n✔ Liquidity sweep detected\n✔ Market structure shift (MSS) confirmation\n✔ London session active\n"
    }
    
    return send_trade_signal(sample_trade)


if __name__ == "__main__":
    # Run test when executed directly
    test_telegram_bot()
