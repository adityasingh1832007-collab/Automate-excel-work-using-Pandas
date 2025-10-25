#question- 1.how bif is your dataset , 2. what are the names of the column
import pandas as pd
data= {
    "Name":['ram','shyam'],
    "Age":[10,20],
    "City":['nagpur','delhi']
}
df=pd.DataFrame(data)
print(f'shape:{df.shape}')
print(f'column name:{df.columns}')
