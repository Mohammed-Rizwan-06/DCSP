# app.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from data_loader import get_wallet_data, get_all_wallets, get_wallet_history
from model_training import calculate_credit_score, get_score_breakdown, get_risk_assessment
import time

# Page configuration
st.set_page_config(
    page_title="DCSP - Decentralized Credit Score Protocol",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
.main-header {
    font-size: 3rem;
    font-weight: bold;
    text-align: center;
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 2rem;
}
.metric-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 1rem;
    border-radius: 10px;
    color: white;
    text-align: center;
    margin: 0.5rem 0;
}
.score-display {
    font-size: 4rem;
    font-weight: bold;
    text-align: center;
    margin: 1rem 0;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("🔧 DCSP Controls")
    
    # Navigation
    page = st.selectbox(
        "Select Page",
        ["Credit Score Analysis", "Portfolio Overview", "Risk Assessment", "Historical Trends"]
    )
    
    st.divider()
    
    # Sample wallets
    st.subheader("📝 Sample Wallets")
    sample_wallets = get_all_wallets()
    for wallet_addr in sample_wallets:
        if st.button(f"Load {wallet_addr[:8]}...", key=wallet_addr):
            st.session_state.wallet_input = wallet_addr

# Main header
st.markdown('<h1 class="main-header">💳 Decentralized Credit Score Protocol</h1>', unsafe_allow_html=True)
st.markdown("### Blockchain-based credit scoring for the decentralized economy")

# Wallet input
col1, col2 = st.columns([3, 1])
with col1:
    wallet = st.text_input(
        "Enter Wallet Address",
        value=st.session_state.get('wallet_input', ''),
        placeholder="0x742d35Cc6634C0532925a3b8D0C9e3e7C8F8a8B2",
        help="Enter a valid Ethereum wallet address"
    )
with col2:
    analyze_btn = st.button("🔍 Analyze", type="primary", use_container_width=True)

if wallet and (analyze_btn or wallet != st.session_state.get('last_wallet', '')):
    st.session_state.last_wallet = wallet
    
    with st.spinner("Analyzing wallet data..."):
        time.sleep(1)  # Simulate API call
        user_data = get_wallet_data(wallet)
        
    if user_data:
        # Calculate scores
        score = calculate_credit_score(
            user_data["transactions"], 
            user_data["staking"], 
            user_data["loan_repayment_rate"]
        )
        breakdown = get_score_breakdown(user_data)
        risk_level = get_risk_assessment(score)
        
        if page == "Credit Score Analysis":
            # Main score display
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                # Score with color coding
                if score >= 750:
                    color = "#00C851"  # Green
                elif score >= 650:
                    color = "#ffbb33"  # Orange
                else:
                    color = "#ff4444"  # Red
                    
                st.markdown(f'<div class="score-display" style="color: {color}">{score}</div>', unsafe_allow_html=True)
                st.markdown(f"<p style='text-align: center; font-size: 1.2rem;'><strong>Risk Level: {risk_level}</strong></p>", unsafe_allow_html=True)
            
            # Metrics overview
            st.subheader("📊 Score Breakdown")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "Transaction Score", 
                    f"{breakdown['transaction_score']:.1f}",
                    f"{user_data['transactions']} transactions"
                )
            with col2:
                st.metric(
                    "Staking Score", 
                    f"{breakdown['staking_score']:.1f}",
                    f"{user_data['staking']:,} ETH staked"
                )
            with col3:
                st.metric(
                    "Repayment Score", 
                    f"{breakdown['repayment_score']:.1f}",
                    f"{user_data['loan_repayment_rate']*100:.1f}% rate"
                )
            
            # Interactive charts
            col1, col2 = st.columns(2)
            
            with col1:
                # Score breakdown pie chart
                fig_pie = px.pie(
                    values=[breakdown['transaction_score'], breakdown['staking_score'], breakdown['repayment_score']],
                    names=['Transactions (30%)', 'Staking (40%)', 'Repayment (30%)'],
                    title="Score Component Distribution",
                    color_discrete_sequence=['#667eea', '#764ba2', '#f093fb']
                )
                fig_pie.update_traces(textposition='inside', textinfo='percent+label')
                st.plotly_chart(fig_pie, use_container_width=True)
            
            with col2:
                # Score gauge
                fig_gauge = go.Figure(go.Indicator(
                    mode = "gauge+number+delta",
                    value = score,
                    domain = {'x': [0, 1], 'y': [0, 1]},
                    title = {'text': "Credit Score"},
                    delta = {'reference': 650},
                    gauge = {
                        'axis': {'range': [None, 850]},
                        'bar': {'color': color},
                        'steps': [
                            {'range': [0, 550], 'color': "lightgray"},
                            {'range': [550, 650], 'color': "yellow"},
                            {'range': [650, 750], 'color': "orange"},
                            {'range': [750, 850], 'color': "green"}
                        ],
                        'threshold': {
                            'line': {'color': "red", 'width': 4},
                            'thickness': 0.75,
                            'value': 700
                        }
                    }
                ))
                fig_gauge.update_layout(height=400)
                st.plotly_chart(fig_gauge, use_container_width=True)
        
        elif page == "Portfolio Overview":
            st.subheader("💼 Wallet Portfolio Analysis")
            
            # Portfolio metrics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Transactions", f"{user_data['transactions']:,}")
            with col2:
                st.metric("Staking Amount", f"{user_data['staking']:,} ETH")
            with col3:
                st.metric("Repayment Rate", f"{user_data['loan_repayment_rate']*100:.1f}%")
            with col4:
                portfolio_value = user_data['staking'] * 2000  # Mock ETH price
                st.metric("Portfolio Value", f"${portfolio_value:,}")
            
            # Detailed breakdown table
            st.subheader("📋 Detailed Metrics")
            detailed_df = pd.DataFrame({
                "Metric": [
                    "Transaction Count", 
                    "Staking Amount (ETH)", 
                    "Loan Repayment Rate",
                    "Portfolio Value (USD)",
                    "Risk Score",
                    "Credit Utilization"
                ],
                "Value": [
                    f"{user_data['transactions']:,}",
                    f"{user_data['staking']:,.2f}",
                    f"{user_data['loan_repayment_rate']*100:.1f}%",
                    f"${portfolio_value:,}",
                    risk_level,
                    f"{min(user_data['staking']/100, 1)*100:.1f}%"
                ],
                "Weight in Score": ["30%", "40%", "30%", "N/A", "N/A", "N/A"]
            })
            st.dataframe(detailed_df, use_container_width=True)
        
        elif page == "Risk Assessment":
            st.subheader("⚠️ Risk Assessment Analysis")
            
            # Risk indicators
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Risk Factors")
                risk_factors = [
                    ("Low Transaction Volume", user_data['transactions'] < 100, "🔴" if user_data['transactions'] < 100 else "🟢"),
                    ("Insufficient Staking", user_data['staking'] < 1000, "🔴" if user_data['staking'] < 1000 else "🟢"),
                    ("Poor Repayment History", user_data['loan_repayment_rate'] < 0.8, "🔴" if user_data['loan_repayment_rate'] < 0.8 else "🟢")
                ]
                
                for factor, is_risk, indicator in risk_factors:
                    st.write(f"{indicator} {factor}")
            
            with col2:
                st.markdown("#### Recommendations")
                if user_data['transactions'] < 100:
                    st.write("• Increase transaction activity")
                if user_data['staking'] < 1000:
                    st.write("• Consider increasing staking amount")
                if user_data['loan_repayment_rate'] < 0.8:
                    st.write("• Improve loan repayment consistency")
                if score >= 750:
                    st.write("• Excellent credit profile! 🎉")
        
        elif page == "Historical Trends":
            st.subheader("📈 Historical Credit Trends")
            
            # Generate mock historical data
            history = get_wallet_history(wallet)
            
            # Line chart for score trends
            fig_line = px.line(
                history, 
                x='date', 
                y='score', 
                title='Credit Score Over Time',
                markers=True
            )
            fig_line.update_layout(height=400)
            st.plotly_chart(fig_line, use_container_width=True)
            
            # Historical data table
            st.subheader("📊 Historical Data")
            st.dataframe(history, use_container_width=True)
    
    else:
        st.error("❌ Wallet not found in dataset. Please check the address and try again.")
        st.info("💡 Try one of the sample wallets from the sidebar!")

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray; padding: 2rem;'>
    <p>🔗 Powered by DCSP | Decentralized Credit Score Protocol</p>
    <p>Built with Streamlit • Blockchain Analytics • Smart Credit Scoring</p>
</div>
""", unsafe_allow_html=True)
