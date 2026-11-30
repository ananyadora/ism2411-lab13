import pandas as pd


def main() -> None:
    # Exercise 1
    
    df = pd.read_csv("data/retail_sales.csv")
    print("=== Exercise 1: Load & Inspect ===")
    print(df.head())
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print("Dtypes:\n", df.dtypes)
    print()

    # Exercise 2
    
    south = df[df["region"] == "South"]
    print("=== Exercise 2: South Region ===")
    print("South row count:", len(south))
    print(south.head())
    print()

    # Exercise 3
    
    top_5_revenue = df.sort_values("revenue", ascending=False).head(5)
    print("=== Exercise 3: Top 5 by Revenue ===")
    print(top_5_revenue)
    print()

    # Exercise 4
    
    big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
    print("=== Exercise 4: South & Revenue > 1000 ===")
    print("Big South row count:", len(big_south))
    print(big_south.head())
    print()

    # Exercise 5
    
    df["per_unit"] = df["revenue"] / df["quantity"]
    print("=== Exercise 5: New Column (per_unit) ===")
    print(df.head())
    print("Mean per-unit price:", df["per_unit"].mean())
    print()