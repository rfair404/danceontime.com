---
layout: page
title: Dance Classes
meta_title: "Swing & Line Dance Classes in Madison, GA | Dance On Time"
permalink: /classes/
description: "Swing, Two Step and line dance classes Thursday nights in Madison, GA. Six weeks from January 7, 2027. $120 per class, $160 for both. Beginners welcome."
---
{% comment %}
  One page for the Thursday group classes, the 2027 schedule and private
  lessons (schedule.md and thursday-classes.md were merged in here
  2026-12-24; both old addresses redirect to this page).
  Class facts come from _data/classes.yml. Drafted for Russell in his own
  plain style; edit freely. "NEED:" notes mark facts only he has. Notes
  inside comment tags like this one never show on the site.
{% endcomment %}
{% assign roster = site.data.classes %}

Come dance with us on Thursday nights in Madison. Six weeks of classes starting January 7, then Demo / Party Night. Beginners welcome.

<h2 id="schedule">{{ roster.year }} Class Schedule</h2>

{% assign swing = roster.classes | where: "id", "country-western-thursday" | first %}{% assign line = roster.classes | where: "id", "line-dancing-thursday" | first %}
| Day | Time | Class |
|-----|------|-------|
| Thursday | {{ swing.time }} | **Swing & Two Step** |
| Thursday | {{ line.time }} | **Country Line Dancing** |
| Thursday | {{ roster.practice.time }} | **{{ roster.practice.title }}** |
{: .wide}

- **Line dances:** {{ line.dances | join: ", " }}
- **Practice hour:** {{ roster.practice.description }}
- **Where:** {{ roster.venue.name }}, {{ roster.venue.detail }}
- **Classes:** January 7 to February 11, 2027
- **{{ roster.party.title }}:** {{ roster.party.date | remove: ", 2027" }}. {{ roster.party.description }}
- **Cost:** {{ swing.price | remove: " per series" }} per class for the six weeks{% if roster.both_price != "" %}, or {{ roster.both_price }} for both{% endif %}

<h3 id="swing">What we work on in Swing & Two Step</h3>

- **Connection.** How you hold your partner and how a lead gets from one of you to the other. Get this right and you move together.
- **Musical timing.** Hearing the beat and putting your steps on it.
- **The basic patterns.** The basic step and the turns that make swing feel like swing.

{% comment %} Drafted from Russell's three topics (2026-12-25): connection, musical timing, basic patterns. Edit freely.
  NEED: which swing it is (East Coast, country swing, other), the count you teach, and the names of the patterns, if you want them on the page. {% endcomment %}

<a class="button" href="tel:+14049540429">Call or text 404-954-0429 to sign up</a>

{% comment %} NEED:
  - how people pay (at the door, online, cash or card)
  - what the practice hour costs, whether it is open to people not in the classes, and whether it runs on Demo / Party Night
  - the Demo / Party Night time, and whether the class price covers it
  - optional: what to wear, parking, whether people can join after week one
  The dance list is yours (2026-12-22). Facts on hand if you want to add any:
  - Any Man of Mine is danced to the Shania Twain song.
  - Copperhead Road is danced to the Steve Earle song (1988). Its lyrics are about moonshining, Vietnam and growing marijuana.
  - The Madison is a called line dance from about 1957. It is not named for Madison, Georgia.
  Step sheets and a proposed week plan (not confirmed): marketing/classes-2027/line-dance-program/README.md. {% endcomment %}

## Saturday Workshops

{% comment %} NEED: workshop date, time and price. {% endcomment %}

{% for workshop in roster.workshops %}
<h3 id="{{ workshop.id }}">{{ workshop.title }}</h3>

**{% if workshop.date != "" %}{{ workshop.date }}{% if workshop.time != "" %}, {{ workshop.time }}{% endif %}{% else %}Dates to be announced{% endif %}** · {{ workshop.length }}{% if workshop.price != "" %} · {{ workshop.price }}{% endif %}

{% if workshop.description != "" %}{{ workshop.description }}{% endif %}
{% endfor %}

---

<h2 id="private-lessons">Private Lessons</h2>

Country Two Step, Waltz, Swing, Salsa and Bachata. In the studio in Madison, or at your home anywhere in Georgia ($50 travel fee).

| Lessons | Price |
|---------|-------|
| 1-hour private lesson | $75 |
| Wedding package, 4 lessons | $299 |
| Wedding package, 6 lessons | $429 |
| Wedding package, 8 lessons (includes father-of-bride dance and family practice) | $549 |
| Group lessons | Priced by group size |

[Wedding package details](/services/instruction/) · [Contact us](/contact/) to book.
