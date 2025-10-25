# how to save file to csv
import pandas as pd
data= {
    "Name":['ram','shyam'],
    "Age":[10,20],
    "City":['nagpur','delhi']
}
df = pd.DataFrame(data)
print(df)
df.to_csv("output.csv",index=False)
# for saving file in excel change to_csv - to_excel and 
# output.csv to output.xlsx
