
import pandas as pd
import re

def is_valid_email(email):
    return bool(re.match(r"[^@]+@[^@]+\.[^@]+", str(email).strip()))

def clean_data(df):
    df = df.copy()
    df.drop_duplicates(inplace=True)

    df["prodotto"] = df["prodotto"].str.strip().str.lower()
    df["email_valida"] = df["email"].apply(is_valid_email)
    df["prezzo_valido"] = df["prezzo"].apply(lambda x: x > 0)

    df["data_ordine"] = pd.to_datetime(df["data_ordine"], errors='coerce')
    df["data_valida"] = df["data_ordine"].notnull()

    df["ordine_valido"] = df["email_valida"] & df["prezzo_valido"] & df["data_valida"]
    return df
