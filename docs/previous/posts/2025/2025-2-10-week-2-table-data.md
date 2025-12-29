---
layout: default
title: Quantitative Neurobiology
desc: Course notes, assignments, and code
post_title: "Week 2: Tabular data"
author: John Pearson
category: blog
---

This week in class, we'll be considering one of the most common data formats in all of science: tabular data. Data tables are the organizing principle behind spreadsheets, databases, and even [advanced data visualization](http://ggplot2.org/). Tabular data are typically organized with observations in rows and measured variables in columns, with the freedom to mix numbers, text, and dates in the same data structure.

In Python, these data are supported by the [Pandas](https://pandas.pydata.org/) package through its `Series` and `DataFrame` classes. These data structures combine the efficiency and speed of NumPy arrays with special row and column index information that can be used to more easily group, subset, and reorganize heterogeneous data. The typical Pandas use case is for mixtures of categorical, string, and numerical data, as is often the case for behavioral and clinical applications. 

So **before our second meeting**:
- Read all the [course material](https://jmxpearson.com/neural-data-analysis-book/tables/intro.html) on tabular data.
- Read Hadley Wickham's [Tidy Data](https://www.jstatsoft.org/article/view/v059i10) paper. Don't worry about the R syntax, but do internalize the concepts. How you organize your data can make a huge difference in how easy it is to analyze later.
- Read about [the split-apply-combine method](https://www.jstatsoft.org/article/view/v040i01). Again, don't worry about the R syntax; focus on the analysis pattern, which generalizes across programming languages. In our second session, we'll cover Pandas's syntax for performing many of the same operations.
- Watch this video about generalized linear models:
    <video width="100%" align="center" controls src="{{ site.videourl }}/glm.mp4" type="video/mp4">
		Your browser does not support the video tag.
	</video>
