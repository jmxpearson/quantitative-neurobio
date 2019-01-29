---
layout: default
title: Quantitative Neurobiology
desc: Course notes, assignments, and code
post_title: "Week 1: Tabular data"
author: John Pearson
category: blog
---

This week in class, we'll be considering one of the most common data formats in all of science: tabular data. Data tables are the organizing principle behind spreadsheets, databases, and even [advanced data visualization](http://ggplot2.org/). Tabular data are typically organized with observations in rows and measured variables in columns, with the freedom to mix numbers, text, and dates in the same data structure.

In Python, these data are supported by the [Pandas](https://pandas.pydata.org/) package through its `Series` and `DataFrame` classes. These data structures combine the efficiency and speed of NumPy arrays with special row and column index information that can be used to more easily group, subset, and reorganize heterogeneous data. The typical Pandas use case is for mixtures of categorical, string, and numerical data, as is often the case for behaviorial and clinical applications. 

So **before our first class**:

- Read the first half of the [chapter on Pandas](https://jakevdp.github.io/PythonDataScienceHandbook/03.00-introduction-to-pandas.html) in PDSH (through Merge and Join). 
- Read Hadley Wickham's [Tidy Data](https://www.jstatsoft.org/article/view/v059i10/v59i10.pdf) paper. Don't worry about the R syntax, but do internalize the concepts. How you organize your data can make a huge difference in how easy it is to analyze later.

and **before our second meeting**:

- Finish the chapter on Pandas in PDSH.
- Read about [the split-apply-combine method](https://www.jstatsoft.org/htaccess.php?volume=40&type=i&issue=01&paper=true). Again, don't worry about the R syntax; focus on the analysis pattern, which generalizes across programming languages. In our second session, we'll cover Pandas's syntax for performing many of the same operations.
- Watch this video about generalized linear models:
    <video width="100%" align="center" controls src="{{ site.videourl }}/glm.mp4" type="video/mp4">
		Your browser does not support the video tag.
	</video>
