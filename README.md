# Binance Futures Trading Bot

## Overview
This project is a Python CLI application that places MARKET and LIMIT orders on the Binance Futures Testnet.

## Features
- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command Line Interface (CLI)
- Input validation
- Logging
- Error handling

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file with:

```
API_KEY=your_api_key
API_SECRET=your_api_secret
```

## Run

Market Order:

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Limit Order:

```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```