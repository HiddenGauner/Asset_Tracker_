from flask import Flask
import requests
import yfinance

app = Flask(__name__)

portfolio = []

def save_portfolio(portfolio):
    file = open("portfolio.txt", "w")
    for x in portfolio:
        file.write(f"{x[0]},{x[1]},{x[2]},{x[3]}\n")
    file.close()

def load_portfolio(portfolio):
    try:
        file = open("portfolio.txt", "r")
        for line in file:
            parts = line.strip().split(",")
            parts[0] = float(parts[0])
            parts[2] = float(parts[2])
            portfolio.append(parts)
        print(f"You have {len(portfolio)} assets") # displays asset count
    except:
        print("No assets added yet.")

def get_price(asset, asset_type):
    try:
        if asset_type == "stock":
            stock = yfinance.Ticker(asset)
            price = stock.info["currentPrice"]
        else:
            url = f"https://api.coingecko.com/api/v3/simple/price?ids={asset}&vs_currencies=usd"
            response = requests.get(url)
            data = response.json()
            price = data[asset]["usd"]
        return price
    except:
        return 0

load_portfolio(portfolio)

@app.route("/")
def home():
    result = """
<html>
<head>
<style>
    body {
        font-family: Arial;
        background-color: #1a1a2e;
        color: white;
        padding: 40px;
    }
    h1 {
        color: #e94560;
    }
        .card {
    background-color: #16213e;
    padding: 15px;
    margin: 10px 0;
    border-radius: 8px;
}
</style>
</head>
<body>
<h1>Asset Tracker</h1>
"""
    
    for x in portfolio:
        paid = x[0] * x[2]
        current_value = x[0] * get_price(x[1], x[3])
        profit_loss = current_value - paid  
        if profit_loss >= 0:
            color = "green"
        else:
            color = "red"
        result = result + f'<div class="card">{x[1]}: Paid ${paid} | Worth ${current_value} | Profit: <span style="color:{color}">${profit_loss}</span></div>'
    result = result + "</body></html>"
    return result




app.run(debug=True)



