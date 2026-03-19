import pandas as pd
ln_data = pd.read_excel("ttccom100175.xlsx")
sap_data = pd.read_excel("ZMM_RFC_GET_BUSINESS_PARTNERS.xlsx")
ln_data.columns = ln_data.columns.str.lower().str.strip().str.replace(" ", "_")
sap_data.columns = sap_data.columns.str.lower().str.strip().str.replace(" ", "_")
def pattern_similarity(col1, col2):
    s1 = col1.dropna().astype(str)
    s2 = col2.dropna().astype(str)

    if len(s1) == 0 or len(s2) == 0:
        return 0

    avg_len1 = s1.str.len().mean()
    avg_len2 = s2.str.len().mean()

    if max(avg_len1, avg_len2) == 0:
        return 0

    return 1 - abs(avg_len1 - avg_len2) / max(avg_len1, avg_len2)
ln_cols = ln_data.columns[:3]
sap_cols = sap_data.columns[:3]

print("\n=== PATTERN SIMILARITY ===\n")

for ln_col in ln_cols:
    for sap_col in sap_cols:
        score = pattern_similarity(ln_data[ln_col], sap_data[sap_col])
        print(f"{ln_col}  <-->  {sap_col}  =  {round(score,2)}")