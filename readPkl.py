import pandas as pd
import pprint

annot = pd.read_pickle('dataset\labels.pkl')

# Full table view
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.max_colwidth', None)
pd.set_option('display.width', None)
print("=== Full Annotation Table ===")
print(annot)

print("\n=== First Image ===")
print(annot.iloc[0])

print("\n=== Points for First Image ===")
print(annot['xy'].iloc[0])

print("\n=== Bounding Box for First Image ===")
print(annot['bbox'].iloc[0])

