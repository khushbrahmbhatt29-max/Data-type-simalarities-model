import pandas as pd

print("Starting test...")
df = pd.read_excel("FieldMappingOfBusinessPartner.xlsx")
print("File loaded successfully!")
print("Columns are:")
print(df.columns)
print("First 2 rows:")
print(df.head(2))