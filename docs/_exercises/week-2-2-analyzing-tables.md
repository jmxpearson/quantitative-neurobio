---
layout: page
title: Analyzing table data
desc: Course notes, assignments, and code
week: 2
part: 2
author: John Pearson
---
# Analyzing table data

Last time, we practiced loading, recoding, and tidying an example dataset. We also worked on a very limited example of exploratory analysis, constructing summary statistics and plots. Today, we'll push that analysis further, using Pandas to filter our data and ask whether some of our variables make a statistical difference to the outcomes we care about.

## Filtering and subsetting data
In Pandas, taking a subset of rows or columns (called "slicing" in the case of other Python data structures) can be a bit complicated. This is because, if `data` is a `DataFrame`, there are several options for what `data[foo]` can mean:
1.  We could want to grab a column(s) defined by the variable `foo`.
1.  We could be interested in the row or record corresponding to the value of `foo`.
1. `foo` could be a slice object that defined a subset of rows or columns

Pandas opted for the first option. That is, a `DataFrame` is like a `dict` of `Series` objects. And while this makes grabbing subsets of columns really easy, it makes selecting rows or "squares" from the table harder. For that, Pandas offers [`loc`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.loc.html) and [`iloc`](https://pandas.pydata.org/pandas-docs/version/0.17.0/generated/pandas.DataFrame.iloc.html). Roughly speaking, these correspond to indexing by row/column label and indexing by row or column number.

In addition, we can filter by using conditions (via [`query`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html)) or boolean indexes. All in all [it's pretty complicated](https://pandas.pydata.org/pandas-docs/stable/user_guide/indexing.html#different-choices-for-indexing), which is why Pandas has something of a reputation for complexity. 

But for our first analysis, let's limit our attention to the following:

- trials on which the actor had a free choice (`cued` = 0)
- spiking responses during the reward delivery epoch (`RewardOn_sp_count`)

<div class="question" markdown="1">
1. Produce a new table restricted to the data subset described above.

2. What percentage of trials does this subset represent?
</div>

## Spikes as a function of outcome
We might naturally ask whether spiking responses during the reward period are related to who is receiving reward and how much.

<div class="question" markdown="1">
1. As a function of outcome type:
- What is the mean spike count?
- Make a boxplot of this data.

1. As a function of reward magnitude:
- What is the mean spike count?
- Make a boxplot of this data.
</div>

## Choice as a function of reward
A key question in the original study is what factors influence prosocial choices &mdash; those resulting in the outcomes BOTH or OTHER.

<div class="question" markdown="1">
1. Add a binary `prosocial` column to the dataset. What percentage of prosocial choices did each subject make? What percentage of prosocial choices did each make as a function of reward?

1. Fit a logistic regression model that attempts to predict `prosocial` using `subj` and `reward` as regressors. Your model should include an interaction term between the two, as well as both main effects.
    1. I suggest [`statsmodels`](https://www.statsmodels.org/stable/index.html) ([tutorial](http://songhuiming.github.io/pages/2016/07/12/statsmodels-regression-examples/))
    1. What effects, if any, are significant?
    1. Save the output of the model to a variable. Take a look at the information available in this object (e.g., using `dir`). For future reference, among the most interesting are:
        - `summary()`: produces a table of regression coefficients with p-values
        - `deviance`: structure with deviance (minus twice log likelihood)
        - `aic`, `bic`: model comparison measures like AIC and BIC
        - `params`: coefficients of the fitted model
        - `pvalues`: p-values for Wald tests of each coefficient

1. Fit another logistic regression model with no regressors (intercept only). Which model has lower BIC?
</div>


## Putting it all together
This sort of analysis works when we're exploring data, but what if we wanted to perform this sort of modeling over multiple datasets, or make a model for every neuron?

In these cases, it helps to write functions that perform a basic analysis so that we can run that function on multiple data subsets.

<div class="question" markdown="1">
1. Write a function that fits the logistic regression model above and returns two outputs:
    - the table of regression coefficients and p-values
    - a Boolean variable (true/false) indicating whether or not the fitted model is preferred (lower BIC value) to the null model (intercept only)

    In a larger analysis, we might use this second variable to determine whether or not to use the returned values from the model.
</div>

<!-- ## [Solutions](https://github.com/jmxpearson/matlab-neurobio/blob/master/week1/) -->
