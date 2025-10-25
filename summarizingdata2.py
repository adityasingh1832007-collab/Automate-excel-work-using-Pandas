import pandas as pd
data= {
    "Name":['ram','shyam'],
    "Age":[10,20],
    "City":['nagpur','delhi']
}
df = pd.DataFrame(data)
print("displaying the data")
print(df.info())