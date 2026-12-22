---
layout: page
title: Thursday Night Swing & Line Dancing
permalink: /thursday-classes/
description: Six weeks of Swing & Two Step and Country Line Dancing at the MMCC in Madison, Georgia, Thursdays from January 7, 2027, with a practice party in week seven. Beginners welcome.
---

{% assign roster = site.data.classes %}
**Six weeks of classes, then a party to dance it all.** Starting {{ roster.classes[0].starts }}, Thursday nights at the MMCC are for dancing: Swing & Two Step at 7:00, Country Line Dancing at 8:00, and a practice party in week seven.

Never danced before? Perfect. Both classes start from the first step, and you don't need to bring a partner.

<a class="button" href="tel:+14049540429">Call or text 404-954-0429 to save your spot</a>

## Two Classes, One Night

| Time | Class | Good to know |
|------|-------|--------------|
{% for class in roster.classes %}| {{ class.time }} | **{{ class.title | remove: " Lessons" }}** | {{ class.partner }} |
{% endfor %}

### 7:00 PM: Swing & Two Step

Country partner dancing you can take straight to the dance floor. Each week builds on the last, so by week six you have a whole dance, not just a handful of moves. Come solo or bring a partner.

### 8:00 PM: Country Line Dancing

Everybody dances the same steps side by side, so there's no partner to find and nobody to lead or follow. We teach every dance step by step. Come on your own or bring the whole crew.

## Six Weeks, Then a Party

| Week | Thursday | What happens |
|------|----------|--------------|
| 1 | January 7 | First night. The best week to start |
| 2 | January 14 | Class |
| 3 | January 21 | Class |
| 4 | January 28 | Class |
| 5 | February 4 | Class |
| 6 | February 11 | Last class of the series |
| 7 | {{ roster.party.date | remove: "Thursday, " | remove: ", 2027" }} | **Practice party** |

### The Week-Seven Practice Party

{{ roster.party.description }}

## The Details

- **Where:** {{ roster.venue.name }}, {{ roster.venue.detail }}, in {{ roster.venue.city }}, {{ roster.venue.state }}
- **When:** Thursdays, January 7 to February 11, 2027, with the practice party on February 18
- **Cost:** {{ roster.classes[0].price }}. Each class is its own 6-week series
- **Who it's for:** All levels. Beginners are welcome at both classes
- **What to wear:** Comfortable shoes. Boots are welcome

## Save Your Spot

Call or text Russell at [404-954-0429](tel:+14049540429), or email [russ@danceontime.com](mailto:russ@danceontime.com).

---

Looking for the full roster? See the [class schedule](/schedule/). Want one-on-one help or a wedding first dance? See our [private dance lessons](/classes/).
