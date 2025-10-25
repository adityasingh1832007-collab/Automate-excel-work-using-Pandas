# how to save file to json file
import pandas as pd
data= {
    "Name":['ram','shyam'],
    "Age":[10,20],
    "City":['nagpur','delhi']
}
df = pd.DataFrame(data)
print(df)
df.to_csv("output.json",index=False)