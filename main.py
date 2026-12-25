import pandas as pd
from src.reporter  import DataFrameReporter

def main():
    df = pd.read_csv("data/payments.csv")
    dfr = DataFrameReporter()
    dfr.show_report(df, "Анализ payments.csv")

if __name__ == '__main__': 
    main() 