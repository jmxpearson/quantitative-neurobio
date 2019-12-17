---
layout: page
title: Exercises
permalink: exercises/
---
{% assign sorted_ex = site.exercises | where_exp:"item", "item.week != nil" | sort: 'week' | group_by:'week' %}
{% for week in sorted_ex %}
<h2>Week {{ week.name }}</h2>
<ol>
    {% assign sorted_week = week.items | sort: 'part' %}
    {% for ex in sorted_week %}
        <li><a href="{{ site.baseurl }}{{ ex.url }}">{{ ex.title }}</a></li>
    {% endfor %}
</ol>
{% endfor %}
