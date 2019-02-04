# import pandas package
import pandas as pd

# load data from a csv into a table
dat = pd.read_csv('D:\\Box Sync\\Acadamy_Station\\Duke\\Courses\\2019\\quantitative_neurobiology_TA\\dictator.csv')

## print first 5 rows
dat[0:4]

## find out column names
colnames = dat.columns

# convert some variables to categorical
datt = dat.copy()
datt['unit'] = datt['unit'].astype('category')
datt['subj'] = datt['subj'].astype('category')

## convert a list
datt = dat.copy()
cat_vars = ['unit', 'subj', 'outcome']
for col in cat_vars:
    datt[col] = datt[col].astype('category')

## more pythonic way
datt = dat.copy()
datt[cat_vars] = datt[cat_vars].apply(lambda x: x.astype('category'))

# what about 'cued'? It should be a binary (0/1) variable
## indeed here it is 'int64'
dat['cued'].dtypes
dat['cued'] = pd.to_numeric(dat['cued'], downcast = 'signed')

# tidy the dataframe
## every column name ending in '_count' should be stacked
count_cols = dat.columns[dat.columns.str.endswith('_count')]
not_cols = dat.columns[~dat.columns.str.endswith('_count')]
tidy = pd.melt(dat, 
               id_vars = not_cols, 
               var_name = 'Epoch', 
               value_name = 'Count').sort_values(by = 'trial')
               
# group statistics
count_mean = tidy[['Epoch', 'Count']].groupby(by = 'Epoch').mean()

# boxplot
import seaborn as sns
sns.boxplot(x = 'Epoch', y = 'Count', data = tidy[['Epoch', 'Count']])


