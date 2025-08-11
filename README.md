# 💳 Decentralized Credit Score Protocol (DCSP)

A blockchain-based credit scoring system that evaluates wallet creditworthiness using on-chain data.

## 🚀 Features

- **Real-time Credit Scoring**: Calculate credit scores based on transaction history, staking, and loan repayment rates
- **Interactive Dashboard**: Multi-page Streamlit interface with modern UI
- **Risk Assessment**: Comprehensive risk analysis with personalized recommendations
- **Historical Trends**: Track credit score changes over time
- **Portfolio Analysis**: Detailed wallet portfolio breakdown
- **Visual Analytics**: Interactive charts and gauges using Plotly

## 📊 Credit Score Components

| Component | Weight | Description |
|-----------|--------|-------------|
| Transactions | 30% | Number and frequency of on-chain transactions |
| Staking Amount | 40% | Total amount of tokens staked in DeFi protocols |
| Loan Repayment | 30% | Historical loan repayment rate and consistency |

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd DCSP
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

## 📱 Usage

1. **Launch the app**: Navigate to `http://localhost:8501` in your browser
2. **Enter wallet address**: Input an Ethereum wallet address or use sample wallets
3. **Analyze credit**: View comprehensive credit analysis across multiple pages
4. **Explore features**: Navigate between different analysis views using the sidebar

## 🎯 Sample Wallets

- `0x123` - High credit score (750+)
- `0x456` - Medium credit score (550-650)
- `0x789` - Excellent credit score (800+)
- `0xABC` - Good credit score (650-750)
- `0xDEF` - Very good credit score (700-750)

## 🔧 Technical Stack

- **Frontend**: Streamlit with custom CSS styling
- **Data Visualization**: Plotly, Matplotlib
- **Data Processing**: Pandas, NumPy
- **Backend Logic**: Python with modular architecture

## 📈 Future Enhancements

- Integration with real blockchain APIs (Web3, Etherscan)
- Machine learning models for predictive scoring
- Multi-chain support (Polygon, BSC, Solana)
- NFT portfolio analysis
- DeFi protocol integration
- Real-time notifications

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License.
