import pandas as pd
df=pd.read_json("sample_Data.json")
print("displaying the information of data set")
print(df.info())