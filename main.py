import yfinance as yf
import time
import os
from colorama import Fore, Style, init

# Initialize colorama
init()

stocks = ["TCS", "INFY", "RELIANCE", "HDFCBANK"]

while True:

    os.system('cls')

    print(Fore.CYAN + "\n====== LIVE ARBITRAGE SCANNER ======\n")

    stock_results = []

    for stock in stocks:

        nse_symbol = stock + ".NS"
        bse_symbol = stock + ".BO"

        nse_data = yf.Ticker(nse_symbol)
        bse_data = yf.Ticker(bse_symbol)

        nse_price = nse_data.info.get("currentPrice")
        bse_price = bse_data.info.get("currentPrice")

        if nse_price and bse_price:

            difference = abs(nse_price - bse_price)
            spread = (difference / nse_price) * 100

            if nse_price < bse_price:
                cheaper = "NSE"

            elif bse_price < nse_price:
                cheaper = "BSE"

            else:
                cheaper = "Same"

            stock_results.append({
                "stock": stock,
                "nse": nse_price,
                "bse": bse_price,
                "difference": difference,
                "spread": spread,
                "cheaper": cheaper
            })

    # Sort highest spread first
    stock_results.sort(key=lambda x: x["spread"], reverse=True)

    # Print results
    for result in stock_results:

        spread = result['spread']

        # Opportunity color logic
        if spread > 0.20:
            color = Fore.GREEN
            signal = "HIGH OPPORTUNITY"

        elif spread > 0.05:
            color = Fore.YELLOW
            signal = "MEDIUM OPPORTUNITY"

        else:
            color = Fore.RED
            signal = "LOW SPREAD"

        print(color + f"Stock: {result['stock']}")

        print(f"NSE Price: ₹{result['nse']}")
        print(f"BSE Price: ₹{result['bse']}")

        print(f"Difference: ₹{round(result['difference'], 2)}")
        print(f"Spread: {round(spread, 4)}%")

        print(f"Cheaper Exchange: {result['cheaper']}")
        print(f"Signal: {signal}")

        print("----------------------------")

    print(Style.RESET_ALL)
    print("Refreshing in 5 seconds...")

    time.sleep(5)