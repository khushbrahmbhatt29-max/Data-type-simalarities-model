import pandas as pd
from difflib import SequenceMatcher
mapping = pd.read_excel("FieldMappingOfBusinessPartner.xlsx")
ln_data = pd.read_excel("ttccom100175.xlsx")
sap_data = pd.read_excel("ZMM_RFC_GET_BUSINESS_PARTNERS.xlsx")
def clean_cols(df):
    df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_")
    return df

mapping = clean_cols(mapping)
ln_data = clean_cols(ln_data)
sap_data = clean_cols(sap_data)

# Name similarity
def name_similarity(c1, c2):
    return SequenceMatcher(None, c1, c2).ratio()

# Data type detection
def detect_dtype(series):
    if pd.api.types.is_integer_dtype(series):
        return "integer"
    elif pd.api.types.is_float_dtype(series):
        return "float"
    elif pd.api.types.is_datetime64_any_dtype(series):
        return "datetime"
    else:
        return "string"

# Data type similarity
def dtype_similarity(t1, t2):
    return 1 if t1 == t2 else 0

# Pattern similarity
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

# Normalize values
def normalize(series):
    return (
        series.dropna()
        .astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r'\.0$', '', regex=True)
        .str.lstrip('0')
    )

# Overlap similarity
def overlap_similarity(col1, col2):
    s1 = set(normalize(col1))
    s2 = set(normalize(col2))

    if len(s1) == 0:
        return 0

    return len(s1 & s2) / len(s1)

# Final score
def final_score(name_s, dtype_s, pattern_s, overlap_s):
    return (0.3 * name_s +
            0.3 * pattern_s +
            0.2 * dtype_s +
            0.2 * overlap_s)
# RUN MODEL
results = []

print("Running final model...\n")

for ln_col in ln_data.columns:
    for sap_col in sap_data.columns:

        col1 = ln_data[ln_col]
        col2 = sap_data[sap_col]

        name_s = name_similarity(ln_col, sap_col)

        dtype_ln = detect_dtype(col1)
        dtype_sap = detect_dtype(col2)
        dtype_s = dtype_similarity(dtype_ln, dtype_sap)

        pattern_s = pattern_similarity(col1, col2)
        overlap_s = overlap_similarity(col1, col2)

        score = final_score(name_s, dtype_s, pattern_s, overlap_s)

        results.append({
            "LN Column": ln_col,
            "SAP Column": sap_col,
            "Similarity": round(score, 3),
            "LN Type": dtype_ln,
            "SAP Type": dtype_sap
        })
df_results = pd.DataFrame(results)

best_matches = df_results.sort_values("Similarity", ascending=False)\
                         .groupby("LN Column")\
                         .first()\
                         .reset_index()

print("\n=== BEST MATCHES ===")
print(best_matches)
mapping.iloc[:, 0] = mapping.iloc[:, 0].astype(str).str.lower().str.strip()
mapping.iloc[:, 1] = mapping.iloc[:, 1].astype(str).str.lower().str.strip()
mapping_pairs = set()

for _, row in mapping.iterrows():
    ln = row.iloc[0]
    sap_values = row.iloc[1].split("/")
    
    for sap in sap_values:
        mapping_pairs.add((ln, sap.strip()))
print("\n=== EXPANDED MAPPING SAMPLE ===")
print(list(mapping_pairs)[:10])

correct = 0

for _, row in best_matches.iterrows():
    ln_col = row['LN Column'].lower().strip()
    sap_col = row['SAP Column'].lower().strip()

    if (ln_col, sap_col) in mapping_pairs:
        correct += 1

accuracy = correct / len(best_matches)

print("\n=== MODEL ACCURACY ===")
print(f"Accuracy: {round(accuracy * 100, 2)}%")
best_matches.to_excel("final_output.xlsx", index=False)

print("\nOutput saved as final_output.xlsx")