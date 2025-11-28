import pandas as pd
pd.set_option('display.max_rows',None)
data=pd.read_csv('wine.csv')
print(data.groupby(['country','price']).count())