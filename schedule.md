---
layout: page
title: Class Schedule
permalink: /schedule/
description: "2027 group dance classes in Madison, GA. Swing & Two Step and Country Line Dancing on Thursday nights at The Hall on Foster."
---
{% comment %}
  Facts and descriptions come from _data/classes.yml. Drafted for Russell
  2026-12-24 in his own plain style; edit freely. "NEED:" notes mark facts
  only he has and never show on the site.
{% endcomment %}
{% assign roster = site.data.classes %}
# {{ roster.year }} Class Schedule

Group classes on Thursday nights in Madison. Beginners welcome.

**Where:** {{ roster.venue.name }}, {{ roster.venue.detail }}, {{ roster.venue.city }}, {{ roster.venue.state }}

| Night | Class | Time |
|-------|-------|------|
{% for class in roster.classes %}| {{ class.frequency }} | [{{ class.title }}](#{{ class.id }}) | {{ class.time }} |
{% endfor %}| {{ roster.practice.frequency }} | [{{ roster.practice.title }}](#practice-hour) | {{ roster.practice.time }} |

{% for class in roster.classes %}
<h2 id="{{ class.id }}">{{ class.title }}</h2>

**{{ class.frequency }}, {{ class.time }}**{% if class.series != "" %} · {{ class.series }}{% endif %}{% if class.price != "" %} · {{ class.price }}{% endif %}

{% if class.description != "" %}{{ class.description }}{% endif %}

- {{ class.partner }}{% if class.dances %}
- Dances: {{ class.dances | join: ", " }}{% endif %}{% if class.starts != "" %}
- {{ class.starts }}{% if class.ends != "" %} to {{ class.ends }}{% endif %}{% endif %}
{% endfor %}

<h2 id="practice-hour">{{ roster.practice.title }}</h2>

**{{ roster.practice.frequency }}, {{ roster.practice.time }}**{% if roster.practice.price != "" %} · {{ roster.practice.price }}{% endif %}

{{ roster.practice.description }}

{% comment %} NEED: what the practice hour costs, and whether it runs on Demo / Party Night. {% endcomment %}

{% if roster.both_price != "" %}**Take both classes for {{ roster.both_price }}.**{% endif %}

## Week Seven: {{ roster.party.title }}

**{{ roster.party.date }}{% if roster.party.time != "" %}, {{ roster.party.time }}{% endif %}**

{% if roster.party.description != "" %}{{ roster.party.description }}{% endif %}

[Thursday classes](/thursday-classes/)

## Saturday Workshops

{% comment %} NEED: workshop date, time and price. {% endcomment %}

{% for workshop in roster.workshops %}
<h3 id="{{ workshop.id }}">{{ workshop.title }}</h3>

**{% if workshop.date != "" %}{{ workshop.date }}{% if workshop.time != "" %}, {{ workshop.time }}{% endif %}{% else %}Dates to be announced{% endif %}** · {{ workshop.length }}{% if workshop.price != "" %} · {{ workshop.price }}{% endif %}

{% if workshop.description != "" %}{{ workshop.description }}{% endif %}
{% endfor %}

## Sign Up

Call or text Russell to sign up.

{% comment %} NEED: how people pay. {% endcomment %}

[404-954-0429](tel:+14049540429) · [russ@danceontime.com](mailto:russ@danceontime.com)

[Private lessons](/classes/) · [Contact](/contact/)
