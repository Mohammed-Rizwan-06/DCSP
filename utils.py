# utils.py
"""Utility functions for DCSP application"""

import streamlit as st
import re
from datetime import datetime

def validate_wallet_address(address):
    """
    Validate Ethereum wallet address format
    """
    if not address:
        return False
    
    # Basic Ethereum address validation (0x followed by 40 hex characters)
    pattern = r'^0x[a-fA-F0-9]{40}$'
    return bool(re.match(pattern, address))

def format_currency(amount, currency="USD"):
    """
    Format currency with proper separators
    """
    if currency == "USD":
        return f"${amount:,.2f}"
    elif currency == "ETH":
        return f"{amount:,.4f} ETH"
    else:
        return f"{amount:,.2f} {currency}"

def get_score_color(score):
    """
    Get color based on credit score
    """
    if score >= 750:
        return "#00C851"  # Green
    elif score >= 650:
        return "#ffbb33"  # Orange
    elif score >= 550:
        return "#ff9800"  # Dark Orange
    else:
        return "#ff4444"  # Red

def display_success_message(message):
    """
    Display a styled success message
    """
    st.success(f"✅ {message}")

def display_warning_message(message):
    """
    Display a styled warning message
    """
    st.warning(f"⚠️ {message}")

def display_error_message(message):
    """
    Display a styled error message
    """
    st.error(f"❌ {message}")

def display_info_message(message):
    """
    Display a styled info message
    """
    st.info(f"💡 {message}")

def create_metric_card(title, value, subtitle="", color="#667eea"):
    """
    Create a styled metric card
    """
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, {color} 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    ">
        <h3 style="margin: 0; color: white;">{title}</h3>
        <h2 style="margin: 0.5rem 0; color: white;">{value}</h2>
        <p style="margin: 0; opacity: 0.8;">{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)

def log_user_action(action, wallet_address="", additional_info=""):
    """
    Log user actions for analytics (placeholder for future implementation)
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # In a real implementation, this would log to a database or analytics service
    print(f"[{timestamp}] Action: {action}, Wallet: {wallet_address}, Info: {additional_info}")
