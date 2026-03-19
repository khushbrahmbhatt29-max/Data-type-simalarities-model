import pandas as pd
from difflib import SequenceMatcher
ln_data = pd.read_excel("ttccom100175.xlsx")
sap_data = pd.read_excel("ZMM_RFC_GET_BUSINESS_PARTNERS.xlsx")
ln_data.columns = ln_data.columns.str.lower().str.strip().str.replace(" ", "_")
sap_data.columns = sap_data.columns.str.lower().str.strip().str.replace(" ", "_")
def name_similarity(c1, c2):
    return SequenceMatcher(None, c1, c2).ratio()
ln_cols = ln_data.columns[:5]
sap_cols = sap_data.columns[:5]

print("\n=== NAME SIMILARITY TEST ===\n")

for ln_col in ln_cols:
    for sap_col in sap_cols:
        score = name_similarity(ln_col, sap_col)
        print(f"{ln_col}  <-->  {sap_col}  =  {round(score,2)}")