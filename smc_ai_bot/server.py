"""
Flask Webhook Server
Receives TradingView alerts and processes them through the SMC AI system

This server acts as the bridge between TradingView alerts and the trading
decision engine, handling incoming data and coordinating the response flow.
"""

from flask import Flask, request, jsonify
import json
import logging
from datetime import datetime

# Import our custom modules
from logic import analyze_market
from journal import save_trade, load_trades
from telegram_bot import send_trade_signal
from config import FLASK_HOST, FLASK_PORT, FLASK_DEBUG

# Initialize Flask app
app = Flask(__name__)

# Configure logging with UTF-8 encoding to handle emojis
import sys
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('trading_bot.log', encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


@app.route('/webhook', methods=['POST'])
def webhook():
    """
    Main webhook endpoint for TradingView alerts
    
    Expected JSON payload:
    {
        "symbol": "EURUSD",
        "timeframe": "15m",
        "price": 1.0845,
        "last_high": 1.0860,
        "last_low": 1.0820,
        "previous_high": 1.0870,
        "previous_low": 1.0815,
        "session": "London"
    }
    """
    try:
        # Log incoming request
        logger.info("🔔 Received TradingView webhook")
        
        # Get JSON data from request
        if not request.is_json:
            logger.error("❌ Request is not JSON")
            return jsonify({"error": "Request must be JSON"}), 400
        
        data = request.get_json()
        logger.info(f"📊 Received data: {json.dumps(data, indent=2)}")
        
        # Validate required fields
        required_fields = ['symbol', 'timeframe', 'price', 'last_high', 'last_low', 
                          'previous_high', 'previous_low', 'session']
        
        missing_fields = [field for field in required_fields if field not in data]
        if missing_fields:
            logger.error(f"❌ Missing required fields: {missing_fields}")
            return jsonify({
                "error": f"Missing required fields: {missing_fields}"
            }), 400
        
        # Step 1: Analyze market data using SMC + ICT rules
        logger.info("🧠 Analyzing market data...")
        analysis_result = analyze_market(data)
        logger.info(f"📈 Analysis result: {analysis_result['signal']} (Score: {analysis_result['score']})")
        
        # Step 2: Save trade to journal
        logger.info("💾 Saving trade to journal...")
        save_success = save_trade(analysis_result)
        if save_success:
            logger.info("✅ Trade saved successfully")
        else:
            logger.warning("⚠️ Failed to save trade")
        
        # Step 3: Send signal to Telegram
        logger.info("📱 Sending signal to Telegram...")
        telegram_success = send_trade_signal(analysis_result)
        if telegram_success:
            logger.info("✅ Telegram notification sent")
        else:
            logger.warning("⚠️ Failed to send Telegram notification")
        
        # Prepare response
        response_data = {
            "status": "Signal processed",
            "timestamp": datetime.now().isoformat(),
            "signal": analysis_result["signal"],
            "score": analysis_result["score"],
            "bias": analysis_result["bias"],
            "symbol": analysis_result["symbol"],
            "journal_saved": save_success,
            "telegram_sent": telegram_success
        }
        
        logger.info("✅ Webhook processed successfully")
        return jsonify(response_data), 200
        
    except Exception as e:
        logger.error(f"❌ Error processing webhook: {str(e)}")
        return jsonify({
            "error": "Internal server error",
            "message": str(e)
        }), 500


@app.route('/latest', methods=['GET'])
def get_latest_trade():
    """
    API endpoint for frontend dashboard
    Returns the most recent trade analysis for real-time display
    
    Returns:
        JSON: Latest trade data or status message
    """
    try:
        # Load all trades from journal
        trades = load_trades()
        
        # Check if any trades exist
        if not trades:
            return jsonify({"status": "No trades yet"}), 200
        
        # Sort by timestamp to get the latest
        trades.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
        latest_trade = trades[0]
        
        # Format the response for frontend
        response_data = {
            "symbol": latest_trade.get("symbol", "N/A"),
            "bias": latest_trade.get("bias", "NEUTRAL"),
            "score": latest_trade.get("score", 0),
            "signal": latest_trade.get("signal", "NO TRADE"),
            "time": latest_trade.get("timestamp", ""),
            "session": latest_trade.get("session", "Unknown"),
            "timeframe": latest_trade.get("timeframe", "Unknown"),
            "price": latest_trade.get("price", 0)
        }
        
        logger.info(f"📊 Latest trade requested: {response_data['symbol']} - {response_data['signal']}")
        return jsonify(response_data), 200
        
    except Exception as e:
        logger.error(f"❌ Error fetching latest trade: {str(e)}")
        return jsonify({
            "error": "Failed to fetch latest trade",
            "message": str(e)
        }), 500


@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint for monitoring
    """
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "SMC AI Trading Bot"
    }), 200


@app.route('/test', methods=['POST'])
def test_endpoint():
    """
    Test endpoint for development and debugging
    """
    try:
        # Sample test data
        test_data = {
            "symbol": "EURUSD",
            "timeframe": "15m",
            "price": 1.0845,
            "last_high": 1.0860,
            "last_low": 1.0820,
            "previous_high": 1.0870,
            "previous_low": 1.0815,
            "session": "London"
        }
        
        logger.info("🧪 Running test analysis...")
        
        # Process test data through the same pipeline
        analysis_result = analyze_market(test_data)
        save_success = save_trade(analysis_result)
        telegram_success = send_trade_signal(analysis_result)
        
        return jsonify({
            "status": "Test completed",
            "test_data": test_data,
            "analysis": analysis_result,
            "journal_saved": save_success,
            "telegram_sent": telegram_success
        }), 200
        
    except Exception as e:
        logger.error(f"❌ Error in test endpoint: {str(e)}")
        return jsonify({
            "error": "Test failed",
            "message": str(e)
        }), 500


@app.route('/', methods=['GET'])
def index():
    """
    Root endpoint with basic information
    """
    return jsonify({
        "service": "SMC AI Trading Bot",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "webhook": "/webhook (POST)",
            "latest": "/latest (GET)",
            "health": "/health (GET)",
            "test": "/test (POST)"
        }
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"❌ Internal server error: {str(error)}")
    return jsonify({"error": "Internal server error"}), 500


def start_server():
    """
    Start the Flask server
    """
    logger.info(f"🚀 Starting SMC AI Trading Bot server on {FLASK_HOST}:{FLASK_PORT}")
    logger.info("📡 Webhook endpoint ready: /webhook")
    logger.info("📊 Latest trade endpoint ready: /latest")
    logger.info("🏥 Health check endpoint: /health")
    logger.info("🧪 Test endpoint: /test")
    
    app.run(
        host=FLASK_HOST,
        port=FLASK_PORT,
        debug=FLASK_DEBUG
    )


if __name__ == '__main__':
    start_server()
