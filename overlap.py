import pandas as pd
ln_data = pd.read_excel("ttccom100175.xlsx")
sap_data = pd.read_excel("ZMM_RFC_GET_BUSINESS_PARTNERS.xlsx")
ln_data.columns = ln_data.columns.str.lower().str.strip().str.replace(" ", "_")
sap_data.columns = sap_data.columns.str.lower().str.strip().str.replace(" ", "_")
def overlap_similarity(col1, col2):
    set1 = set(col1.dropna().astype(str))
    set2 = set(col2.dropna().astype(str))

    if len(set1) == 0:
        return 0

    return len(set1 & set2) / len(set1)
ln_cols = ln_data.columns[:3]
sap_cols = sap_data.columns[:3]

print("\n=== OVERLAP SIMILARITY ===\n")

for ln_col in ln_cols:
    for sap_col in sap_cols:
        score = overlap_similarity(ln_data[ln_col], sap_data[sap_col])
        print(f"{ln_col}  <-->  {sap_col}  =  {round(score,2)}")