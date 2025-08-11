# model_training.py
import numpy as np
from datetime import datetime

def calculate_credit_score(tx_count, staking_amount, repayment_rate):
    """
    Enhanced weighted credit score formula
    - Transactions: 30%
    - Staking Amount: 40%
    - Loan Repayment Rate: 30%
    """
    # Normalize transaction count (log scale for better distribution)
    tx_score = min(np.log10(max(tx_count, 1)) * 100, 300)
    
    # Staking score with diminishing returns
    staking_score = min(np.sqrt(staking_amount) * 10, 400)
    
    # Repayment score (linear)
    repayment_score = repayment_rate * 300
    
    # Weighted final score
    score = (tx_score * 0.3) + (staking_score * 0.4) + (repayment_score * 0.3)
    
    # Add base score of 300 and cap at 850
    final_score = round(min(300 + score, 850), 1)
    return final_score

def get_score_breakdown(user_data):
    """
    Get detailed breakdown of score components
    """
    tx_count = user_data['transactions']
    staking_amount = user_data['staking']
    repayment_rate = user_data['loan_repayment_rate']
    
    # Calculate individual component scores
    tx_score = min(np.log10(max(tx_count, 1)) * 100, 300) * 0.3
    staking_score = min(np.sqrt(staking_amount) * 10, 400) * 0.4
    repayment_score = repayment_rate * 300 * 0.3
    
    return {
        'transaction_score': round(tx_score, 1),
        'staking_score': round(staking_score, 1),
        'repayment_score': round(repayment_score, 1),
        'total_score': round(tx_score + staking_score + repayment_score + 300, 1)
    }

def get_risk_assessment(score):
    """
    Determine risk level based on credit score
    """
    if score >= 750:
        return "Low Risk"
    elif score >= 650:
        return "Medium Risk"
    elif score >= 550:
        return "High Risk"
    else:
        return "Very High Risk"

def get_credit_recommendations(user_data, score):
    """
    Generate personalized recommendations based on user data
    """
    recommendations = []
    
    if user_data['transactions'] < 100:
        recommendations.append("Increase transaction frequency to build credit history")
    
    if user_data['staking'] < 1000:
        recommendations.append("Consider staking more tokens to improve creditworthiness")
    
    if user_data['loan_repayment_rate'] < 0.8:
        recommendations.append("Focus on improving loan repayment consistency")
    
    if score >= 750:
        recommendations.append("Excellent credit profile! You qualify for premium DeFi rates")
    
    return recommendations

def calculate_lending_rate(score):
    """
    Calculate suggested lending rate based on credit score
    """
    if score >= 750:
        return 3.5  # Low risk, low rate
    elif score >= 650:
        return 5.2
    elif score >= 550:
        return 8.1
    else:
        return 12.5  # High risk, high rate
