# config.py
"""Configuration settings for DCSP application"""

# Application settings
APP_TITLE = "DCSP - Decentralized Credit Score Protocol"
APP_ICON = "💳"

# Credit score parameters
SCORE_WEIGHTS = {
    "transactions": 0.3,
    "staking": 0.4,
    "loan_repayment": 0.3
}

SCORE_RANGES = {
    "excellent": (750, 850),
    "good": (650, 749),
    "fair": (550, 649),
    "poor": (300, 549)
}

# Risk assessment thresholds
RISK_THRESHOLDS = {
    "low": 750,
    "medium": 650,
    "high": 550
}

# Lending rates based on score
LENDING_RATES = {
    "excellent": 3.5,
    "good": 5.2,
    "fair": 8.1,
    "poor": 12.5
}

# UI Color scheme
COLORS = {
    "primary": "#667eea",
    "secondary": "#764ba2",
    "success": "#00C851",
    "warning": "#ffbb33",
    "danger": "#ff4444",
    "info": "#33b5e5"
}

# Chart color palettes
CHART_COLORS = ['#667eea', '#764ba2', '#f093fb', '#4facfe', '#00f2fe']
