import pandas as pd
ln_data = pd.read_excel("ttccom100175.xlsx")
sap_data = pd.read_excel("ZMM_RFC_GET_BUSINESS_PARTNERS.xlsx")
ln_data.columns = ln_data.columns.str.lower().str.strip().str.replace(" ", "_")
sap_data.columns = sap_data.columns.str.lower().str.strip().str.replace(" ", "_")
def detect_dtype(series):
    if pd.api.types.is_integer_dtype(series):
        return "integer"
    elif pd.api.types.is_float_dtype(series):
        return "float"
    elif pd.api.types.is_datetime64_any_dtype(series):
        return "datetime"
    else:
        return "string"
print("\n=== LN DATA TYPES ===")
for col in ln_data.columns:
    print(col, ":", detect_dtype(ln_data[col]))
print("\n=== SAP DATA TYPES ===")
for col in sap_data.columns:
    print(col, ":", detect_dtype(sap_data[col]))