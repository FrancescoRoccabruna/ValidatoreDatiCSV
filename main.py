
import os
from loader import load_orders
from cleaner import clean_data
from reporter import generate_report

def main():
    os.makedirs("output", exist_ok=True)
    df = load_orders("sample_data/ordini_sito.csv")
    df_clean = clean_data(df)

    df_clean.to_csv("output/ordini_puliti.csv", index=False)
    generate_report(df_clean)
    print("✔️ Analisi completata. Report e CSV salvati in /output")

if __name__ == "__main__":
    main()
