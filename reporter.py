
def generate_report(df, path="output/report.txt"):
    tot = len(df)
    validi = df["ordine_valido"].sum()
    invalidi = tot - validi

    with open(path, "w") as f:
        f.write(f"Totale ordini: {tot}\n")
        f.write(f"Ordini validi: {validi}\n")
        f.write(f"Ordini invalidi: {invalidi}\n")
        f.write("\nErrori per tipo:\n")
        f.write(f"- Email non valide: {(~df['email_valida']).sum()}\n")
        f.write(f"- Prezzi non validi: {(~df['prezzo_valido']).sum()}\n")
        f.write(f"- Date non valide: {(~df['data_valida']).sum()}\n")
