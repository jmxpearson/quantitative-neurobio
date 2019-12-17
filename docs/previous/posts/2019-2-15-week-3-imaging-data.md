---
layout: default
title: Quantitative Neurobiology
desc: Course notes, assignments, and code
post_title: "Week 3: Imaging data"
author: John Pearson
category: blog
---
For week three, we'll be working with imaging data. Two-photon imaging, to be precise, though other types of imaging present similar challenges. Unlike point process (i.e., spike) data, which are just collections of events &mdash; temporal data &mdash; imaging data are *spatiotemporal*: we must deal not only with time, but space as well. In practice, this means not only working with time series, but with images: **time series of images**.

On the coding side, we'll be devoting some time this week to learning what makes code run fast, why some programming languages are faster than others, the strengths and weaknesses of Matlab as a coding platform when we need lots of computation, and the tools Matlab provides for helping us find and remove speed bottlenecks in our code.

Much of what we will learn can be summarized in the classic quote by computer scientist Donald Knuth:

> “We should forget about small efficiencies, say about 97% of the time: **premature optimization is the root of all evil.** Yet we should not pass up our opportunities in that critical 3%. A good programmer will not be lulled into complacency by such reasoning, he will be wise to look carefully at the critical code; but only after that code has been identified.”

So **before our first class**:

- Read about how to measure the [performance of your program](https://jakevdp.github.io/PythonDataScienceHandbook/01.07-timing-and-profiling.html).
- Read about [plotting images](https://matplotlib.org/tutorials/introductory/images.html#sphx-glr-tutorials-introductory-images-py)
- Know about the [`squeeze`](https://docs.scipy.org/doc/numpy-1.15.0/reference/generated/numpy.squeeze.html) function.

and **before our second class**:

- Install [`ipyparallel`](https://ipyparallel.readthedocs.io/en/latest/index.html).
- Learn about [using parallelism](https://ipyparallel.readthedocs.io/en/latest/direct.html). _Don't worry!_ We will cover this more in class.

