import pandas as pd
data={
    "time":[1,2,3,4,5],
    "value":[10,None,30,None,50]
}
df=pd.DataFrame(data)
print("before interpolation")
print(df)

print("after intepolattion")
df['value']=df['value'].interpolate(method="linear")
print(df)
"""when to use interpolation ?
1-timer series data
2-numeric data with trends
3-aviod droping rows
"""