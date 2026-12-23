---
layout: page
title: Class Schedule
permalink: /schedule/
description: "" # WRITE: one sentence for search results, about 150 characters
---
{% comment %}
  OUTLINE ONLY. Facts come from _data/classes.yml; the prose is yours.
  "WRITE:" notes inside comment tags never show on the site. Class, party
  and workshop descriptions are the blank `description` fields in
  _data/classes.yml: fill them in there and they appear here.
{% endcomment %}
{% assign roster = site.data.classes %}
# {{ roster.year }} Class Schedule

{% comment %} WRITE: opening. 1 or 2 sentences. {% endcomment %}

**Where:** {{ roster.venue.name }}, {{ roster.venue.detail }}, {{ roster.venue.city }}, {{ roster.venue.state }}

| Night | Class | Time |
|-------|-------|------|
{% for class in roster.classes %}| {{ class.frequency }} | [{{ class.title }}](#{{ class.id }}) | {{ class.time }} |
{% endfor %}

{% for class in roster.classes %}
<h2 id="{{ class.id }}">{{ class.title }}</h2>

**{{ class.frequency }}, {{ class.time }}**{% if class.series != "" %} · {{ class.series }}{% endif %}{% if class.price != "" %} · {{ class.price }}{% endif %}

{% if class.description != "" %}{{ class.description }}{% endif %}

- {{ class.partner }}{% if class.dances %}
- Dances: {{ class.dances | join: ", " }}{% endif %}{% if class.starts != "" %}
- {{ class.starts }}{% if class.ends != "" %} to {{ class.ends }}{% endif %}{% endif %}
{% endfor %}

## Week Seven: {{ roster.party.title }}

**{{ roster.party.date }}{% if roster.party.time != "" %}, {{ roster.party.time }}{% endif %}**

{% if roster.party.description != "" %}{{ roster.party.description }}{% endif %}

[Thursday classes](/thursday-classes/)

## Saturday Workshops

{% comment %} WRITE: one line on the workshops, if you want one. {% endcomment %}

{% for workshop in roster.workshops %}
<h3 id="{{ workshop.id }}">{{ workshop.title }}</h3>

**{% if workshop.date != "" %}{{ workshop.date }}{% if workshop.time != "" %}, {{ workshop.time }}{% endif %}{% else %}Dates to be announced{% endif %}** · {{ workshop.length }}{% if workshop.price != "" %} · {{ workshop.price }}{% endif %}

{% if workshop.description != "" %}{{ workshop.description }}{% endif %}
{% endfor %}

## Sign Up

{% comment %} WRITE: how to sign up and pay. {% endcomment %}

[404-954-0429](tel:+14049540429) · [russ@danceontime.com](mailto:russ@danceontime.com)

[Private lessons](/classes/) · [Contact](/contact/)
