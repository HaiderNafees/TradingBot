"""
SMC + ICT Decision Engine
Core brain of the AI Trading Assistant

This module implements rule-based Smart Money Concepts (SMC) and 
ICT (Inner Circle Trader) trading logic to analyze market data
and generate high-probability trade signals.
"""

def analyze_market(data):
    """
    Analyze market data using SMC + ICT rules
    
    Args:
        data (dict): Market data from TradingView alert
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
    
    Returns:
        dict: Analysis results with bias, score, signal, and explanation
    """
    
    # 1️⃣ Market Structure Bias
    if data["price"] > data["last_high"]:
        bias = "BULLISH"
    elif data["price"] < data["last_low"]:
        bias = "BEARISH"
    else:
        bias = "NEUTRAL"
    
    # 2️⃣ Liquidity Sweep Detection
    bullish_sweep = data["price"] < data["previous_low"]
    bearish_sweep = data["price"] > data["previous_high"]
    
    # 3️⃣ Market Structure Shift (MSS) Confirmation
    bullish_mss = bias == "BULLISH"
    bearish_mss = bias == "BEARISH"
    
    # 4️⃣ Session Filter - Only allow London and New York
    valid_sessions = ["London", "New York"]
    session_valid = data["session"] in valid_sessions
    
    # 5️⃣ Scoring System
    score = 0
    
    # Bias present (2 points)
    if bias != "NEUTRAL":
        score += 2
    
    # Liquidity sweep (2 points)
    if (bias == "BULLISH" and bullish_sweep) or (bias == "BEARISH" and bearish_sweep):
        score += 2
    
    # MSS confirmation (2 points)
    if (bias == "BULLISH" and bullish_mss) or (bias == "BEARISH" and bearish_mss):
        score += 2
    
    # Session valid (1 point)
    if session_valid:
        score += 1
    
    # 6️⃣ Decision Logic
    if score >= 7:
        signal = "HIGH PROBABILITY TRADE"
    elif score >= 5:
        signal = "WAIT"
    else:
        signal = "NO TRADE"
    
    # 7️⃣ Explanation Generator
    explanation = generate_explanation(
        bias, score, signal, 
        bullish_sweep, bearish_sweep,
        bullish_mss, bearish_mss,
        session_valid, data["session"]
    )
    
    return {
        "symbol": data["symbol"],
        "timeframe": data["timeframe"],
        "bias": bias,
        "score": score,
        "signal": signal,
        "explanation": explanation,
        "session": data["session"],
        "price": data["price"]
    }


def generate_explanation(bias, score, signal, 
                        bullish_sweep, bearish_sweep,
                        bullish_mss, bearish_mss,
                        session_valid, session):
    """
    Generate human-readable explanation for the trading decision
    
    Args:
        bias (str): Market bias (BULLISH/BEARISH/NEUTRAL)
        score (int): Total score
        signal (str): Trading signal
        bullish_sweep (bool): Bullish liquidity sweep detected
        bearish_sweep (bool): Bearish liquidity sweep detected
        bullish_mss (bool): Bullish MSS confirmation
        bearish_mss (bool): Bearish MSS confirmation
        session_valid (bool): Session is valid for trading
        session (str): Current trading session
    
    Returns:
        str: Formatted explanation text
    """
    
    explanation = f"Bias: {bias}\n"
    explanation += f"Score: {score}\n"
    explanation += f"Signal: {signal}\n\n"
    explanation += "Reason:\n"
    
    # Add reasons based on conditions met
    if bias != "NEUTRAL":
        explanation += f"✔ Market structure bias: {bias}\n"
    
    if (bias == "BULLISH" and bullish_sweep) or (bias == "BEARISH" and bearish_sweep):
        explanation += "✔ Liquidity sweep detected\n"
    
    if (bias == "BULLISH" and bullish_mss) or (bias == "BEARISH" and bearish_mss):
        explanation += "✔ Market structure shift (MSS) confirmation\n"
    
    if session_valid:
        explanation += f"✔ {session} session active\n"
    
    return explanation


def adjust_scoring_from_history():
    """
    Future feature: Adjust scoring weights based on historical performance
    
    This function will later analyze win/loss rates from the trade journal
    and dynamically adjust the scoring system weights to improve accuracy.
    
    Planned functionality:
    - Analyze historical trade performance
    - Identify which rules have higher success rates
    - Adjust point values for different conditions
    - Optimize entry/exit timing based on past results
    """
    # Placeholder for future machine learning enhancement
    pass


# Test function for development
def test_logic():
    """
    Test the decision engine with sample data
    """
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
    
    result = analyze_market(test_data)
    print("Test Result:")
    print(result)
    return result


if __name__ == "__main__":
    # Run test when executed directly
    test_logic()
