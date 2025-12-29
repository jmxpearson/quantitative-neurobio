---
layout: default
title: Quantitative Neurobiology
desc: Course notes, assignments, and code
post_title: "Week 4: Debugging"
author: John Pearson
category: blog
---
In our fourth week, we're going to pivot from our tour of data analysis to a set of skills that will become increasingly important as you investigate topics in quantitative neurobiology. Each week so far has featured a programming theme along with a data type:

1. Table data
1. Refactoring
1. Profiling

These are all useful and applicable to even simple cases of running small data analyses, but for more complex work in modeling, we expect that code will grow and with it the complexity of writing and maintaining larger software projects. To begin to tackle that complexity, this week will focus on debugging.

All beginning programming students are either taught or stumble upon two methods of debugging:

1. Pepper your code with print statements like `print('got to line 17')` also known as "debugging by `print`."

1. Aimlessly changing things until the code sort of works. Call it "debugging by guesswork" or less charitably, "debugging by random walk."

To these, the last few years have made available another advanced technique: debugging by posting on StackOverflow.

These techniques can be highly effective. No kidding. But as you do a better job of refactoring code into functions and profiling to remove bottlenecks, code can become more difficult to explore interactively without doing major surgery. That is why almost every serious program language makes available a debugger.

Unfortunately, most advice about debugging tends to be language- and tool-specific. That can be helpful when you're first starting, since your primary method of learning will be generalizing from your own experience with particular bugs, and knowing how to use a good tool at that point will result in dramatic improvements. But as you do more programming, you begin to see general patterns and gain experience with tracking down subtle bugs. The first set of readings this week deal with Python-specific material, the second with more general debugging strategy.

So **before our first class**:

- Read an introduction to [errors and debugging](https://jakevdp.github.io/PythonDataScienceHandbook/01.06-errors-and-debugging.html).
- Pay special attention to the associated [keyboard commands](https://web.stanford.edu/class/physics91si/2013/handouts/Pdb_Commands.pdf) and [this helpful video](https://www.youtube.com/watch?time_continue=286&v=bZZTeKPRSLQ).

and **before our second class**:
- Read all the [course material](https://jmxpearson.com/neural-data-analysis-book/debugging/intro.html) on debugging.
- Read [this](https://blogs.mathworks.com/loren/2007/12/07/useful-debugging-commands-and-tips/) and  [this](https://www.cs.uky.edu/~keen/115/reading/debugging.html) for debugging strategies and tips.

**Finally,** for those of you debugging from a code editor [VS Code](https://code.visualstudio.com) has excellent support for [debugging Python](https://code.visualstudio.com/docs/python/debugging) as well as [Jupyter notebooks](https://code.visualstudio.com/docs/datascience/jupyter-notebooks). (Note: there is _a lot_ of information in that debugging link. I suggest skimming first to get a sense of what's useful and focus on breakpoints and execution instead of fine-tuning configuration.)
