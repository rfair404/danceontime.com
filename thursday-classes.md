---
layout: page
title: Thursday Night Swing & Line Dancing
meta_title: "Swing & Line Dance Classes in Madison, GA | Dance On Time"
permalink: /thursday-classes/
description: "Swing, Two Step and line dance classes Thursday nights in Madison, GA. Six weeks from January 7, 2027. $120 per class, $160 for both. Beginners welcome."
---
{% comment %}
  Drafted for Russell 2026-12-24 in his own plain style; edit freely.
  "NEED:" notes mark facts only he has. Notes inside comment tags like this
  one never show on the site.
{% endcomment %}
{% assign roster = site.data.classes %}

Come dance with us on Thursday nights in Madison. Swing & Two Step at 7:00, Country Line Dancing at 8:00. Six weeks of classes starting January 7, then Demo / Party Night. Drop-in practice hour every week from 9:00 to 10:00 - DJ'd, songs by request. Beginners welcome.

<a class="button" href="tel:+14049540429">Call or text 404-954-0429</a>

## The Classes

| Time | Class | Partner |
|------|-------|---------|
{% for class in roster.classes %}| {{ class.time }} | **{{ class.title | remove: " Lessons" }}** | {{ class.partner }} |
{% endfor %}| {{ roster.practice.time }} | **{{ roster.practice.title }}** | {{ roster.practice.description }} |

### Swing & Two Step

Partner dancing - Swing and Two Step. Come solo or bring a partner. Beginners welcome.

### Country Line Dancing

No partner needed. Here's what we're learning:

{% assign line = roster.classes | where: "id", "line-dancing-thursday" | first %}
{% for dance in line.dances %}- {{ dance }}
{% endfor %}
{% comment %} The dance list above is yours (2026-12-22). Facts on hand if you want to add any:
  - Any Man of Mine is danced to the Shania Twain song.
  - Copperhead Road is danced to the Steve Earle song (1988). Its lyrics are about moonshining, Vietnam and growing marijuana.
  - The Madison is a called line dance from about 1957. It is not named for Madison, Georgia.
  - The Madison is not a country dance by origin; how to word that is your call.
  Step sheets and a proposed week plan (not confirmed): marketing/classes-2027/line-dance-program/README.md. {% endcomment %}

### Drop-In Practice Hour

Every Thursday from 9:00 to 10:00, after the classes. DJ'd, songs by request.

{% comment %} NEED: what the practice hour costs, and whether it is open to people not in the classes. {% endcomment %}

## The Seven Weeks

| Week | Thursday | |
|------|----------|--|
| 1 | January 7 | Class |
| 2 | January 14 | Class |
| 3 | January 21 | Class |
| 4 | January 28 | Class |
| 5 | February 4 | Class |
| 6 | February 11 | Class |
| 7 | {{ roster.party.date | remove: "Thursday, " | remove: ", 2027" }} | **Demo / Party Night** |

### Demo / Party Night

Week seven is Demo / Party Night - Thursday, February 18. Full line dance demo, swing demo, plus social dancing. Tell your friends - come dance with us.

{% comment %} NEED: the party's time, and whether the class price covers it. {% endcomment %}

## The Details

- **Where:** {{ roster.venue.name }}, {{ roster.venue.detail }}, {{ roster.venue.city }}, {{ roster.venue.state }}
- **When:** Thursdays, January 7 to February 18, 2027
- **Cost:** {{ roster.classes[0].price | remove: " per series" }} per class for the six weeks{% if roster.both_price != "" %}, or {{ roster.both_price }} for both{% endif %}
- **Level:** Beginners welcome

{% comment %} NEED (optional): what to wear, parking, whether people can join after week one. {% endcomment %}

## Sign Up

Call or text Russell to sign up.

{% comment %} NEED: how people pay (at the door, online, cash or card). {% endcomment %}

[404-954-0429](tel:+14049540429) · [russ@danceontime.com](mailto:russ@danceontime.com)

[Class schedule](/schedule/) · [Private lessons](/classes/)
