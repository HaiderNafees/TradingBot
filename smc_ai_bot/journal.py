"""
Trade Journal Module
Handles storage and retrieval of trade history

This module manages the persistence of trade data for:
- Performance tracking
- Historical analysis
- Future learning system optimization
"""

import json
import os
from datetime import datetime


def ensure_data_directory():
    """
    Ensure the data directory exists for storing trade files
    """
    data_dir = os.path.join(os.path.dirname(__file__), 'data')
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
    return data_dir


def get_journal_file_path():
    """
    Get the full path to the trades journal file
    
    Returns:
        str: Path to trades.json file
    """
    data_dir = ensure_data_directory()
    return os.path.join(data_dir, 'trades.json')


def save_trade(trade_data):
    """
    Save a trade to the journal
    
    Args:
        trade_data (dict): Trade information to save
            Expected fields:
            - symbol: Trading pair
            - bias: Market bias (BULLISH/BEARISH/NEUTRAL)
            - score: Analysis score
            - signal: Trading signal
            - session: Trading session
            - timeframe: Chart timeframe
            - price: Entry price
            - explanation: Trade reasoning
    """
    try:
        # Load existing trades
        trades = load_trades()
        
        # Add timestamp and prepare trade record
        trade_record = {
            "timestamp": datetime.now().isoformat(),
            "symbol": trade_data.get("symbol", "UNKNOWN"),
            "bias": trade_data.get("bias", "NEUTRAL"),
            "score": trade_data.get("score", 0),
            "signal": trade_data.get("signal", "NO TRADE"),
            "session": trade_data.get("session", "Unknown"),
            "timeframe": trade_data.get("timeframe", "Unknown"),
            "price": trade_data.get("price", 0),
            "explanation": trade_data.get("explanation", "")
        }
        
        # Add new trade to the list
        trades.append(trade_record)
        
        # Save back to file
        journal_path = get_journal_file_path()
        with open(journal_path, 'w') as f:
            json.dump(trades, f, indent=2)
        
        print(f"Trade saved: {trade_record['symbol']} - {trade_record['signal']}")
        return True
        
    except Exception as e:
        print(f"Error saving trade: {e}")
        return False


def load_trades():
    """
    Load all trades from the journal
    
    Returns:
        list: List of trade records
    """
    try:
        journal_path = get_journal_file_path()
        
        # If file doesn't exist, return empty list
        if not os.path.exists(journal_path):
            return []
        
        with open(journal_path, 'r') as f:
            trades = json.load(f)
        
        return trades
        
    except Exception as e:
        print(f"Error loading trades: {e}")
        return []


def get_recent_trades(limit=10):
    """
    Get the most recent trades
    
    Args:
        limit (int): Maximum number of trades to return
    
    Returns:
        list: Recent trades (newest first)
    """
    trades = load_trades()
    
    # Sort by timestamp (newest first) and limit
    trades.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
    return trades[:limit]


def get_trades_by_symbol(symbol):
    """
    Get all trades for a specific symbol
    
    Args:
        symbol (str): Trading symbol to filter by
    
    Returns:
        list: Trades for the specified symbol
    """
    trades = load_trades()
    return [trade for trade in trades if trade.get('symbol') == symbol]


def get_performance_stats():
    """
    Calculate basic performance statistics
    
    Returns:
        dict: Performance metrics
    """
    trades = load_trades()
    
    if not trades:
        return {
            "total_trades": 0,
            "high_probability_trades": 0,
            "wait_signals": 0,
            "no_trade_signals": 0,
            "average_score": 0
        }
    
    high_prob = len([t for t in trades if t.get('signal') == 'HIGH PROBABILITY TRADE'])
    wait_signals = len([t for t in trades if t.get('signal') == 'WAIT'])
    no_trade = len([t for t in trades if t.get('signal') == 'NO TRADE'])
    
    scores = [t.get('score', 0) for t in trades]
    avg_score = sum(scores) / len(scores) if scores else 0
    
    return {
        "total_trades": len(trades),
        "high_probability_trades": high_prob,
        "wait_signals": wait_signals,
        "no_trade_signals": no_trade,
        "average_score": round(avg_score, 2)
    }


def clear_journal():
    """
    Clear all trades from the journal (use with caution)
    """
    try:
        journal_path = get_journal_file_path()
        with open(journal_path, 'w') as f:
            json.dump([], f)
        print("Trade journal cleared successfully")
        return True
    except Exception as e:
        print(f"Error clearing journal: {e}")
        return False


def backup_journal():
    """
    Create a backup of the current journal
    
    Returns:
        str: Path to backup file
    """
    try:
        trades = load_trades()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"trades_backup_{timestamp}.json"
        
        data_dir = ensure_data_directory()
        backup_path = os.path.join(data_dir, backup_filename)
        
        with open(backup_path, 'w') as f:
            json.dump(trades, f, indent=2)
        
        print(f"Journal backed up to: {backup_path}")
        return backup_path
        
    except Exception as e:
        print(f"Error creating backup: {e}")
        return None


# Test function for development
def test_journal():
    """
    Test the journal functionality with sample data
    """
    print("Testing trade journal...")
    
    # Sample trade data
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
    
    # Save test trade
    save_trade(sample_trade)
    
    # Load and display trades
    trades = load_trades()
    print(f"Total trades in journal: {len(trades)}")
    
    # Display performance stats
    stats = get_performance_stats()
    print("Performance Stats:", stats)
    
    return True


if __name__ == "__main__":
    # Run test when executed directly
    test_journal()
