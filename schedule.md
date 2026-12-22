---
layout: page
title: Class Schedule
permalink: /schedule/
description: Dance On Time's 2027 group classes in Madison, Georgia. Swing and Two Step at 7:00 and Country Line Dancing at 8:00, every Thursday from January 7.
---

{% assign roster = site.data.classes %}
# {{ roster.year }} Class Schedule

Thursday nights are a double feature: Swing and Two Step at 7:00, then Country Line Dancing at 8:00. All classes meet at {{ roster.venue.name }}, {{ roster.venue.detail }}, in {{ roster.venue.city }}, {{ roster.venue.state }}. Beginners are welcome at every class.

| Night | Class | Time |
|-------|-------|------|
{% for class in roster.classes %}| {{ class.frequency }} | [{{ class.title }}](#{{ class.id }}) | {{ class.time }} |
{% endfor %}

{% for class in roster.classes %}
<h2 id="{{ class.id }}">{{ class.title }}</h2>

**{{ class.frequency }}, {{ class.time }}**{% if class.series != "" %} · {{ class.series }}{% endif %}{% if class.price != "" %} · {{ class.price }}{% endif %}

{{ class.description }}

- {{ class.partner }}{% if class.starts != "" %}
- Starts {{ class.starts }}{% if class.ends != "" %}, six Thursdays through {{ class.ends }}{% endif %}{% endif %}
{% endfor %}

## Week Seven: {{ roster.party.title }}

**{{ roster.party.date }}{% if roster.party.time != "" %}, {{ roster.party.time }}{% endif %}**

{% if roster.party.description != "" %}{{ roster.party.description }} {% endif %}[More about the Thursday classes](/thursday-classes/).

## Saturday Workshops

On occasional Saturdays we go deeper with a four-hour workshop.

{% for workshop in roster.workshops %}
<h3 id="{{ workshop.id }}">{{ workshop.title }}</h3>

**{% if workshop.date != "" %}{{ workshop.date }}{% if workshop.time != "" %}, {{ workshop.time }}{% endif %}{% else %}Dates to be announced{% endif %}** · {{ workshop.length }}{% if workshop.price != "" %} · {{ workshop.price }}{% endif %}

{{ workshop.description }}
{% endfor %}

---

## How to Join

Call or text [404-954-0429](tel:+14049540429) or email [russ@danceontime.com](mailto:russ@danceontime.com) to save your spot. Each class is its own 6-week series.

---

Questions about a class? [Contact us](/contact/) anytime. Looking for one-on-one help or a wedding first dance? See our [private dance lessons](/classes/).
