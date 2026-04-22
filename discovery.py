"""
Project: NetTrace-80 | Component: Discovery
ELI5: Checking the data for 'coffee stains' (missing info) before we start.
"""
import pandas as pd

def run_discovery(file_path="access_logs.csv"):
    print("\n[STEP 1] 🩺 Starting a data check-up...")
    df = pd.read_csv(file_path)
    
    print(f"-> I found a list with {len(df)} rows. That's a lot of visitors!")
    
    # Check for empty spots
    print("-> Checking if any information is missing...")
    missing = df.isnull().sum()
    if missing.sum() == 0:
        print("-> Great! The list is clean. No missing info.")
    else:
        # Show which columns have the holes
        print("-> I found some holes in these columns:")
        print(missing[missing > 0].to_frame(name='Number of Holes'))

    # Status breakdown
    print("\n-> Counting the results of every visit...")
    # .to_frame() makes it look like a table, not a list of code
    status_table = df['status'].value_counts().to_frame(name='Times it Happened')
    status_table.index.name = 'Server Answer'
    print(status_table)

if __name__ == '__main__':
    run_discovery()