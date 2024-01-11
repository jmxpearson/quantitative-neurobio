---
layout: page
title: "Homework: split-apply-combine"
desc: Course notes, assignments, and code
week: 2
part: 3
author: John Pearson
---
# Homework: split-apply-combine

For this homework, we'll explore another tabular dataset involving animal choice behavior from [this paper](http://journal.frontiersin.org/article/10.3389/fnins.2013.00165/full). In the experiment, male monkeys were given a choice between delivery of two juice rewards, one of which was paired with an image. The images were chosen from one of four categories &mdash; dominant male monkeys, subordinate male monkeys, images of female monkey sex skin, and a gray square &mdash; while the relative amount of juice available for each option varied across choices. When animals were indifferent between the juice and juice-plus-image options for a given discrepancy in juice values, that difference was taken to be the value of the paired image. At issue in the experiment is how image values differed by category and across individuals.

In this homework, we will replicate pieces of this analysis by fitting choice models to subsets of the data. In doing so, we'll have recourse to the [split-apply-combine](https://www.jstatsoft.org/article/view/v040i01) pattern, which allows us to first define an analysis on an arbitrary subset of data and then apply this analysis across some grouping of the data set. The key advantage of this method is that it separates the analysis itself from the method used to split the data into groups, resulting in more flexible, reusable code.

## Loading the data
The data are contained in <a href="{{ site.dataurl }}/week2/ppv_data.csv">this csv file</a> with columns:

- `monk`: animal doing the task
- `session`: session number (unique across all animals)
- `piccat`: picture category:
    1. gray square
    1. female sex skin
    1. dominant male
    1. subordinate male
- `dv`: difference in value between the juice-plus-image and juice-only options; positive values mean more fluid for choosing the juice-plus-image option
- `Nimg`: number of times the animal chose the juice-plus-image option
- `Ntot`: total number of times the choice was presented
- `sessdate`: date of the session in which these data were collected

<div class="question" markdown="1">
1. Load the data
1. Transform any columns into categorical, as needed.
1. Tidy the data, as needed.
</div>

## Analysis: image value
Our goal will be to design an analysis capable of calculating the value of each image category each session. We'll do this by using split-apply-combine.

### Subsetting the data
For many applications of the split-apply-combine method, it's easiest to begin by designing the "apply" portion first. That is, we design and test the analysis we want to perform on an arbitrary subset of the data. To do this, we'll often extract a representative subset of the data in order to perform testing.

<div class="question" markdown="1">
1. Extract a subset of the data to use in developing the analysis. For instance, session 9, picture category 4.

1. Remove any rows in the data subset that correspond to no observations (`Ntot` = 0).
</div>

### Examining the data
The most important tests we tend to do in scientific software involve plotting data and results. Because your eye is a much better pattern detector than most programmatic tests you might write, the fastest way to assess whether your code is functioning correctly is to generate plots.

<div class="question" markdown="1">
1. For each value difference in your data subset, calculate the proportion of trials on which the animal chose the juice-plus-image option.

1. Plot this proportion as a set of points.
</div>

### Fitting the model
We expect that as `dv` increases, animals are more likely to choose the juice-plus-image option. Our observations in this case are numbers of times each choice was presented and numbers of times the image option was selected. For such observations, the standard statistical distribution is a binomial, and the typical model is logistic regression. In logistic regression, we assume
\\[
\log \frac{p}{1-p} = X \beta
\\]
where \\(p\\) is the probability of choosing the image, \\(X\\) is the matrix of regressors in our model (the variables we think might affect this probability), and \\(\beta\\) is a vector of coefficients (weights) for these variables. In our case, we will assume the simplest possible model, in which the probability of choosing the juice-plus-image option depends only on the difference in juice between the two options:
\\[
\log \frac{p}{1-p} = \beta_1 + \beta_2 dv
\\]
Our measure of interest will be the value of \\(dv\\) at which the animal is indifferent between the juice-only and juice-plus-image options, the so-called "point of subjective equality." At this point, we can reason that \\(V_1 = V_2 + V_{\mathrm{image}} \Rightarrow V_{\mathrm{image}} = V_1 - V_2 = -dv\\). That is, the image value is minus the value of \\(dv\\) at which \\(p=\frac{1}{2}\\).

<div class="question" markdown="1">
1. Derive an expression for the image value as a function of \\(\beta\\).

2. Using `StatsModels`'s [`GLM`](https://www.statsmodels.org/stable/glm.html) class, [fit the logistic regression](https://www.statsmodels.org/stable/examples/notebooks/generated/glm.html). (Note: The inputs for the `Binomial` family regressions, including the logistic, assume *two columns* for the dependent variables, the number of successes and the number of failures.) 
3. **Very important:** Statsmodels *does not* add a constant to your regression by default! Be sure to pay attention to `sm.add_constant()` in the link above!
</div>

### Checking the fit
For model checking, we want to be sure that our fitted model captures any trends visible in the data. We can do this by plotting a model fit line on the same figure as our raw data.

Given a `GLMResults` object, we can use the [`get_prediction`](https://www.statsmodels.org/stable/generated/statsmodels.genmod.generalized_linear_model.GLMResults.get_prediction.html#statsmodels.genmod.generalized_linear_model.GLMResults.get_prediction) method to generate this fit line. We pass `get_prediction` a NumPy array of new values at which to predict the model's output.

<div class="question" markdown="1">
1. Generate a table of new `dv` values. These should be numerous and close enough together that the predicted values will plot as a smooth line.

1. Use the `get_prediction` command to get predictions for \\(p\\) at the new `dv` values. Alternately, you can use the formula above to solve for \\(p\\) in terms of \\(\beta\\) and \\(dv\\).

1. Plot these predictions on the same figure as the original data.
</div>

## Putting it all together
Now that we know the analysis we want to perform on each data subset, we should be able to follow split-apply-combine:

1. Wrap our existing analysis in a function that takes a data subset in the form of a table.
1. Call `groupby`, which breaks the data into groups. Ideally, we would give this a list of grouping variables using the `by` keyword argument.
1. Call [`apply`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.core.groupby.GroupBy.apply.html) on the resulting `GroupBy` object. `apply` takes as its first argument a function used to evaluate each chunk of the `DataFrame`.

<div class="question" markdown="1">
1. Write a function following the guidelines above that fits a logistic regression to a given data subset.
    - Note that not all sessions produce a well-behaved fit, so statsmodels may complain that some fits are ill-behaved or fail to return a result. This is expected.
    - Because not all sessions produce a well-behaved fit, the array of results may be missing values. Thus, in order to be able to identify what result belongs to what data subset, your function should return not only the value of each image category, but also the session and category to which the data belong. Remember that this information will be passed into the function as part of the original data set.
1. Use `groupby` and `apply` along with your analysis function to calculate the value of each image category in each session.
1. Remove any results with \\(\vert V_{\mathrm{image}} > 1000\vert \\) and produce a boxplot of the remaining image values broken out by category.
</div>

<!-- ## [Solutions]({{site.baseurl}}/solutions/week-2-hw.html) -->
