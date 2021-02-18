---
layout: page
title: Solutions
permalink: solutions/
---
layout: page
title: Solutions
permalink: solutions/
---
{% assign sorted_ex = site.solutions | where_exp:"item", "item.week != nil" | sort: 'week' | group_by:'week' %}
{% for week in sorted_ex %}
<h2>Week {{ week.name }}</h2>
<ol>
    {% assign sorted_week = week.items | sort: 'part' %}
    {% for ex in sorted_week %}
        <li><a href="{{ site.baseurl }}{{ ex.url }}">{{ ex.title }}</a></li>
    {% endfor %}
</ol>
{% endfor %}


<!-- <h2>Week 1</h2>
<ol>
    <li><a href="{{ site.baseurl }}/solutions/week-1-1.html">Exploring point process data</a></li>
    <li><a href="{{ site.baseurl }}/solutions/week-1-2.html">Analyzing spike data</a></li>
    <li><a href="{{ site.baseurl }}/solutions/week-1-hw.html">Homework: refactoring</a></li>
</ol>
<h2>Week 2</h2>
<ol>
    <li><a href="{{ site.baseurl }}/solutions/week-2-1.html">Exploring table data</a></li>
    <li><a href="{{ site.baseurl }}/solutions/week-2-2.html">Analyzing table data</a></li>
    <li><a href="{{ site.baseurl }}/solutions/week2-hw.html">Homework: split-apply-combine</a></li>
</ol>
<h2>Week 3</h2>
<ol>
    <li><a href="{{ site.baseurl }}/solutions/week3-1.html">Exploring Image Data</a></li>
    <li><a href="{{ site.baseurl }}/solutions/week3-2.html">Analyzing Image Data</a></li>
</ol>
<h2>Week 4</h2>
<ol>
    <li><a href="{{ site.baseurl }}/solutions/week4-1.html">Debugging I</a></li>
    <li><a href="{{ site.baseurl }}/solutions/week4-2.html">Debugging II</a></li>
</ol>
<h2>Week 5</h2>
<ol>
    <li><a href="{{ site.baseurl }}/solutions/week-5-1.html">Fitting basic models</a></li>
    <li><a href="{{ site.baseurl }}/solutions/week5-2.html">Fitting simulated models</a></li>
</ol> -->
