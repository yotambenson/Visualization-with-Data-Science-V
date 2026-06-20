import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


HouseDF = pd.read_csv('USA_Housing (1).csv')


print(HouseDF.head())


HouseDF.info() 


print(HouseDF.columns)


sns.pairplot(HouseDF)
plt.show(block=True)


sns.heatmap(HouseDF.select_dtypes(include='number').corr(), annot=True)
plt.show(block=True)