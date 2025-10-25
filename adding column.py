# adding columns
import pandas as pd

data={
    "name":["ram","shyam","ghansham","dhanshyam","aditi","jagdish","raj","simran"],
    "age":[10,20,30,40,50,60,70,80],
    "salary":[500000,60000,45000,520000,49000,70000,40000,580000],
    "performance score":[85,90,70,92,88,95,80,89]

}
df = pd.DataFrame(data)
print(df)
# square brackets df["column_name"] = some_data
df["bonus"]=df['salary'] * 0.1
print(df)
#using insert 
df.insert(0,"employee id",[10,20,30,40,50,60,70,80])
print(df)