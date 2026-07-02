# Binance Futures Trading Bot

## Features
- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command Line Interface
- Input validation
- Logging
- Error handling

## Installation

pip install -r requirements.txt

## Configure

Create a .env file:

API_KEY=YOUR_API_KEY
API_SECRET=YOUR_SECRET_KEY

## Run

Market Order:

python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order:

python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000

## Project Structure

trading_bot/
│
├── bot/
├── logs/
├── README.md
├── requirements.txt
└── .env