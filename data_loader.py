# data_loader.py
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Enhanced mock data with more realistic wallet profiles
mock_data = {
    "0x123": {
        "transactions": 150, 
        "staking": 2000, 
        "loan_repayment_rate": 0.95,
        "wallet_age_days": 365,
        "defi_interactions": 25,
        "nft_holdings": 5
    },
    "0x456": {
        "transactions": 50, 
        "staking": 500, 
        "loan_repayment_rate": 0.60,
        "wallet_age_days": 180,
        "defi_interactions": 8,
        "nft_holdings": 2
    },
    "0x789": {
        "transactions": 300, 
        "staking": 10000, 
        "loan_repayment_rate": 1.0,
        "wallet_age_days": 730,
        "defi_interactions": 45,
        "nft_holdings": 12
    },
    "0xABC": {
        "transactions": 75, 
        "staking": 1200, 
        "loan_repayment_rate": 0.85,
        "wallet_age_days": 450,
        "defi_interactions": 15,
        "nft_holdings": 3
    },
    "0xDEF": {
        "transactions": 220, 
        "staking": 5500, 
        "loan_repayment_rate": 0.92,
        "wallet_age_days": 600,
        "defi_interactions": 35,
        "nft_holdings": 8
    }
}

def get_wallet_data(wallet_address):
    """Get wallet data for a specific address"""
    return mock_data.get(wallet_address, None)

def get_all_wallets():
    """Get all available wallet addresses"""
    return list(mock_data.keys())

def get_wallet_history(wallet_address):
    """Generate mock historical data for a wallet"""
    if wallet_address not in mock_data:
        return pd.DataFrame()
    
    # Generate 12 months of historical data
    end_date = datetime.now()
    dates = [end_date - timedelta(days=30*i) for i in range(12, 0, -1)]
    
    base_data = mock_data[wallet_address]
    base_score = calculate_base_score(base_data)
    
    # Add some realistic variance to historical scores
    scores = []
    for i, date in enumerate(dates):
        variance = random.uniform(-50, 50) * (1 - i/12)  # Less variance as we approach current
        score = max(300, min(850, base_score + variance))
        scores.append(round(score, 1))
    
    return pd.DataFrame({
        'date': dates,
        'score': scores,
        'transactions': [max(1, base_data['transactions'] + random.randint(-20, 20)) for _ in dates],
        'staking': [max(0, base_data['staking'] + random.randint(-500, 500)) for _ in dates]
    })

def calculate_base_score(data):
    """Calculate base score for historical data generation"""
    # Use the same enhanced formula as in model_training.py
    tx_score = min(np.log10(max(data['transactions'], 1)) * 100, 300)
    staking_score = min(np.sqrt(data['staking']) * 10, 400)
    repayment_score = data['loan_repayment_rate'] * 300
    
    score = (tx_score * 0.3) + (staking_score * 0.4) + (repayment_score * 0.3)
    return 300 + score
