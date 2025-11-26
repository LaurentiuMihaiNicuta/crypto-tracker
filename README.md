# 🪙 Crypto Tracker App

A Python application that displays real-time cryptocurrency market data using a Tkinter graphical interface.  
The user enters crypto tickers (ex: `BTC,ETH,DOGE`) and the app shows:

- Current price
- 24h change (%) with color & directional arrows
- 24h highest and lowest price

If the user enters unsupported tickers, the app gives a Yes/No option to send a request email.

---

## 🚀 Features
- Live cryptocurrency data fetched from FreeCryptoAPI
- Supports multiple tickers at once
- Change percentage with green/red indicator (↑ / ↓)
- High & Low values for each coin in the last 24h
- Input validation with alert popup
- Sends email if user requests an unsupported coin
- Organized OOP architecture

---

## 🧩 Project Structure

| File | Description |
|------|-------------|
| `main.py` | App entry point |
| `crypto_ui.py` | Tkinter UI + user interactions |
| `data_manager.py` | Validates ticker input + formats API data |
| `crypto_api.py` | Handles API requests and JSON response parsing |
| `email_manager.py` | Sends Gmail SMTP request when needed |

---

## 🔍 How It Works
1. User launches the program → GUI opens
2. User enters crypto tickers like:  ETH,BTC,DOGE
3. Input validation checks supported tickers
4. App fetches API data for each coin
5. UI displays formatted results in a clean layout
6. If unsupported coins detected → popup asks if user wants to send an email alert

---

## 🛠 Technologies Used
- Python 3
- Tkinter (GUI)
- Requests (API communication)
- smtplib (email sending)
- FreeCryptoAPI (data provider)

---

## 📦 Installation & Usage

```sh
# Clone this repository
git clone https://github.com/your-username/crypto-tracker.git

cd crypto-tracker

# Install required modules
pip install requests

# Run the program
python main.py

