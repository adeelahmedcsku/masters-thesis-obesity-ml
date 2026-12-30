# %% [markdown]
# Extracted from the thesis_obesity_work Jupyter HTML export.
# Original export: notebooks/thesis_obesity_work_export.html

# %% [code] Cell 1
from mpl_toolkits.mplot3d import Axes3D
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt # plotting
import numpy as np # linear algebra
import os # accessing directory structure
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)

# %% [code] Cell 2
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)
SDGsDatset = pd.read_excel('E:/my laptop things from sipli/children overweight selected things/'
                           'P_Data_Extract_From_Sustainable_Development_Goals.xlsx');
OverweightChilds = pd.ExcelFile('E:/my laptop things from sipli/children overweight selected things/'
                                'Overweigthprevelence child malnutrition dataset.xlsx')
OverweightChildsSheet2 = pd.read_excel(OverweightChilds, 'Data')

# %% [code] Cell 3
OverweightChildsSheet2.describe()

# %% [code] Cell 4
OverweightChildsSheet2.describe().T

# %% [code] Cell 5
OverweightChildsSheet2.info()

# %% [code] Cell 6
OverweightChildsSheet2.shape

# %% [code] Cell 7
#SDGsDatset.describe(include=object).T

# %% [code] Cell 8
SDGsDatset.describe().T

# %% [code] Cell 9
SDGsDatset.info()

# %% [code] Cell 10
SDGsDatset.shape

# %% [code] Cell 11
#SDGsDatset.head(5)

# %% [code] Cell 12
#SDGsDatset

# %% [code] Cell 13
SDGsDatset.drop(SDGsDatset.tail(5).index,inplace=True)

# %% [code] Cell 14
#SDGsDatset

# %% [code] Cell 15
SDGsDatset["Time"].nunique()

# %% [code] Cell 16
# Get the list of all column names from headers
#column_headers = list(SDGsDatset.columns.values)
#print("The Column Header :", column_headers)
#column_headers

# %% [code] Cell 17
# Get the list of all column names from headers
column_headers_overweigth = list(OverweightChildsSheet2.columns.values)
column_headers_overweigth

# %% [code] Cell 18
# Use Dataframe.dtypes to get data types of all columns
#SDGsDatset.shape

#print(SDGsDatset.dtypes)

# %% [code] Cell 19
# Get all Column Header Labels as List
# for column_headers in SDGsDatset.columns:
#     print(column_headers,"===||====",SDGsDatset[column_headers].dtypes)

# %% [code] Cell 20
# obtaining the shape of the DataFrame
shape = SDGsDatset.shape
print(shape)

# %% [code] Cell 21
SDGsDatset.info()

# %% [code] Cell 22
#SDGsDatset["Country Code"].nunique()

# %% [code] Cell 23
#SDGsDatset.isna().sum()

# %% [code] Cell 24
#SDGsDatset.drop(SDGsDatset.tail(5).index,inplace=True)
# replace string "..." value with NaN
#SDGsDatset.replace('..', np.nan, inplace=True)
#SDGsDatset.replace('...', np.nan, inplace=True)

#print(SDGsDatset)

# %% [code] Cell 25
#SDGsDatset.isna().sum()

# %% [code] Cell 26
# # Example 1: Split DataFrame based on column value condition
# df1 = SDGsDatset[SDGsDatset.isna().sum() <= 2500]
# # Example 1: Split DataFrame based on column value condition
# df2 = SDGsDatset[SDGsDatset.isna().sum() > 2500]

#print (SDGsDatset.isna().mean())

# %% [code] Cell 27
# SDGsDatset.drop(SDGsDatset.tail(5).index,inplace=True)
# # replace string "..." value with NaN
# SDGsDatset.replace('..', np.nan, inplace=True)
# SDGsDatset.replace('...', np.nan, inplace=True)
SDGsDatsetCleaned = SDGsDatset.loc[:, SDGsDatset.isna().mean() < .8]
#print (SDGsDatsetCleaned.head())

# %% [code] Cell 28
# SDGsDatsetWithLess={}
# SDGsDatsetWithGreater={}
# for i in range(0,len(SDGsDatset)):
#   if(SDGsDatset.iloc[i,:].isna().sum()<2500):
#     SDGsDatsetWithLess(SDGsDatset.iloc[i,:])
#   else:
#     SDGsDatsetWithGreater.append(SDGsDatset.iloc[i,:])

# %% [code] Cell 29
SDGsDatsetCleaned.info()

# %% [code] Cell 30
#SDGsDatsetCleaned.isna().sum()

# %% [code] Cell 31
# # To check if one or more columns all exist in DataFrame
# if all([item in df1.columns for item in ['Prevalence of overweight, weight for height, male (% of children under 5)']]):
#    print("Column is present : Yes")

# else:
#    print("Column is present : No")
#list(SDGsDatsetCleaned.columns.values)

# %% [code] Cell 32
OverweightChilds = pd.ExcelFile('E:/my laptop things from sipli/children overweight selected things/Overweigthprevelence child malnutrition dataset.xlsx')
#OverweightChilds = pd.read_excel("/content/sample_data/Overweigthprevelence child malnutrition dataset.xlsx")
OverweightChildsSheet2 = pd.read_excel(OverweightChilds, 'Data')

# %% [code] Cell 33
OverweightChildsSheet2.head()

# %% [code] Cell 34
OverweightChildsSheet2.info()

# %% [code] Cell 35
OverweightChildsSheet2.isna().sum()

# %% [code] Cell 36
OverweightChildsSheet2["Country"].nunique()

# %% [code] Cell 37
OverweightChildsSheet2["Year"].nunique()

# %% [code] Cell 38
OverweightChildsCleaned = OverweightChildsSheet2.drop(columns=['Indicator', 
                                                               'WHO region',
                                                               'World bank income group',
                                                               'Sex','Comments','Value String','Value low','Value high'])

# %% [code] Cell 39
OverweightChildsCleaned.info()

# %% [code] Cell 40
# Sorting by columns "Country" and then "Time"
#SDGsDatsetCleaned.sort_values(by=['Time', 'Country Name'])

# %% [code] Cell 41
SDGsDatsetCleaned.info()

# %% [code] Cell 42
# Sorting by columns "Country" and then "Time"
#OverweightChildsCleaned.sort_values(by=['Country', 'Year'])

# %% [code] Cell 43
SDGsDatsetCleaned['Time'] = SDGsDatsetCleaned['Time'].astype(int)
#display(SDGsDatsetCleaned.dtypes)

# %% [code] Cell 44
SDGsDatsetCleaned.info()

# %% [code] Cell 45
SDGsDatsetCleaned = SDGsDatsetCleaned.drop(columns=['Country Code', 'Time Code'])

# %% [code] Cell 46
SDGsDatsetCleaned.info()

# %% [code] Cell 47
OverweightChildsCleaned.info()

# %% [code] Cell 48
OverweightChildsCleaned['Year'] = OverweightChildsCleaned['Year'].astype(int)
display(OverweightChildsCleaned.dtypes)

# %% [code] Cell 49
SDGsDatsetCleaned.rename(columns={'Country Name': 'Country','Time': 'Year'},inplace=True)
#SDGsDatsetCleaned.columns.tolist()

# %% [code] Cell 50
#OverweightChildsCleaned = OverweightChildsCleaned.drop(columns=['Time'])

OverweightChildsCleaned.columns.tolist()

# %% [code] Cell 51
# Merge the DataFrames
# merged = pd.merge(SDGDatasetCleaned, OverweightChildsCleaned, how='left', left_index=True,
#                   right_index=True)
# Merge the DataFrames
merged = pd.merge(SDGsDatsetCleaned, OverweightChildsCleaned, how='outer',
                  left_on=['Year', 'Country'],
                  right_on=['Year', 'Country'])
#print(merged)

# %% [code] Cell 52
merged.info()

# %% [code] Cell 53
#merged.columns.tolist()

# %% [code] Cell 54
#merged.head(25)

# %% [code] Cell 55
# Comparing the two DataFrames row by row
SDGDatasetCleanedCountryList=SDGsDatsetCleaned['Country'].unique()
print(SDGDatasetCleanedCountryList)

# %% [code] Cell 56
OverweightChildsCleanedCountryList = OverweightChildsCleaned['Country'].unique()
print(OverweightChildsCleanedCountryList)

# %% [code] Cell 57
difference = np.setdiff1d(OverweightChildsCleanedCountryList,SDGDatasetCleanedCountryList)
difference

# %% [code] Cell 58
ListofCountriesNotInOverweigthDs = np.setdiff1d(SDGDatasetCleanedCountryList,OverweightChildsCleanedCountryList)
#ListofCountriesNotInOverweigthDs

# %% [code] Cell 59
OverweightChildsCleanedCountryDataframe = pd.DataFrame(OverweightChildsCleanedCountryList, columns=['Country'])

#print(OverweightChildsCleanedCountryDataframe)
#print(type(OverweightChildsCleanedCountryDataframe))

# %% [code] Cell 60
SDGDatasetCleanedCountryListDataframe = pd.DataFrame(SDGDatasetCleanedCountryList, columns=['Country'])

#print(SDGDatasetCleanedCountryListDataframe)
#print(type(SDGDatasetCleanedCountryListDataframe))

# %% [code] Cell 61
df_all = SDGDatasetCleanedCountryListDataframe.merge(OverweightChildsCleanedCountryDataframe.drop_duplicates(), on=['Country'],
                   how='outer', indicator=True)
#df_all

# %% [code] Cell 62
resultsrightonly = df_all.loc[df_all["_merge"] == 'right_only']
resultsrightonly

# %% [code] Cell 63
resultslefttonly = df_all.loc[df_all["_merge"] == 'left_only']
#resultslefttonly

# %% [code] Cell 64
merged.info()

# %% [code] Cell 65
mergedDatasetCleanedRows = merged[~merged['Country'].isin(ListofCountriesNotInOverweigthDs)]
#print(mergedDatasetCleanedRows)

# %% [code] Cell 66
#mergedDatasetCleanedRows.columns.to_list()

# %% [code] Cell 67
mergedDatasetCleanedRows.rename(columns={'Value Numeric': 'overweight_percent'},inplace=True)
#mergedDatasetCleanedRows.columns.tolist()

# %% [code] Cell 68
mergedDatasetCleanedRows.head(5)

# %% [code] Cell 69
mergedDatasetCleanedRows.shape

# %% [code] Cell 70
#mergedDatasetCleanedRows.count().tail(3700)

# %% [code] Cell 71
mergedDatasetCleanedRows_missing = mergedDatasetCleanedRows.isna()
mergedDatasetCleanedRows_missing.head()

# %% [code] Cell 72
mergedDatasetCleanedRows_missing = mergedDatasetCleanedRows_missing.sum()
#mergedDatasetCleanedRows_missing

# %% [code] Cell 73
#mergedDatasetCleanedRows.isna().mean().round(4) * 100

# %% [code] Cell 74
mergedDatasetCleanedRows.info()

# %% [code] Cell 75
def compute_class(df):
    if (df['overweight_percent'] >=15) :
        return 'VERY_HIGH'
    elif (df['overweight_percent'] >= 10 and df['overweight_percent']<15) :
        return 'HIGH'
    elif (df['overweight_percent'] <10) and (df['overweight_percent'] >= 5):
        return 'MEDIUM'
    elif (df['overweight_percent'] >= 2.5 and df['overweight_percent']<5 ):
        return "LOW"
    elif (df['overweight_percent'] < 2.5):
        return "very_LOW"

# %% [code] Cell 76
mergedDatasetCleanedRows['overweight_percent'].dtype

# %% [code] Cell 77
mergedDatasetWithClassLabels = mergedDatasetCleanedRows.assign(Class_label=mergedDatasetCleanedRows.apply(compute_class, axis=1))

# %% [code] Cell 78
mergedDatasetWithClassLabels.head(5)

# %% [code] Cell 79
#mergedDatasetWithClassLabels.isna().sum()

# %% [code] Cell 80
dfWithNoNANValues = mergedDatasetWithClassLabels.columns[mergedDatasetWithClassLabels.isna().sum()==0]

# %% [code] Cell 81
dfWithNoNANValues.shape

# %% [code] Cell 82
ListofColumnsWithNoMissingValues=mergedDatasetWithClassLabels.columns[~mergedDatasetWithClassLabels.isnull().any()].tolist()

# %% [code] Cell 83
ListofColumnsWithNoMissingValues

# %% [code] Cell 84
ListofColumnsWithMissingValues=mergedDatasetWithClassLabels.columns[mergedDatasetWithClassLabels.isnull().any()].tolist()
#ListofColumnsWithMissingValues

# %% [code] Cell 85
mergedDatasetWithClassLabelsResult = mergedDatasetWithClassLabels.fillna(mergedDatasetWithClassLabels.groupby(['Country']).transform("mean"))

# %% [code] Cell 86
#mergedDatasetWithClassLabelsResult.head(25)

# %% [code] Cell 87
#mergedDatasetWithClassLabels.head(25)

# %% [code] Cell 88
#mergedDatasetWithClassLabelsResult.isna().groupby(mergedDatasetWithClassLabelsResult.Country).sum()

# %% [code] Cell 89
mergedDatasetWithClassLabelsResult.replace(np.nan, 0, inplace=True)

# %% [code] Cell 90
#mergedDatasetWithClassLabelsResult.isna().groupby(mergedDatasetWithClassLabelsResult.Country).sum()

# %% [code] Cell 91
mergedDatasetWithClassLabelsResult.describe()

# %% [code] Cell 92
# correlation the features 1-5 and overall score
corr=mergedDatasetWithClassLabelsResult.corr(method='pearson')

# %% [code] Cell 93
corr.loc[np.where(corr>0.8, 1, 0)==1].columns.tolist()

# %% [code] Cell 94
# Usage:
# e.g. print_highly_correlated(df=model, features=model.columns)

def print_highly_correlated(df, features, threshold=0.5):
    """Prints highly correlated features pairs in the data frame (helpful for feature engineering)"""
    corr_df = df[features].corr() # get correlations
    correlated_features = np.where(np.abs(corr_df) > threshold) # select ones above the abs threshold
    correlated_features = [(corr_df.iloc[x,y], x, y) for x, y in zip(*correlated_features) if x != y and x < y] # avoid duplication
    s_corr_list = sorted(correlated_features, key=lambda x: -abs(x[0])) # sort by correlation value

    if s_corr_list == []:
        print("There are no highly correlated features with correlation above", threshold)
    else:
        for v, i, j in s_corr_list:
            cols = df[features].columns
            print ("%s and %s = %.3f" % (corr_df.index[i], corr_df.columns[j], v))

# %% [code] Cell 95
 #print_highly_correlated(mergedDatasetWithClassLabelsResult,mergedDatasetWithClassLabelsResult.columns)

# %% [code] Cell 96
# #Using Pearson Correlation
# plt.figure(figsize=(25,25))
# cor = mergedDatasetWithClassLabelsResult.corr()
# sns.heatmap(cor, annot=True, cmap=plt.cm.Reds)
# plt.show()

# %% [code] Cell 97
#coeff = mergedDatasetWithClassLabelsResult.corr()
# 0.3 is used for illustration 
# replace with your actual value
#thresh = 0.8
#mask = coeff.abs().gt(thresh)
# or mask = coeff < thresh
#coeff.where(mask).stack()

# %% [code] Cell 98
mergedDatasetWithClassLabelsResult.head()

# %% [code] Cell 99
def argsort(x):
    return pd.Series(remove_self(x).sort_values(ascending=False).index)
def remove_self(x):
    return x.loc[x.index != x.name]
def avg_of(x, df):
    return df.loc[:, x].mean(axis=1)

# %% [code] Cell 100
corr = mergedDatasetWithClassLabelsResultWithoutCountry.corr()
df2 = corr.apply(argsort).head(5).apply(lambda x: avg_of(x, mergedDatasetWithClassLabelsResultWithoutCountry))
df2.head()

# %% [code] Cell 101
corr.loc[np.where(corr>0.8, 1, 0)==1].columns

# %% [code] Cell 102

# %% [code] Cell 103
import seaborn as sns
corr = mergedDatasetWithClassLabelsResult.corr()
kot = corr[corr>=.8]
plt.figure(figsize=(12,8))
sns.heatmap(kot, cmap="Reds")

# %% [code] Cell 104
corr_matrix = mergedDatasetWithClassLabelsResult.corr()['overweight_percent']

# %% [code] Cell 105
corr_matrix

# %% [code] Cell 106
bettercorrelation=corr_matrix[corr_matrix>=0.3]

# %% [code] Cell 107
bettercorrelation

# %% [code] Cell 108
bettercorrelation.values

# %% [code] Cell 109
import matplotlib.pyplot as plt
import seaborn as sns
plt.figure(figsize=(15,8))
sns.barplot(bettercorrelation.values, bettercorrelation.index)

# %% [code] Cell 110
import matplotlib.pyplot as plt
plt.plot(mergedDatasetWithClassLabelsResult['Country'], 
         mergedDatasetWithClassLabelsResult['overweight_percent'], label='Overweight Percent')

# %% [code] Cell 111

# %% [code] Cell 112

# %% [code] Cell 113
from sklearn import preprocessing

le = preprocessing.LabelEncoder()
le.fit(mergedDatasetWithClassLabelsResult.Class_label)
mergedDatasetWithClassLabelsResult['class_label_value'] = le.transform(mergedDatasetWithClassLabelsResult.Class_label)

# %% [code] Cell 114
mergedDatasetWithClassLabelsResult['class_label_value'].nunique()

# %% [code] Cell 115
mergedDatasetWithClassLabelsResult['overweight_percent'].corr(mergedDatasetWithClassLabelsResult['class_label_value'])

# %% [code] Cell 116
sns.displot(mergedDatasetWithClassLabelsResult, x="Class_label")

# %% [code] Cell 117
mergedDatasetWithClassLabelsResult.head()

# %% [code] Cell 118
sns.relplot(data=mergedDatasetWithClassLabelsResult, x="Year", y="overweight_percent", kind="line")

# %% [code] Cell 119
sns.relplot(
    data=mergedDatasetWithClassLabelsResult, kind="line",
    x="Year", y="overweight_percent",
    hue="Class_label", style="Class_label"
)

# %% [code] Cell 120
sns.relplot(
    data=mergedDatasetWithClassLabelsResult, kind="line",
    x="Year", y="overweight_percent", hue="Country",
    sort=True
)

# %% [code] Cell 121
sns.relplot(
    data=mergedDatasetWithClassLabelsResult, kind="line",
    x="Year", y="overweight_percent", hue="Country",
    col="Country",  height=3,
    estimator=None
)

# %% [code] Cell 122
from sklearn.decomposition import PCA
from sklearn.datasets import load_iris
import matplotlib.pyplot as plt

# %% [code] Cell 123
mergedDatasetWithClassLabelsResult.shape

# %% [code] Cell 124
datasetForPCAClass_label=mergedDatasetWithClassLabelsResult['Class_label']

# %% [code] Cell 125
datasetForPCAClass_label.shape

# %% [code] Cell 126
datasetForPCA = mergedDatasetWithClassLabelsResult.drop('Class_label', axis=1)

# %% [code] Cell 127
datasetForPCA.shape

# %% [code] Cell 128
mergedDatasetWithClassLabelsResult.tail()

# %% [code] Cell 129
datasetForPCA = mergedDatasetWithClassLabelsResult.drop(['class_label_value','Class_label','Country','Year'], axis=1)

# %% [code] Cell 130
features = datasetForPCA.columns

# %% [code] Cell 131
features

# %% [code] Cell 132
from sklearn.preprocessing import StandardScaler
x = mergedDatasetWithClassLabelsResult.loc[:, features].values
x = StandardScaler().fit_transform(x) # normalizing the features

# %% [code] Cell 133
x.shape

# %% [code] Cell 134
np.mean(x),np.std(x)

# %% [code] Cell 135
feat_cols = ['feature'+str(i) for i in range(x.shape[1])]
normalised_mergedDatasetWithClassLabelsResult = pd.DataFrame(x,columns=feat_cols)
normalised_mergedDatasetWithClassLabelsResult.tail()

# %% [code] Cell 136

# %% [code] Cell 137

# %% [code] Cell 138
from sklearn.decomposition import PCA
pca_mergedDatasetWithClassLabelsResult = PCA(n_components=5)
principalComponents_SDGDataset = pca_mergedDatasetWithClassLabelsResult.fit_transform(x)

# %% [code] Cell 139
principal_SDGDataset = pd.DataFrame(data = principalComponents_SDGDataset
             , columns = ['principal component 1', 'principal component 2','principal component 3',
                          'principal component 4','principal component 5'])

# %% [code] Cell 140
principal_SDGDataset.tail()

# %% [code] Cell 141
target_label = datasetForPCAClass_label.unique()
target_label

# %% [code] Cell 142
print('Explained variation per principal component: {}'
      .format(pca_mergedDatasetWithClassLabelsResult.explained_variance_ratio_))

# %% [code] Cell 143
from sklearn.decomposition import PCA
pca_mergedDatasetWithClassLabelsResult = PCA(n_components='mle')
principalComponents_SDGDataset = pca_mergedDatasetWithClassLabelsResult.fit_transform(x)

# %% [code] Cell 144
len(pca_mergedDatasetWithClassLabelsResult.explained_variance_ratio_)

# %% [code] Cell 145
print('Explained variation per principal component: {}'
      .format(pca_mergedDatasetWithClassLabelsResult.explained_variance_ratio_))

# %% [code] Cell 146
import plotly.express as px
from sklearn.decomposition import PCA

labels = {
    str(i): f"PC {i+1} ({var:.1f}%)"
    for i, var in enumerate(pca_mergedDatasetWithClassLabelsResult.explained_variance_ratio_ * 100)
}

fig = px.scatter_matrix(
    principalComponents_SDGDataset,
    labels=labels,
    dimensions=range(4),
    color=mergedDatasetWithClassLabelsResult["Class_label"]
)
fig.update_traces(diagonal_visible=False)
fig.show()

# %% [code] Cell 147
import plotly.express as px
from sklearn.decomposition import PCA

#x = mergedDatasetWithClassLabelsResult.loc[:, features].values
pca = PCA()
components = pca.fit_transform(mergedDatasetWithClassLabelsResult[features])
labels = {
    str(i): f"PC {i+1} ({var:.1f}%)"
    for i, var in enumerate(pca.explained_variance_ratio_ * 100)
}

fig = px.scatter_matrix(
    components,
    labels=labels,
    dimensions=range(8),
    color=mergedDatasetWithClassLabelsResult["Class_label"]
)
fig.update_traces(diagonal_visible=False)
fig.show()

# %% [code] Cell 148
n_components = 3
pca = PCA(n_components=n_components)
components = pca.fit_transform(mergedDatasetWithClassLabelsResult[features])
total_var = pca.explained_variance_ratio_.sum() * 100

labels = {str(i): f"PC {i+1}" for i in range(n_components)}
labels['color'] = 'Overweight Percent'

fig = px.scatter_matrix(
    components,
    color=mergedDatasetWithClassLabelsResult["Class_label"],
    dimensions=range(n_components),
    labels=labels,
    title=f'Total Explained Variance: {total_var:.2f}%',
)
fig.update_traces(diagonal_visible=False)
fig.show()

# %% [code] Cell 149
import plotly.express as px
from sklearn.decomposition import PCA

pca = PCA(n_components=2)
 
pca_features = pca.fit_transform(mergedDatasetWithClassLabelsResult[features])

fig = px.scatter(components, x=0, y=1, color=mergedDatasetWithClassLabelsResult['Class_label'])
fig.show()

# %% [code] Cell 150
# Perform PCA on Scaled Data
pca = PCA(n_components=2)
 
pca_features = pca.fit_transform(mergedDatasetWithClassLabelsResult[features])
 
# Principal components correlation coefficients
loadings = pca.components_
 
# Number of features before PCA
n_features = pca.n_features_
 
# Feature names before PCA
feature_names = features
 
# PC names
pc_list = [f'PC{i}' for i in list(range(1, n_features + 1))]
 
# Match PC names to loadings
pc_loadings = dict(zip(pc_list, loadings))
 
# Matrix of corr coefs between feature names and PCs
loadings_df = pd.DataFrame.from_dict(pc_loadings)
loadings_df['feature_names'] = feature_names
loadings_df = loadings_df.set_index('feature_names')
loadings_df

# %% [code] Cell 151
import matplotlib.pyplot as plt 
import numpy as np
import seaborn as sns
sns.set()
 
# Get the loadings of x and y axes
xs = loadings[0]
ys = loadings[1]
 
# Plot the loadings on a scatterplot
for i, varnames in enumerate(feature_names):
    plt.scatter(xs[i], ys[i], s=200)
    #plt.text(xs[i], ys[i], varnames)
 
# Define the axes
xticks = np.linspace(-0.8, 0.8, num=5)
yticks = np.linspace(-0.8, 0.8, num=5)
plt.xticks(xticks)
plt.yticks(yticks)
plt.xlabel('PC1')
plt.ylabel('PC2')
 
# Show plot
plt.title('2D Loading plot')
plt.show()

# %% [code] Cell 152
import matplotlib.pyplot as plt 
import numpy as np
 
# Get the loadings of x and y axes
xs = loadings[0]
ys = loadings[1]
 
# Plot the loadings on a scatterplot
for i, varnames in enumerate(feature_names):
    plt.scatter(xs[i], ys[i], s=200)
    plt.arrow(
        0, 0, # coordinates of arrow base
        xs[i], # length of the arrow along x
        ys[i], # length of the arrow along y
        color='r', 
        head_width=0.01
        )
    plt.text(xs[i], ys[i], varnames)
 
# Define the axes
xticks = np.linspace(-0.8, 0.8, num=5)
yticks = np.linspace(-0.8, 0.8, num=5)
plt.xticks(xticks)
plt.yticks(yticks)
plt.xlabel('PC1')
plt.ylabel('PC2')
 
# Show plot
plt.title('2D Loading plot with vectors')
plt.show()

# %% [code] Cell 153
pca = PCA(n_components=3)
  
# Fit and transform data
pca_features = pca.fit_transform(mergedDatasetWithClassLabelsResult[features])
# Create dataframe
pca_df = pd.DataFrame(
    data=pca_features, 
    columns=['PC1', 'PC2', 'PC3'])
  
# map target names to PCA features   
target_names = {
    0:'very_LOW',
    1:'LOW',
    2:'MEDIUM', 
    3:'HIGH',
    4:'VERY_HIGH'
}
  
# Apply the target names
pca_df['target'] = mergedDatasetWithClassLabelsResult["Class_label"]
pca_df['target'] = pca_df['target'].map(target_names)
  
# # Feature names before PCA
feature_names = features
 
# Create the scaled PCA dataframe
pca_df_scaled = pca_df.copy()
  
scaler_df = pca_df[['PC1', 'PC2', 'PC3']]
scaler = 1 / (scaler_df.max() - scaler_df.min())
  
for index in scaler.index:
    pca_df_scaled[index] *= scaler[index]
  
# Initialize the 3D graph
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
  
# Define scaled features as arrays
xdata = pca_df_scaled['PC1']
ydata = pca_df_scaled['PC2']
zdata = pca_df_scaled['PC3']
  
# Plot 3D scatterplot of PCA
ax.scatter3D(
    xdata, 
    ydata, 
    zdata, 
    c=zdata, 
    cmap='Greens', 
    alpha=0.5)
  
# Define the x, y, z variables
loadings = pca.components_
xs = loadings[0]
ys = loadings[1]
zs = loadings[2]
  
# Plot the loadings
for i, varnames in enumerate(feature_names):
    ax.scatter(xs[i], ys[i], zs[i], s=200)
#     ax.text(
#         xs[i] + 0.1, 
#         ys[i] + 0.1, 
#         zs[i] + 0.1, 
#         varnames)
  
# Plot the arrows
x_arr = np.zeros(len(loadings[0]))
y_arr = z_arr = x_arr
ax.quiver(x_arr, y_arr, z_arr, xs, ys, zs)
  
# Plot title of graph
plt.title(f'3D Biplot of SDG Dataset')
  
# Plot x, y, z labels
ax.set_xlabel('Principal component 1', rotation=150)
ax.set_ylabel('Principal component 2')
ax.set_zlabel('Principal component 3', rotation=60)
  
plt.show()

# %% [code] Cell 154
import plotly.express as px
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.datasets import load_diabetes



pca = PCA()
pca.fit(mergedDatasetWithClassLabelsResult[features])
exp_var_cumul = np.cumsum(pca.explained_variance_ratio_)

px.area(
    x=range(1, exp_var_cumul.shape[0] + 1),
    y=exp_var_cumul,
    labels={"x": "# Components", "y": "Explained Variance"}
)

# %% [code] Cell 155
mergedDatasetWithClassLabelsResult.shape

# %% [code] Cell 156
mergedDatasetWithClassLabelsResult['class_label_value'].shape

# %% [code] Cell 157
from sklearn.model_selection import train_test_split
X_datasetForML = mergedDatasetWithClassLabelsResult.drop(['class_label_value','Class_label','Country','Year'], axis=1)
Y_dataLabelsForML = mergedDatasetWithClassLabelsResult['class_label_value']
X_train_SDG, X_test, y_train_SDG, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size=0.2, random_state=42)
# X_val_SDG, X_test_SDG, y_val_SDG, y_test_SDG = train_test_split(X_test, y_test, test_size=0.5, random_state=42)

# %% [code] Cell 158
from sklearn.decomposition import PCA
# Make an instance of the Model
pca_dataset = PCA(n_components=3)

pca_dataset.fit(X_train_SDG)

X_pca_train_dataset = pca_dataset.transform(X_train_SDG)
X_pca_test_dataset = pca_dataset.transform(X_test)

# %% [code] Cell 159
from numpy import mean
from numpy import std
from sklearn.datasets import make_classification
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.linear_model import LogisticRegression
# define the multinomial logistic regression model
model = LogisticRegression(multi_class='multinomial', solver='lbfgs')

# %% [code] Cell 160
# define the model evaluation procedure
cv = RepeatedStratifiedKFold(n_splits=10, n_repeats=3, random_state=1)
# evaluate the model and collect the scores
n_scores = cross_val_score(model, X_pca_train_dataset, y_train_SDG, scoring='accuracy', cv=cv, n_jobs=-1)
# report the model performance
print('Mean Accuracy: %.3f (%.3f)' % (mean(n_scores), std(n_scores)))

# %% [code] Cell 161
# define the multinomial logistic regression model with a default penalty
LogisticRegression(multi_class='multinomial', solver='lbfgs', penalty='l2', C=1.0)

# %% [code] Cell 162
# tune regularization for multinomial logistic regression
from numpy import mean
from numpy import std
from sklearn.datasets import make_classification
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.linear_model import LogisticRegression
from matplotlib import pyplot



# get a list of models to evaluate
def get_models():
    models = dict()
    for p in [0.00001, 0.0001, 0.001, 0.01, 0.1, 1.0]:
        # create name for model
        key = '%.5f' % p
        # turn off penalty in some cases
        if p == 0.0:
            # no penalty in this case
            models[key] = LogisticRegression(multi_class='multinomial', solver='lbfgs', penalty='none')
        else:
            models[key] = LogisticRegression(multi_class='multinomial', solver='lbfgs', penalty='l2', C=p)
    return models

# evaluate a give model using cross-validation
def evaluate_model(model, X, y):
    # define the evaluation procedure
    cv = RepeatedStratifiedKFold(n_splits=10, n_repeats=3, random_state=1)
    # evaluate the model
    scores = cross_val_score(model, X, y, scoring='accuracy', cv=cv, n_jobs=-1)
    return scores

# define dataset
X = X_pca_train_dataset
y = y_train_SDG
# get the models to evaluate
models = get_models()
# evaluate the models and store results
results, names = list(), list()
for name, model in models.items():
    # evaluate the model and collect the scores
    scores = evaluate_model(model, X, y)
    # store the results
    results.append(scores)
    names.append(name)
    # summarize progress along the way
    print('>%s %.3f (%.3f)' % (name, mean(scores), std(scores)))
# plot model performance for comparison
pyplot.boxplot(results, labels=names, showmeans=True)
pyplot.show()

# %% [code] Cell 163
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score



# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size=0.2, random_state=42)

# Standardize features (optional but recommended)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Number of classes
num_classes = len(np.unique(y_train))

# Add bias term to feature matrix
X_train_bias = np.hstack((X_train, np.ones((X_train.shape[0], 1))))
X_test_bias = np.hstack((X_test, np.ones((X_test.shape[0], 1))))

# Initialize weights randomly
num_features = X_train_bias.shape[1]
weights = np.random.randn(num_features, num_classes)

# Training parameters
learning_rate = 0.01
num_epochs = 1000

# Training loop
for epoch in range(num_epochs):
    # Compute logits (linear combinations)
    logits = X_train_bias.dot(weights)
    
    # Apply softmax function to logits
    exp_logits = np.exp(logits)
    softmax_probs = exp_logits / np.sum(exp_logits, axis=1, keepdims=True)
    
    # Compute gradient of cross-entropy loss with respect to weights
    gradients = X_train_bias.T.dot(softmax_probs - np.eye(num_classes)[y_train])
    
    # Update weights
    weights -= learning_rate * gradients
    
# Predictions
test_logits = X_test_bias.dot(weights)
test_softmax_probs = np.exp(test_logits) / np.sum(np.exp(test_logits), axis=1, keepdims=True)
y_pred = np.argmax(test_softmax_probs, axis=1)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2f}")

# %% [code] Cell 164
X_datasetForML = mergedDatasetWithClassLabelsResult.drop(['class_label_value','Class_label',
                                                          'Country','Year','overweight_percent'], axis=1)
Y_dataLabelsForML = mergedDatasetWithClassLabelsResult['class_label_value']

# %% [code] Cell 165
X_datasetForML = mergedDatasetWithClassLabelsResult.drop(['class_label_value','Class_label',
                                                          'Country','Year','overweight_percent'], axis=1)
Y_dataLabelsForML = mergedDatasetWithClassLabelsResult['class_label_value']
pca = PCA(n_components=3)
X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size = 0.30, random_state = True)
# Fit a Decision Tree Classifier on the non-PCA-transformed dataset
original_tree = DecisionTreeClassifier(random_state=42)
original_tree.fit(X_train, y_train)

# Predictions on the original dataset
original_predictions = original_tree.predict(X_test)

# %% [code] Cell 166
# Finding the optimal number of PCA components using the elbow method
pca = PCA()
pca.fit(X_train)

explained_variance = pca.explained_variance_ratio_
cumulative_explained_variance = np.cumsum(explained_variance)

# Plot explained variance
plt.plot(range(1, len(cumulative_explained_variance) + 1), cumulative_explained_variance, marker='o')
plt.xlabel('Number of Components')
plt.ylabel('Cumulative Explained Variance')
plt.title('PCA Explained Variance')
plt.grid()
plt.show()

# Determine the optimal number of components (elbow point)
optimal_num_components = np.where(cumulative_explained_variance >= 0.99999)[0][0] + 1

print(f"Optimal number of PCA components: {optimal_num_components}")

# %% [code] Cell 167
from sklearn.preprocessing import StandardScaler
X_datasetForML = mergedDatasetWithClassLabelsResult.drop(['class_label_value','Class_label',
                                                          'Country','Year','overweight_percent'], axis=1)
Y_dataLabelsForML = mergedDatasetWithClassLabelsResult['class_label_value']
X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size = 0.30, random_state = True)
sc = StandardScaler()
sc_X_train = sc.fit_transform(X_train)
sc_X_test = sc.transform(X_test)

# %% [code] Cell 168
from sklearn.decomposition import PCA

pca = PCA(n_components=5)
pca_X_train = pca.fit_transform(sc_X_train)
pca_X_test = pca.transform(sc_X_test)

# %% [code] Cell 169
# Fit a Decision Tree Classifier on the PCA-transformed dataset
pca_tree = DecisionTreeClassifier(criterion = 'entropy', random_state = 0,max_depth=20)
pca_tree.fit(pca_X_train, y_train)

# Predictions on the PCA-transformed dataset
y_pred = pca_tree.predict(pca_X_test)

# %% [code] Cell 170
from sklearn.metrics import confusion_matrix
from sklearn.metrics import accuracy_score

cm = confusion_matrix(y_test, y_pred)
print(cm)
print(f"'Accuracy' + {accuracy_score(y_test,y_pred):.4f}")

# %% [code] Cell 171
# Classification report
print(f'Classification Report: \n{classification_report(y_test, y_pred)}')

# %% [code] Cell 172
#Plotting the confusion matrix
plt.figure(figsize=(5,4))
sns.heatmap(cm, annot=True)
plt.title('Confusion Matrix')
plt.ylabel('Actal Values')
plt.xlabel('Predicted Values')
plt.show()

# %% [code] Cell 173

# %% [code] Cell 174
# Apply PCA with the optimal number of components
pca = PCA(n_components=optimal_num_components, svd_solver="full")
X_train_pca = pca.fit_transform(X_train)
X_test_pca = pca.transform(X_test)

# Fit a Decision Tree Classifier on the PCA-transformed dataset
pca_tree = DecisionTreeClassifier(random_state=42)
pca_tree.fit(X_train_pca, y_train)

# Predictions on the PCA-transformed dataset
pca_predictions = pca_tree.predict(X_test_pca)

# %% [code] Cell 175
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
# Confusion matrix
pca_cm = confusion_matrix(y_test, pca_predictions)

# Precision and Recall scores for the original dataset
# original_precision = precision_score(y_test, original_predictions)
# original_recall = recall_score(y_test, original_predictions)
original_accuracy = accuracy_score(y_test, original_predictions)

# Precision and Recall scores
# pca_precision = precision_score(y_test, pca_predictions)
# pca_recall = recall_score(y_test, pca_predictions)
pca_accuracy = accuracy_score(y_test, pca_predictions)

# Output precision and recall scores
print(f"Original Dataset - , Accuracy: {original_accuracy:.4f}")
print(f"PCA-Transformed Dataset - , Accuracy: {pca_accuracy:.4f}")

# %% [code] Cell 176

# %% [code] Cell 177

# %% [code] Cell 178
X_datasetForML.shape

# %% [code] Cell 179
Y_dataLabelsForML.shape

# %% [code] Cell 180
X_datasetForML = mergedDatasetWithClassLabelsResult.drop(['class_label_value','Class_label',
                                                          'Country','Year','overweight_percent'], axis=1)
Y_dataLabelsForML = mergedDatasetWithClassLabelsResult['class_label_value']
pca = PCA(n_components=3)
X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size = 0.30, random_state = True)
PCA_X_train = pca.fit_transform(X_train)
PCA_X_test = pca.fit_transform(X_test)

# %% [code] Cell 181
from sklearn.tree import DecisionTreeClassifier
decision_tree = DecisionTreeClassifier()
decision_tree.fit(PCA_X_train,y_train)
Ypred1 = decision_tree.predict(PCA_X_test).astype(int)
acc_decision_tree = decision_tree.score(PCA_X_train,y_train) 
print(acc_decision_tree)

# %% [code] Cell 182
#Accuracy
print('Accuracy Score:', accuracy_score(y_test, Ypred1))

# %% [code] Cell 183
# Classification report
print(f'Classification Report: \n{classification_report(y_test, Ypred1)}')

# %% [code] Cell 184
# def plot_tree_prediction(data,Y, model=DecisionTreeClassifier(random_state=34)):
#     tree = model
#     y = Y
#     train = data

#     tree.fit(train, y)
    
#     fig, ax = plt.subplots(1, 2, figsize=(15, 6))
    
#     ax[0].scatter(x=data[data.target==0][data.columns[0]], 
#                   y=data[data.target==0][data.columns[1]], 
#                   alpha=0.7, label='y=0')
#     ax[0].scatter(x=data[data.target==1][data.columns[0]], 
#                   y=data[data.target==1][data.columns[1]], 
#                   alpha=0.7, label='y=1')
#     ax[0].legend()
#     ax[0].set_title('Original data', fontsize=14)
#     ax[0].set_ylabel(data.columns[0])
#     ax[0].set_xlabel(data.columns[1])
    
#     plot_step = 0.02

#     x_min, x_max = train[train.columns[0]].min() - 1, train[train.columns[0]].max() + 1
#     y_min, y_max = train[train.columns[1]].min() - 1, train[train.columns[1]].max() + 1
#     xx, yy = np.meshgrid(np.arange(x_min, x_max, plot_step),
#                          np.arange(y_min, y_max, plot_step))

#     Z = tree.predict(pd.DataFrame(np.c_[xx.ravel(), yy.ravel()], columns=train.columns))
#     Z = Z.reshape(xx.shape)
#     ax[1].contourf(xx, yy, Z, cmap=plt.cm.RdYlBu)
    
#     to_plot = train   # placeholder for other versions    

#     ax[1].scatter(x=to_plot[data.target==0][to_plot.columns[0]], 
#                   y=to_plot[data.target==0][to_plot.columns[1]], 
#                   alpha=0.5, color='k', label='y=0')
#     ax[1].scatter(x=to_plot[data.target==1][to_plot.columns[0]], 
#                   y=to_plot[data.target==1][to_plot.columns[1]], 
#                   alpha=0.5, color='w', label='y=1')
#     ax[1].legend()
#     ax[1].set_title(f'Tree-based model predictions', fontsize=14)
#     plt.show()

# %% [code] Cell 185
#plot_tree_prediction(X_datasetForML,Y_dataLabelsForML)

# %% [code] Cell 186
from sklearn.tree import DecisionTreeClassifier
X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size = 0.30, random_state = True)
decision_tree = DecisionTreeClassifier()
decision_tree.fit(X_train,y_train)
Y_Pred = decision_tree.predict(X_test)
acc_decision_tree = decision_tree.score(Y_Pred,y_test) 
print(acc_decision_tree)
#print("Accuracy:",metrics.accuracy_score(Y_Pred,y_test))

# %% [code] Cell 187

# %% [code] Cell 188
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import seaborn as sns
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn import metrics
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import precision_recall_curve
from sklearn.metrics import confusion_matrix
from sklearn.metrics import f1_score
# Split data into test/train set
X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size = 0.30, random_state = True)
# Scale dataset
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

# %% [code] Cell 189
from sklearn import metrics
# Decision Tree Classification
classifier = DecisionTreeClassifier(criterion = 'entropy', random_state = 0,max_depth=20)
classifier.fit(X_train, y_train)
#prediction
y_pred = classifier.predict(X_test)
#Accuracy
print('Accuracy Score:', metrics.accuracy_score(y_test,y_pred))

# %% [code] Cell 190
cm = confusion_matrix(y_test, y_pred)
print(cm)

# %% [code] Cell 191
#Plotting the confusion matrix
plt.figure(figsize=(5,4))
sns.heatmap(cm, annot=True)
plt.title('Confusion Matrix')
plt.ylabel('Actal Values')
plt.xlabel('Predicted Values')
plt.show()

# %% [code] Cell 192
#Accuracy
print('Accuracy Score:', metrics.accuracy_score(y_test,y_pred))

# %% [code] Cell 193
# x_train = X_datasetForML[701:3700]
# x_test = X_datasetForML[0:700]
# y_train = Y_dataLabelsForML[701:3700]
# y_test = Y_dataLabelsForML[0:700]

# %% [code] Cell 194
# Classification report
print(f'Classification Report: \n{classification_report(y_test, y_pred)}')

# %% [code] Cell 195
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.multiclass import OneVsRestClassifier
from sklearn.metrics import precision_recall_curve, roc_curve
from sklearn.preprocessing import label_binarize

import matplotlib.pyplot as plt
#%matplotlib inline


y = Y_dataLabelsForML
y = y.astype(np.uint8)
n_classes = len(set(y))

# #Y = label_binarize(y, classes=[*range(n_classes)])

X_train, X_test, y_train, y_test = train_test_split(X_datasetForML,
                                                     y,
                                                     test_size=0.33)
rf = RandomForestClassifier(n_estimators=80, max_depth=20)
rf.fit(X_train, y_train)
y_pred = rf.predict(X_test)
from sklearn import metrics  
print()
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# %% [code] Cell 196

# %% [code] Cell 197

# %% [code] Cell 198
# Classification report
print(f'Classification Report: \n{classification_report(y_test, y_pred)}')

# %% [code] Cell 199

# %% [code] Cell 200

# %% [code] Cell 201
# from sklearn.datasets import fetch_openml
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.multiclass import OneVsRestClassifier
# from sklearn.metrics import precision_recall_curve, roc_curve
# from sklearn.preprocessing import label_binarize

# import matplotlib.pyplot as plt
# #%matplotlib inline

# y = Y_dataLabelsForML
# y = y.astype(np.uint8)
# n_classes = len(set(y))

# X_train, X_test, y_train, y_test = train_test_split(X_datasetForML,
#                                                      y,
#                                                      test_size=0.33)
# sc = StandardScaler()
# sc_X_train = sc.fit_transform(X_train)
# sc_X_test = sc.transform(X_test)
# pca = PCA(n_components=35)
# pca_X_train = pca.fit_transform(sc_X_train)
# pca_X_test = pca.transform(sc_X_test)

# rf = RandomForestClassifier(n_estimators=80, max_depth=15)
# rf.fit(pca_X_train, y_train)
# y_pred = rf.predict(pca_X_test)
# accuracy = accuracy_score(y_test, y_pred)
# print("Accuracy:", accuracy)

# %% [code] Cell 202

# %% [code] Cell 203

# %% [code] Cell 204

# %% [code] Cell 205
from sklearn.model_selection import RandomizedSearchCV
# Number of trees in random forest
n_estimators = [int(x) for x in np.linspace(start = 200, stop = 2000, num = 10)]
# Number of features to consider at every split
max_features = ['auto', 'sqrt']
# Maximum number of levels in tree
max_depth = [int(x) for x in np.linspace(10, 110, num = 11)]
max_depth.append(None)
# Minimum number of samples required to split a node
min_samples_split = [2, 5, 10]
# Minimum number of samples required at each leaf node
min_samples_leaf = [1, 2, 4]
# Method of selecting samples for training each tree
bootstrap = [True, False]
# Create the random grid
random_grid = {'n_estimators': n_estimators,
               'max_features': max_features,
               'max_depth': max_depth,
               'min_samples_split': min_samples_split,
               'min_samples_leaf': min_samples_leaf,
               'bootstrap': bootstrap}
print(random_grid)

# %% [code] Cell 206
# Use the random grid to search for best hyperparameters
# First create the base model to tune
rf = RandomForestClassifier()
# Random search of parameters, using 3 fold cross validation, 
# search across 100 different combinations, and use all available cores
rf_random = RandomizedSearchCV(estimator = rf, param_distributions = random_grid, n_iter = 100, 
                               cv = 3, verbose=2, random_state=42, n_jobs = -1)
# Fit the random search model
rf_random.fit(X_train, y_train)

# %% [code] Cell 207
rf_random.best_params_

# %% [code] Cell 208
rf_random.best_estimator_

# %% [code] Cell 209
X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size = 0.30, random_state = True)

randForest=RandomForestClassifier(n_estimators= 1400,min_samples_split= 2,min_samples_leaf= 1,
                                  max_features= 'auto',max_depth=40,bootstrap=False)
randForest.fit(X_train, y_train)
randForest_y_predictions = randForest.predict(X_test)
accuracy = accuracy_score(y_test, randForest_y_predictions)
print('Model Performance')
print("Accuracy:", accuracy)

# %% [code] Cell 210
# Classification report
print(f'Classification Report: \n{classification_report(y_test, randForest_y_predictions)}')

# %% [code] Cell 211
y_score_predictions = randForest.predict_proba(X_test)
y_score_predictions

# %% [code] Cell 212
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.multiclass import OneVsRestClassifier
from sklearn.metrics import precision_recall_curve, roc_curve
from sklearn.preprocessing import label_binarize

import matplotlib.pyplot as plt
#%matplotlib inline


y = Y_dataLabelsForML
y = y.astype(np.uint8)
n_classes = len(set(y))

Y = label_binarize(y, classes=[*range(n_classes)])

X_train, X_test, y_train, y_test = train_test_split(X_datasetForML,
                                                     Y,
                                                     test_size=0.33)

clf = OneVsRestClassifier(RandomForestClassifier(n_estimators= 1400,min_samples_split= 2,min_samples_leaf= 1,
                                  max_features= 'auto',max_depth=40,bootstrap=False))
clf.fit(X_train, y_train)

y_score = clf.predict_proba(X_test)

# %% [code] Cell 213
y_pre = clf.predict(X_test)
accuracy = accuracy_score(y_test, y_pre)
print('Model Performance')
print("Accuracy:", accuracy)

# %% [code] Cell 214
# precision recall curve
precision = dict()
recall = dict()
for i in range(n_classes):
    precision[i], recall[i], _ = precision_recall_curve(y_test[:, i],
                                                        y_score[:, i])
    plt.plot(recall[i], precision[i], lw=2, label='class {}'.format(i))
    
plt.xlabel("recall")
plt.ylabel("precision")
plt.legend(loc="best")
plt.title("precision vs. recall curve")
plt.show()

# %% [code] Cell 215
# roc curve
fpr = dict()
tpr = dict()

for i in range(n_classes):
    fpr[i], tpr[i], _ = roc_curve(y_test[:, i],
                                  y_score[:, i])
    plt.plot(fpr[i], tpr[i], lw=2, label='class {}'.format(i))

plt.xlabel("false positive rate")
plt.ylabel("true positive rate")
plt.legend(loc="best")
plt.title("ROC curve")
plt.show()

# %% [code] Cell 216
def evaluate(model, test_features, test_labels):
    y_predictions = model.predict(test_features)
    y_score_predictions = model.predict_proba(test_features)
    accuracy = accuracy_score(test_labels, y_predictions)
    print('Model Performance')
    print("Accuracy:", accuracy)

# %% [code] Cell 217
best_random = rf_random.best_estimator_
y_predictions = best_random.predict(X_test)
accuracy = accuracy_score(y_test, y_predictions)
print('Model Performance')
print("Accuracy:", accuracy)

#predictions = evaluate(best_random, X_test, y_test)

# %% [code] Cell 218
# precision recall curve
y = Y_dataLabelsForML
y = y.astype(np.uint8)
n_classes = len(set(y))
precision = dict()
recall = dict()
for i in range(n_classes):
    precision[i], recall[i], _ = precision_recall_curve(y_test[:, i],
                                                        y_score[:, i])
    plt.plot(recall[i], precision[i], lw=2, label='class {}'.format(i))
    
plt.xlabel("recall")
plt.ylabel("precision")
plt.legend(loc="best")
plt.title("precision vs. recall curve")
plt.show()

# %% [code] Cell 219

# %% [code] Cell 220
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.multiclass import OneVsRestClassifier
from sklearn.metrics import precision_recall_curve, roc_curve
from sklearn.preprocessing import label_binarize

import matplotlib.pyplot as plt
#%matplotlib inline


y = Y_dataLabelsForML
y = y.astype(np.uint8)
n_classes = len(set(y))

Y = label_binarize(y, classes=[*range(n_classes)])

X_train, X_test, y_train, y_test = train_test_split(X_datasetForML,
                                                     Y,
                                                     test_size=0.33)

clf = OneVsRestClassifier(RandomForestClassifier(n_estimators=600,
                             max_depth=60,bootstrap=False,min_samples_split=5, min_samples_leaf=1, max_features='sqrt'
                             ))
clf.fit(X_train, y_train)

y_score = clf.predict_proba(X_test)
# n_estimators:600, min_samples_split:5, min_samples_leaf:1, max_features:'sqrt', max_depth:60, bootstrap:False

# %% [code] Cell 221
ypredictions = clf.predict(X_test)
   
accuracy = accuracy_score(y_test, ypredictions)
print('Model Performance')
print("Accuracy:", accuracy)

# %% [code] Cell 222
# precision recall curve
precision = dict()
recall = dict()
for i in range(n_classes):
    precision[i], recall[i], _ = precision_recall_curve(y_test[:, i],
                                                        y_score[:, i])
    plt.plot(recall[i], precision[i], lw=2, label='class {}'.format(i))
    
plt.xlabel("recall")
plt.ylabel("precision")
plt.legend(loc="best")
plt.title("precision vs. recall curve")
plt.show()

# %% [code] Cell 223
# roc curve
fpr = dict()
tpr = dict()

for i in range(n_classes):
    fpr[i], tpr[i], _ = roc_curve(y_test[:, i],
                                  y_score[:, i])
    plt.plot(fpr[i], tpr[i], lw=2, label='class {}'.format(i))

plt.xlabel("false positive rate")
plt.ylabel("true positive rate")
plt.legend(loc="best")
plt.title("ROC curve")
plt.show()

# %% [code] Cell 224
X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size=0.33, random_state=125)

# %% [code] Cell 225
from sklearn.naive_bayes import GaussianNB
nb = GaussianNB()
nb.fit(X_train, y_train)

# %% [code] Cell 226
print("Naive Bayes score: ",nb.score(X_test, y_test))

# %% [code] Cell 227
from sklearn import decomposition, datasets
from sklearn import neighbors
from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV, cross_val_score
from sklearn.preprocessing import StandardScaler

# %% [code] Cell 228
X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size=0.33, random_state=125)

# %% [code] Cell 229
std_slc = StandardScaler()

# %% [code] Cell 230
pca = decomposition.PCA()

# %% [code] Cell 231
# KNN = neighbors.KNeighborsClassifier()
# pipe = Pipeline(steps=[("std_slc", std_slc),
#                            ("pca", pca),
#                            ("KNN", KNN)])
# n_components = list(range(1,X_datasetForML.shape[1]+1,1))
# n_neighbors = [2, 3, 5, 10]
# algorithm = ["auto",  "ball_tree", "kd_tree", "brute"]
# parameters = dict(pca__n_components=n_components,
#                       KNN__n_neighbors=n_neighbors,
#                       KNN__algorithm=algorithm)

# %% [code] Cell 232
# clf = GridSearchCV(pipe, parameters)
# clf.fit(X_datasetForML, Y_dataLabelsForML)

# %% [code] Cell 233
# print("Best Number Of Components:", clf.best_estimator_.get_params()["pca__n_components"])
# print(); print(clf.best_estimator_.get_params()["KNN"])
# CV_Result = cross_val_score(clf, X_datasetForML, Y_dataLabelsForML, cv=3, n_jobs=-1, scoring="accuracy", verbose=1)
# print(); print(CV_Result)
# print(); print(CV_Result.mean())
# print(); print(CV_Result.std())

# %% [code] Cell 234
# MinMaxScaler = preprocessing.MinMaxScaler()
# X_data_minmax = MinMaxScaler.fit_transform(X_datasetForML)
# data = pd.DataFrame(X_data_minmax,columns=X_datasetForML.columns)
# data.head()

# %% [code] Cell 235
# from sklearn.neighbors import KNeighborsClassifier
# from scipy.spatial import distance   
# X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size=0.33, random_state=125)
# knn_clf=KNeighborsClassifier()
# knn_clf.fit(X_train,y_train)
# ypred=knn_clf.predict(X_test) #These are the predicted output values

# %% [code] Cell 236
# from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# result = confusion_matrix(y_test, ypred)
# print("Confusion Matrix:")
# print(result)
# result1 = classification_report(y_test, ypred)
# print("Classification Report:",)
# print (result1)
# result2 = accuracy_score(y_test,ypred)
# print("Accuracy:",result2)

# %% [code] Cell 237
# #List Hyperparameters that we want to tune.
# leaf_size = list(range(1,50))
# n_neighbors = list(range(1,30))
# p=[1,2]
# #Convert to dictionary
# hyperparameters = dict(leaf_size=leaf_size, n_neighbors=n_neighbors, p=p)
# #Create new KNN object
# knn_2 = KNeighborsClassifier()
# #Use GridSearch
# clf = GridSearchCV(knn_2, hyperparameters, cv=10)
# #Fit the model
# best_model = clf.fit(X_datasetForML, Y_dataLabelsForML)
# #Print The value of best Hyperparameters
# print('Best leaf_size:', best_model.best_estimator_.get_params()['leaf_size'])
# print('Best p:', best_model.best_estimator_.get_params()['p'])
# print('Best n_neighbors:', best_model.best_estimator_.get_params()['n_neighbors'])

# %% [code] Cell 238
# from sklearn import svm
# X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size=0.33, random_state=125)

# svm_clf=svm.SVC(kernel="linear").fit(X_train,y_train)
# svm_clf.score(X_test,y_test)

# %% [code] Cell 239
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)
SDGsDatset = pd.read_excel('E:/my laptop things from sipli/children overweight selected things/'
                           'P_Data_Extract_From_Sustainable_Development_Goals.xlsx');
OverweightChilds = pd.ExcelFile('E:/my laptop things from sipli/children overweight selected things/'
                                'Overweigthprevelence child malnutrition dataset.xlsx')
OverweightChildsSheet2 = pd.read_excel(OverweightChilds, 'Data')
SDGsDatset.drop(SDGsDatset.tail(5).index,inplace=True)
# replace string "..." value with NaN
SDGsDatset.replace('..', np.nan, inplace=True)
SDGsDatset.replace('...', np.nan, inplace=True)
SDGsDatsetCleaned = SDGsDatset.loc[:, SDGsDatset.isna().mean() < .8]
OverweightChildsCleaned = OverweightChildsSheet2.drop(columns=['Indicator', 
                                                               'WHO region',
                                                               'World bank income group',
                                                               'Sex','Comments','Value String','Value low','Value high'])
# Sorting by columns "Country" and then "Time"
SDGsDatsetCleaned.sort_values(by=['Time', 'Country Name'])
# Sorting by columns "Country" and then "Time"
OverweightChildsCleaned.sort_values(by=['Country', 'Year'])
SDGsDatsetCleaned['Time'] = SDGsDatsetCleaned['Time'].astype(int)
SDGsDatsetCleaned = SDGsDatsetCleaned.drop(columns=['Country Code', 'Time Code'])
OverweightChildsCleaned['Year'] = OverweightChildsCleaned['Year'].astype(int)
SDGsDatsetCleaned.rename(columns={'Country Name': 'Country','Time': 'Year'},inplace=True)
merged = pd.merge(SDGsDatsetCleaned, OverweightChildsCleaned, how='outer',
                  left_on=['Year', 'Country'],
                  right_on=['Year', 'Country'])

# %% [code] Cell 240
merged.head(25)

# %% [code] Cell 241
SDGDatasetCleanedCountryList=SDGsDatsetCleaned['Country'].unique()
OverweightChildsCleanedCountryList = OverweightChildsCleaned['Country'].unique()
ListofCountriesNotInOverweigthDs = np.setdiff1d(SDGDatasetCleanedCountryList,OverweightChildsCleanedCountryList)
OverweightChildsCleanedCountryDataframe = pd.DataFrame(OverweightChildsCleanedCountryList, columns=['Country'])
SDGDatasetCleanedCountryListDataframe = pd.DataFrame(SDGDatasetCleanedCountryList, columns=['Country'])
mergedDatasetCleanedRows = merged[~merged['Country'].isin(ListofCountriesNotInOverweigthDs)]
print(mergedDatasetCleanedRows)
mergedDatasetCleanedRows.rename(columns={'Value Numeric': 'overweight_percent'},inplace=True)

# %% [code] Cell 242
def compute_class(df):
    if (df['overweight_percent'] >=15) :
        return 'VERY_HIGH'
    elif (df['overweight_percent'] >= 10 and df['overweight_percent']<15) :
        return 'HIGH'
    elif (df['overweight_percent'] <10) and (df['overweight_percent'] >= 5):
        return 'MEDIUM'
    elif (df['overweight_percent'] >= 2.5 and df['overweight_percent']<5 ):
        return "LOW"
    elif (df['overweight_percent'] < 2.5):
        return "very_LOW"

# %% [code] Cell 243
mergedDatasetWithClassLabels = mergedDatasetCleanedRows.assign(Class_label=mergedDatasetCleanedRows.apply(compute_class, axis=1))

# %% [code] Cell 244
mergedDatasetWithClassLabelsResult = mergedDatasetWithClassLabels.fillna(mergedDatasetWithClassLabels.groupby(['Country']).transform("mean"))

# %% [code] Cell 245
mergedDatasetWithClassLabelsResult.isna().groupby(mergedDatasetWithClassLabelsResult.Country).sum()

# %% [code] Cell 246
mergedDatasetWithClassLabelsResult.replace(np.nan, 0, inplace=True)

# %% [code] Cell 247
from sklearn import preprocessing

le = preprocessing.LabelEncoder()
le.fit(mergedDatasetWithClassLabelsResult.Class_label)
mergedDatasetWithClassLabelsResult['class_label_value'] = le.transform(mergedDatasetWithClassLabelsResult.Class_label)

# %% [code] Cell 248

# %% [code] Cell 249
from sklearn.model_selection import train_test_split
X_datasetForML = mergedDatasetWithClassLabelsResult.drop(['class_label_value','Class_label','Country','Year'], axis=1)
Y_dataLabelsForML = mergedDatasetWithClassLabelsResult['class_label_value']
X_train_SDG, X_test, y_train_SDG, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size=0.33, random_state=42)

# %% [code] Cell 250

# %% [code] Cell 251
from sklearn.model_selection import train_test_split
X_datasetForML = mergedDatasetWithClassLabelsResult.drop(['class_label_value','Class_label','Country','Year'], axis=1)
Y_dataLabelsForML = mergedDatasetWithClassLabelsResult['class_label_value']
X_train_SDG, X_test, y_train_SDG, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size=0.33, random_state=42)
sc = StandardScaler()
X_train = sc.fit_transform(X_train_SDG)
X_test = sc.transform(X_test)
from sklearn import svm

C = 1.0 # SVM regularization parameter
svc = svm.SVC(kernel='linear', C=1,gamma=1).fit(X_train,y_train_SDG)
#Predict the response for test dataset
y_pred = svc.predict(X_test)
#Import scikit-learn metrics module for accuracy calculation
from sklearn import metrics

# Model Accuracy: how often is the classifier correct?
print("Accuracy:",metrics.accuracy_score(y_test, y_pred))

# %% [code] Cell 252
from sklearn.metrics import classification_report
# Classification report
print(f'Classification Report: \n{classification_report(y_test, y_pred)}')

# %% [code] Cell 253
# from sklearn.multiclass import OneVsRestClassifier
# from sklearn.metrics import precision_recall_curve, roc_curve
# from sklearn.preprocessing import label_binarize
# y = Y_dataLabelsForML
# y = y.astype(np.uint8)
# n_classes = len(set(y))
# Y = label_binarize(y, classes=[*range(n_classes)])
# X_train, X_test, y_train, y_test = train_test_split(X_datasetForML,
#                                                      Y,
#                                                      test_size=0.33)


# classifier = OneVsRestClassifier(
#     svm.SVC(kernel='linear', C=1,gamma=1)
# )
# classifier.fit(X_train,y_train)
# y_score = classifier.predict_proba(X_test)

# %% [code] Cell 254
# y_pre = classifier.predict(X_test)
# accuracy = accuracy_score(y_test, y_pre)
# print('Model Performance')
# print("Accuracy:", accuracy)

# %% [code] Cell 255
# # precision recall curve


# precision = dict()
# recall = dict()
# for i in range(n_classes):
#     precision[i], recall[i], _ = precision_recall_curve(y_test[:, i],
#                                                         y_score[:, i])
#     plt.plot(recall[i], precision[i], lw=2, label='class {}'.format(i))
    
# plt.xlabel("recall")
# plt.ylabel("precision")
# plt.legend(loc="best")
# plt.title("precision vs. recall curve")
# plt.show()

# %% [code] Cell 256
# from sklearn.model_selection import train_test_split
# X_datasetForML = mergedDatasetWithClassLabelsResult.drop(['class_label_value','Class_label','Country','Year'], axis=1)
# Y_dataLabelsForML = mergedDatasetWithClassLabelsResult['class_label_value']
# X_train_SDG, X_test, y_train_SDG, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size=0.33, random_state=42)
# sc = StandardScaler()
# X_train = sc.fit_transform(X_train_SDG)
# X_test = sc.transform(X_test)
# from sklearn import svm

# C = 1.0 # SVM regularization parameter
# svc = svm.SVC(kernel='poly', C=1,gamma=0.1).fit(X_train,y_train_SDG)
# #Predict the response for test dataset
# y_pred = svc.predict(X_test)
# #Import scikit-learn metrics module for accuracy calculation
# from sklearn import metrics

# # Model Accuracy: how often is the classifier correct?
# print("Accuracy:",metrics.accuracy_score(y_test, y_pred))

# %% [code] Cell 257

# %% [code] Cell 258
# importing required libraries
#!pip install xgboost
import pandas as pd
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score


X_datasetForML = mergedDatasetWithClassLabelsResult.drop(['class_label_value','Class_label','Country','Year','overweight_percent'], axis=1)
Y_dataLabelsForML = mergedDatasetWithClassLabelsResult['class_label_value']

X_datasetForML.columns = X_datasetForML.columns.str.replace('[^a-zA-Z0-9]', '_')

X_train, X_test, y_train, y_test = train_test_split(X_datasetForML, Y_dataLabelsForML, test_size=0.33, random_state=42)

model = XGBClassifier(objective='multi:softprob')

# fit the model with the training data
model.fit(X_train,y_train)
# predict the target on the train dataset
predict_train = model.predict(X_train)
print('\nTarget on train data',predict_train) 

# Accuray Score on train dataset
accuracy_train = accuracy_score(y_train,predict_train)
print('\naccuracy_score on train dataset : ', accuracy_train)

# predict the target on the test dataset
predict_test = model.predict(X_test)
print('\nTarget on test data',predict_test) 

# Accuracy Score on test dataset
accuracy_test = accuracy_score(y_test,predict_test)
print('\naccuracy_score on test dataset : ', accuracy_test)

# %% [code] Cell 259
# # predict the target on the train dataset
# predict_train = model.predict(X_train)
# print('\nTarget on train data',predict_train) 

# # Accuray Score on train dataset
# accuracy_train = accuracy_score(y_train,predict_train)
# print('\naccuracy_score on train dataset : ', accuracy_train)

# # predict the target on the test dataset
# predict_test = model.predict(X_test)
# print('\nTarget on test data',predict_test) 

# # Accuracy Score on test dataset
# accuracy_test = accuracy_score(y_test,predict_test)
# print('\naccuracy_score on test dataset : ', accuracy_test)

# %% [code] Cell 260
# Calculate accuracy
accuracy = model.score(X_test, y_test)
print("Accuracy: %.2f%%" % (accuracy * 100.0))

# %% [code] Cell 261
from sklearn.metrics import classification_report
# Print classification report
print(classification_report(y_test, predict_test))

# %% [code] Cell 262
# Create the pandas DataFrame
data = [['MLogReg', 40.00,30.00,39.00,39.00], ['DT', 83.03,84.00,82.00,83.00], 
        ['RF', 87.5,87.00,88.00,88.00],['SVM', 92.00,92.00,92.00,92.00],
       ['XGBoost', 87.00,87.00,86.00,86.00]
       ]
df = pd.DataFrame(data, columns=['ML_Method', 'accuracy','precison','recall','f1_score'])
 
# print dataframe.
print(df)

# %% [code] Cell 263
# Plot unstacked multiple columns such as population and year from DataFrame
df.plot(x="ML_Method", y=["accuracy"],
        kind="bar", figsize=(10, 10))
 
# Display plot
plt.show()

# %% [code] Cell 264
# Plot unstacked multiple columns such as population and year from DataFrame
df.plot(x="ML_Method", y=["accuracy","precison","recall","f1_score"],
        kind="bar", figsize=(5, 3))
# Display plot
plt.show()

# %% [code] Cell 265
df = df.sort_values("accuracy")

# %% [code] Cell 266
df.plot(x="ML_Method", y=["accuracy"],
        kind="line", figsize=(5,5))
 
# display plot
plt.show()

# %% [code] Cell 267

