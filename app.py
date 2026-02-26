from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():
    # Read Excel file
    df = pd.read_excel("table.xlsx")

    # Convert to dictionary
    table1 = dict(zip(df["Index #"], df["Value"]))

    # Perform calculations (integer results)
    alpha = int(table1["A5"] + table1["A20"])
    beta = int(table1["A15"] / table1["A7"])
    charlie = int(table1["A13"] * table1["A12"])

    table2 = {
        "Alpha": alpha,
        "Beta": beta,
        "Charlie": charlie
    }

    return render_template("index.html", table1=table1, table2=table2)

if __name__ == "__main__":
    app.run(debug=True)