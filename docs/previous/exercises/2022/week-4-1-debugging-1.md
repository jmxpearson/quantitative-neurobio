---
layout: page
title: Debugging I
desc: Matlab notes, assignments, and code
week: 4
part: 1
author: John Pearson
---
# Debugging Practicum
In this class, we'll use all the tools at our disposal to fix some code that isn't working. <a href="{{ site.dataurl }}/week4/pupil.mat">The data</a> for this exercise are time series of pupil measurements taken while a participant completed an ["oddball" task](https://en.wikipedia.org/wiki/Oddball_paradigm). The complete code, put together as a Jupyter notebook, is available [here](https://colab.research.google.com/drive/1n8rwZZOX7gaHQ33XlH5EEVR5E6VAfVkP?usp=sharing). As with most code in the wild, this is only lightly commented.

A simple basic analysis is to look at trial-averaged pupil responses to standard and deviant sounds, locked to stimulus presentation. The main script used to run the analysis is `sample_analysis_scratch.m`. This constitutes what is often called a [minimal working example](https://en.wikipedia.org/wiki/Minimal_Working_Example) (MWE), apart from the fact that it's not quite minimal and not quite working.

Your goal in class, using whatever means you have at your disposal, is to find and remove the bugs.

<div class="question" markdown="1">
1. Fix the code. Note that not all bugs generate errors. To find some bugs, you will need to understand what the pieces of the code are trying to accomplish. Using the debugger to help you trace the code may be very helpful.
</div>

Oh, and to save your sanity, the final output should look like this:
<img src="{{ site.dataurl }}/week4/desired_output.svg"/>

## [Solutions]({{site.baseurl}}/solutions/week4-1.html)
