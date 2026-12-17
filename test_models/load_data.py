import pandas as pd

def load_data():
    """
    Load the data from the CSV file and return a pandas DataFrame.
    """
    df = pd.read_csv("Data/Data_01.csv")
    return df

df = load_data()
df.info()
print(df.isna().sum())
print(df["Fault_Type"].value_counts())
