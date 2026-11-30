#Reflection
#1. A Boolean filter checks a condition for every row in one or more columns, creating a True/False mask. It then keeps only the rows where the result is True.
#2. df["revenue"] uses single brackets and returns a one-dimensional pandas Series: the column’s values along with their index. By contrast, df[["revenue"]] uses double brackets and returns a two-dimensional DataFrame with one column. This difference matters when an operation requires a 2D DataFrame, such as a DataFrame-specific method, a chain of column selections, or a consistent table structure. A Series is better suited for element-by-element or Series-based operations.
#3. Reproducibility and automation mean writing each data-loading, filtering, calculation, and export step as clear, repeatable code. The code can then be run again on new or updated data, including datasets with more than 5,000 rows, without manual clicks or hidden spreadsheet changes.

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

    #Exercise 6
   
    print("=== Exercise 6: Region Unique & Value Counts ===")
    print("Unique regions:", df["region"].unique())
    print("Region value counts:\n", df["region"].value_counts(dropna=False))
    print()

    # Exercise 7

    subset_df = df[["region", "product", "revenue"]]
    print("=== Exercise 7: Selected Columns Subset ===")
    print("Subset shape:", subset_df.shape)
    print(subset_df.head())
    print()

    # Exercise 8

    df.to_csv("data/explored.csv", index=False)
    print("=== Exercise 8: Saved ===")
    print("Saved data/explored.csv successfully.")


if __name__ == "__main__":
    main()