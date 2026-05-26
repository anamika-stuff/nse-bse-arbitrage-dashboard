import yfinance as yf
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

# Auto refresh every 5 seconds
st_autorefresh(interval=5000, key="refresh")

# Page setup
st.set_page_config(
    page_title="Arbitrage Dashboard",
    layout="wide"
)

# Title
st.title("📈 NSE vs BSE Arbitrage Dashboard")

st.markdown("Clean visual analytics for stock spread comparison")

# Stock input
stock = st.text_input("Enter Stock Symbol", "TCS").upper()

# Symbols
nse_symbol = stock + ".NS"
bse_symbol = stock + ".BO"

# Fetch data
nse_data = yf.Ticker(nse_symbol)
bse_data = yf.Ticker(bse_symbol)

nse_price = nse_data.info.get("currentPrice")
bse_price = bse_data.info.get("currentPrice")

# Historical data
nse_history = nse_data.history(period="1mo")
bse_history = bse_data.history(period="1mo")

if nse_price and bse_price:

    # Calculations
    difference = abs(nse_price - bse_price)
    spread = (difference / nse_price) * 100

    if nse_price < bse_price:
        cheaper = "NSE"
    elif bse_price < nse_price:
        cheaper = "BSE"
    else:
        cheaper = "Same"

    # BIG CHART
    fig = go.Figure()

    # NSE Line
    fig.add_trace(go.Scatter(
        x=nse_history.index,
        y=nse_history["Close"],
        mode='lines',
        name='NSE Price'
    ))

    # BSE Line
    fig.add_trace(go.Scatter(
        x=bse_history.index,
        y=bse_history["Close"],
        mode='lines',
        name='BSE Price'
    ))

    fig.update_layout(
        title=f"{stock} NSE vs BSE Comparison",
        xaxis_title="Date",
        yaxis_title="Price",
        height=600
    )

    st.plotly_chart(fig, use_container_width=True)

    # METRIC CARDS
    col1, col2, col3 = st.columns(3)

    col1.metric("Spread %", round(spread, 4))
    col2.metric("Difference ₹", round(difference, 2))
    col3.metric("Cheaper Exchange", cheaper)

    # Opportunity signal
    if spread > 0.20:
        st.success("HIGH ARBITRAGE OPPORTUNITY")

    elif spread > 0.05:
        st.warning("MEDIUM ARBITRAGE OPPORTUNITY")

    else:
        st.error("LOW SPREAD")

    # Optional compact table
    with st.expander("Show Detailed Data"):

        data = {
            "NSE Price": [nse_price],
            "BSE Price": [bse_price],
            "Spread %": [round(spread, 4)],
            "Difference": [round(difference, 2)]
        }

        df = pd.DataFrame(data)

        st.dataframe(df, use_container_width=True)

else:
    st.error("Could not fetch stock data.")