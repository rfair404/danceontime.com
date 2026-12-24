---
layout: page
title: 2027 Class Schedule
meta_title: "2027 Dance Class Schedule, Madison GA | Dance On Time"
permalink: /schedule/
description: "Dance On Time's 2027 class schedule in Madison, GA: Thursday night Swing & Two Step, Country Line Dancing and a drop-in practice hour. Dates and prices."
---
{% comment %}
  Facts and descriptions come from _data/classes.yml. Drafted for Russell
  2026-12-24 in his own plain style; edit freely. "NEED:" notes mark facts
  only he has and never show on the site.
{% endcomment %}
{% assign roster = site.data.classes %}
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
