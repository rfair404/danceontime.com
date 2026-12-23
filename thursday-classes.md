---
layout: page
title: Thursday Night Swing & Line Dancing
permalink: /thursday-classes/
description: "" # WRITE: one sentence for search results, about 150 characters
---
{% comment %}
  OUTLINE ONLY. The facts are filled in; the prose is yours.
  Each "WRITE:" note marks a spot for your words. Notes inside comment tags
  like this one are never shown on the site, so the page is safe to publish
  as a bare-facts page until you fill them in. Delete each note as you go.
{% endcomment %}
{% assign roster = site.data.classes %}

{% comment %} WRITE: opening. 1 to 3 sentences. What this is and who it's for. {% endcomment %}

<a class="button" href="tel:+14049540429">Call or text 404-954-0429</a>

## The Classes

| Time | Class | Partner |
|------|-------|---------|
{% for class in roster.classes %}| {{ class.time }} | **{{ class.title | remove: " Lessons" }}** | {{ class.partner }} |
{% endfor %}

### Swing & Two Step

{% comment %} WRITE: what dancers learn and what the class feels like. {% endcomment %}

### Country Line Dancing

{% assign line = roster.classes | where: "id", "line-dancing-thursday" | first %}
{% for dance in line.dances %}- {{ dance }}
{% endfor %}
{% comment %} WRITE: what dancers learn and what the class feels like.
  The dance list above is yours (2026-12-22). Facts on hand:
  - Any Man of Mine is danced to the Shania Twain song.
  - Copperhead Road is danced to the Steve Earle song (1988). Its lyrics are about moonshining, Vietnam and growing marijuana.
  - The Madison is a called line dance from about 1957. It is not named for Madison, Georgia.
  - The Madison and the Electric Slide are not country dances by origin; how to word that is your call.
  Step sheets and a proposed week plan (not confirmed): marketing/classes-2027/line-dance-program/README.md. {% endcomment %}

## The Seven Weeks

| Week | Thursday | |
|------|----------|--|
| 1 | January 7 | Class |
| 2 | January 14 | Class |
| 3 | January 21 | Class |
| 4 | January 28 | Class |
| 5 | February 4 | Class |
| 6 | February 11 | Class |
| 7 | {{ roster.party.date | remove: "Thursday, " | remove: ", 2027" }} | **Practice party** |

### The Practice Party

{% comment %} WRITE: what the practice party is. Include its time, and whether the series fee covers it. {% endcomment %}

## The Details

- **Where:** {{ roster.venue.name }}, {{ roster.venue.detail }}, {{ roster.venue.city }}, {{ roster.venue.state }}
- **When:** Thursdays, January 7 to February 18, 2027
- **Cost:** {{ roster.classes[0].price }}, per class
- **Level:** Beginners welcome

{% comment %} WRITE: anything else dancers should know (what to wear, parking, joining late). {% endcomment %}

## Sign Up

{% comment %} WRITE: how to sign up and pay. {% endcomment %}

[404-954-0429](tel:+14049540429) · [russ@danceontime.com](mailto:russ@danceontime.com)

[Class schedule](/schedule/) · [Private lessons](/classes/)
