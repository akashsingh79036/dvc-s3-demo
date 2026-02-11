import pandas as pd
import numpy as np

np.random.seed(42)
n=100


data={
        'IQ':np.random.uniform(80,140,n).round(2),
        'CGPA':np.random.uniform(5,10,n).round(2),
        '10th_Marks':np.random.randint(60,100,n),
        '12th_Marks':np.random.randint(60,100,n),
        'Communication_Skills':np.random.randint(1,10,n).round(2),
        'Placed':np.random.randint(0,2,n)
    }    

df=pd.DataFrame(data)
print(df.head())
df.to_csv('./data/raw/student_performance.csv', index=False)  