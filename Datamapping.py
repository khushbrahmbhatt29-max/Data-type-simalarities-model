import pandas as pd
import numpy as np
from difflib import SequenceMatcher
df = pd.read_excel("FieldMappingOfBusinessPartner.xlsx")
df1 = pd.read_excel("ttccom100175.xlsx")
df2 = pd.read_excel("ZMM_RFC_GET_BUSINESS_PARTNERS.xlsx")
print("File loaded successfully!")
print("Columns in mapping file:")
print(df.columns)
print("Columns in LN file:")
print(df1.columns)
print("Columns in SAP file:")
print(df2.columns)
