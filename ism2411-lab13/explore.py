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