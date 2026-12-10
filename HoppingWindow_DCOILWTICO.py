
import pandas as pd
import numpy as np

def find_mean(df, start_date, end_date):
    mask = (df['DATE'] >= start_date) & (df['DATE'] <= end_date)
    window_data = df.loc[mask, 'DCOILWTICO']
    #print(f"Window data from {start_date} to {end_date}:")  
    #print(window_data)
    mean_value = window_data.mean()
    return mean_value

if __name__ == "__main__":
    df = pd.read_csv("DCOILWTICO.csv")
    df["DCOILWTICO"] = pd.to_numeric(df["DCOILWTICO"], errors='coerce')
    current_Week = ()
    #print(df["DATE"]) 
    #print(df["DCOILWTICO"])
    for i in range(0, len(df), 7):
        start_date = df["DATE"].iloc[i]
        end_date = df["DATE"].iloc[min(i + 6, len(df) - 1)]
        mean_value = find_mean(df, start_date, end_date)
        max_value = df.loc[(df['DATE'] >= start_date) & (df['DATE'] <= end_date), 'DCOILWTICO'].max()
        current_Week = (start_date, end_date, mean_value, max_value)
        print(f"From {start_date} to {end_date}, mean value: {mean_value}, max value: {max_value}")
        