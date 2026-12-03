import os
import pandas as pd

# Define paths to raw files
DATA_DIR = os.path.join("data", "raw")

files = {
    "customers": os.path.join(DATA_DIR, "customers.csv"),
    "orders": os.path.join(DATA_DIR, "orders.csv"),
    "order_items": os.path.join(DATA_DIR, "order_items.csv"),
}

def profile_dataset():
    print("=" * 50)
    print("DATASET PROFILING SUMMARY")
    print("=" * 50)
    
    for name, path in files.items():
        if not os.path.exists(path):
            print(f"❌ File missing: {path}")
            continue
            
        df = pd.read_csv(path)
        print(f"\nTABLE: {name.upper()}")
        print(f"• Dimensions: {df.shape[0]:,} rows | {df.shape[1]} columns")
        print("• Column Names & Types:")
        for col, dtype in df.dtypes.items():
            null_count = df[col].isnull().sum()
            print(f"  - {col} ({dtype}): {null_count} nulls")
            
        print("\n• First 2 Rows Sample:")
        print(df.head(2))
        print("-" * 50)

if __name__ == "__main__":
    profile_dataset()