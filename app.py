import streamlit as st
import yfinance as yf

st.title("Stock Checker")

symbol = st.text_input("Stock symbol", "AAPL").strip().upper()
period = st.selectbox("Chart range", ["1mo", "3mo", "6mo", "1y"])

if symbol:
    try:
        data = yf.Ticker(symbol).history(period=period).dropna(subset=["Close"])
    except Exception:
        st.error("Couldn't get data. Check your internet and try again.")
        st.stop()

    if len(data) < 2:
        st.warning("No data found. Check the symbol.")
    else:
        last = data["Close"].iloc[-1]
        prev = data["Close"].iloc[-2]
        change = (last - prev) / prev * 100
        st.metric(symbol, f"{last:.2f}", f"{change:+.2f}%")
        st.line_chart(data["Close"])