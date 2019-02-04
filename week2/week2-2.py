# start from where we left off in class2-1.py...

# restrict data to choice trials and reward outcome period
sub_tidy = tidy.loc[(tidy['cued'] == 0) & (tidy['Epoch'] == 'RewardOn_sp_count'), :]

# what percentage is this?
## percentage of observations
perc = sub_tidy.shape[0] / dat.shape[0]

## percentage of trials
perc = sub_tidy['trial'].unique().shape[0] / dat['trial'].unique().shape[0]

# spike count as a function of outcome
## as a function of outcome type
import seaborn as sns

count_outcome_mean = sub_tidy[['outcome', 'Count']].groupby(by = 'outcome').mean()
sns.boxplot(x = 'outcome', y = 'Count', data = sub_tidy[['outcome', 'Count']])

## as a function of reward magnitude
count_reward_mean = sub_tidy[['reward', 'Count']].groupby(by = 'reward').mean()
sns.boxplot(x = 'reward', y = 'Count', data = sub_tidy[['reward', 'Count']])

# make prosocial choice column
sub_tidy['prosocial'] = (sub_tidy['outcome'] == 'other') | (sub_tidy['outcome'] == 'both')

## percentage each subject make
per_subj = sub_tidy[['subj', 'prosocial']].groupby(by = 'subj').mean()

## percentage each subject make as a function of reward
per_subj_reward = sub_tidy[['subj', 'reward', 'prosocial']].groupby(by = ['subj', 'reward']).mean()

# logistic regression
import statsmodels.formula.api as smf
sub_tidy['subj'] = sub_tidy['subj'].astype('category')
sub_tidy['prosocial'] = sub_tidy['prosocial'].astype('int')

## regression with subj and reward
f = 'prosocial ~ C(subj) * reward'
logitfit = smf.logit(formula = f, data = sub_tidy).fit()

## regression with 1
f = 'prosocial ~ 1'
logitfit = smf.logit(formula = f, data = sub_tidy).fit()
