# 🧠 SMC + ICT AI Trading Assistant

A rule-based trading decision engine that analyzes market data using Smart Money Concepts (SMC) and ICT principles.

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Telegram Bot
Edit `config.py` and add your Telegram bot details:
```python
TELEGRAM_TOKEN = "YOUR_BOT_TOKEN_HERE"  # Get from @BotFather
CHAT_ID = "YOUR_CHAT_ID_HERE"  # Get from @userinfobot
```

### 3. Start the Server
```bash
python server.py
```

The server will start on `http://localhost:5000`

## 📡 Webhook Setup

### TradingView Alert Configuration
Set up TradingView to send alerts to your webhook:

**Webhook URL:** `http://your-server-ip:5000/webhook`

**Alert Message Format:**
```json
{
  "symbol": "{{ticker}}",
  "timeframe": "{{interval}}",
  "price": "{{close}}",
  "last_high": "{{high}}",
  "last_low": "{{low}}",
  "previous_high": "{{high[1]}}",
  "previous_low": "{{low[1]}}",
  "session": "London"
}
```

## 🧠 How It Works

```
TradingView Alert → Flask Server → SMC Analysis → Telegram Alert → Trade Journal
```

### Analysis Process
1. **Market Structure Bias** - Determines bullish/bearish/neutral bias
2. **Liquidity Sweep Detection** - Identifies price sweeps of previous highs/lows
3. **MSS Confirmation** - Validates market structure shifts
4. **Session Filtering** - Only processes London/New York sessions
5. **Scoring System** - Calculates setup quality (0-9 points)
6. **Signal Generation** - HIGH PROBABILITY, WAIT, or NO TRADE

## 📊 Scoring System

| Condition | Points |
|-----------|--------|
| Bias present | 2 |
| Liquidity sweep | 2 |
| MSS confirmation | 2 |
| Valid session | 1 |

**Score Interpretation:**
- **7-9 points**: HIGH PROBABILITY TRADE
- **5-6 points**: WAIT
- **<5 points**: NO TRADE

## 📁 Project Structure

```
smc_ai_bot/
├── server.py          # Flask webhook server
├── logic.py           # SMC decision engine
├── journal.py         # Trade history management
├── telegram_bot.py    # Telegram notifications
├── config.py          # Configuration settings
├── requirements.txt   # Python dependencies
├── README.md          # This file
└── data/
    └── trades.json    # Trade journal storage
```

## 🧪 Testing

### Test the Server
```bash
curl -X POST http://localhost:5000/test
```

### Test Telegram Connection
```python
from telegram_bot import test_telegram_connection
test_telegram_connection()
```

### Health Check
```bash
curl http://localhost:5000/health
```

## 📱 Telegram Message Format

```
📊 SMC AI Trading Assistant
🚀 HIGH PROBABILITY SETUP

🔹 Symbol: EURUSD
🔹 Bias: BULLISH
🔹 Score: 8/9
🔹 Signal: HIGH PROBABILITY TRADE
🔹 Session: London
🔹 Timeframe: 15m
🔹 Price: 1.0845

Analysis:
Bias: Bullish
Score: 8
Signal: HIGH PROBABILITY TRADE

Reason:
✔ Market structure bias: Bullish
✔ Liquidity sweep detected
✔ Market structure shift (MSS) confirmation
✔ London session active
---
🤖 SMC + ICT AI Trading Bot
```

## 🔧 Configuration

Edit `config.py` to customize:
- Telegram bot settings
- Server host/port
- Trading sessions
- Score thresholds
- Logging preferences

## 📈 Future Enhancements

- **Performance Analytics**: Win/loss rate tracking
- **Dynamic Scoring**: ML-based rule weight adjustment
- **Risk Management**: Position sizing and stop-loss calculations
- **Multi-Timeframe Analysis**: Higher timeframe confirmation
- **Backtesting**: Historical strategy validation

## 🛡️ Security Notes

- Keep your Telegram bot token secure
- Use HTTPS in production (consider ngrok for testing)
- Validate incoming webhook data
- Monitor logs for unusual activity

## 📞 Support

This is a rule-based system, not financial advice. Always validate signals before trading.

---

**Built with ❤️ using Python, Flask, and SMC + ICT principles**
