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

Come dance with us on Thursday nights in Madison. Swing & Two Step at 7:00, Country Line Dancing at 8:00. Six weeks of classes starting January 7, then Demo / Party Night. Drop-in practice hour every week from 9:00 to 10:00 - DJ'd, songs by request. Beginners welcome.

<a class="button" href="tel:+14049540429">Call or text 404-954-0429</a>

<h2 id="schedule">{{ roster.year }} Class Schedule</h2>

| Night | Time | Class | Partner |
|-------|------|-------|---------|
{% for class in roster.classes %}| {{ class.frequency }} | {{ class.time }} | [{{ class.title | remove: " Lessons" }}](#{{ class.id }}) | {{ class.partner }} |
{% endfor %}| {{ roster.practice.frequency }} | {{ roster.practice.time }} | [{{ roster.practice.title }}](#practice-hour) | {{ roster.practice.description }} |

- **Where:** {{ roster.venue.name }}, {{ roster.venue.detail }}, {{ roster.venue.city }}, {{ roster.venue.state }}
- **When:** Thursdays, January 7 to February 18, 2027
- **Cost:** {{ roster.classes[0].price | remove: " per series" }} per class for the six weeks{% if roster.both_price != "" %}, or {{ roster.both_price }} for both{% endif %}
- **Level:** Beginners welcome

{% comment %} NEED (optional): what to wear, parking, whether people can join after week one. {% endcomment %}

<h3 id="country-western-thursday">Swing & Two Step</h3>

Partner dancing - Swing and Two Step. Come solo or bring a partner. Beginners welcome.

<h3 id="line-dancing-thursday">Country Line Dancing</h3>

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

<h3 id="practice-hour">{{ roster.practice.title }}</h3>

Every Thursday from 9:00 to 10:00, after the classes. DJ'd, songs by request.

{% comment %} NEED: what the practice hour costs, whether it is open to people not in the classes, and whether it runs on Demo / Party Night. {% endcomment %}

## The Seven Weeks

| Week | Thursday | |
|------|----------|--|
| 1 | January 7 | Class |
| 2 | January 14 | Class |
| 3 | January 21 | Class |
| 4 | January 28 | Class |
| 5 | February 4 | Class |
| 6 | February 11 | Class |
| 7 | {{ roster.party.date | remove: "Thursday, " | remove: ", 2027" }} | **{{ roster.party.title }}** |

<h3 id="demo-party-night">{{ roster.party.title }}</h3>

Week seven is Demo / Party Night - Thursday, February 18. Full line dance demo, swing demo, plus social dancing. Tell your friends - come dance with us.

{% comment %} NEED: the party's time, and whether the class price covers it. {% endcomment %}

## Saturday Workshops

{% comment %} NEED: workshop date, time and price. {% endcomment %}

{% for workshop in roster.workshops %}
<h3 id="{{ workshop.id }}">{{ workshop.title }}</h3>

**{% if workshop.date != "" %}{{ workshop.date }}{% if workshop.time != "" %}, {{ workshop.time }}{% endif %}{% else %}Dates to be announced{% endif %}** · {{ workshop.length }}{% if workshop.price != "" %} · {{ workshop.price }}{% endif %}

{% if workshop.description != "" %}{{ workshop.description }}{% endif %}
{% endfor %}

<h2 id="sign-up">Sign Up</h2>

Call or text Russell to sign up.

{% comment %} NEED: how people pay (at the door, online, cash or card). {% endcomment %}

[404-954-0429](tel:+14049540429) · [russ@danceontime.com](mailto:russ@danceontime.com)

---

<h2 id="private-lessons">Private Lessons &amp; Packages</h2>

Learn to dance with confidence. Whether it's your wedding first dance, a special celebration, or personal growth, we offer customized lesson packages tailored to your needs.

## What We Teach

### Dance Styles
- **Country Two Step** - Perfect for country celebrations
- **Waltz** - Classic elegance and grace
- **Swing** - High-energy fun and movement
- **Salsa** - Passion, rhythm, and flair
- **Bachata** - Romantic and intimate connection

## Lesson Options

### Wedding Packages (Most Popular)
Perfect for couples preparing for their big day!

- **4-Lesson Package** - $299 (Great for experienced dancers)
- **6-Lesson Package** - $429 (Our most popular choice)
- **8-Lesson Package** - $549 (Includes father-of-bride dance + family practice)

[View Full Details →](/services/instruction/)

### Individual Lessons
- 1-hour private lesson: $75
- Build confidence at your own pace
- Perfect for solo dancers or first-timers

### Group Lessons
- Multiple couples or small groups
- Custom pricing based on group size
- Great for family celebrations or bridal parties

## Lesson Locations

### In-Studio
Madison, Georgia
- Professional studio with mirrors
- Climate-controlled
- Full audio system

### In-Home
Available throughout Georgia
- Private, relaxed setting
- $50 travel fee
- Same professional instruction

## How to Book

1. **Choose your package** (wedding, individual, or group)
2. **Select your location** (studio or in-home)
3. **[Contact us](/contact/)** with your preferred dates and times
4. **Get started** and build confidence for your celebration!

## What to Expect

- **Personalized coaching** tailored to your pace
- **Clear, step-by-step instruction** for both lead and follow
- **Music selection** with your song choice
- **Choreography** that fits your style and celebration
- **Confidence building** so you feel amazing on your special day

---

**Ready to learn?** [Contact us](/contact/) to book your lessons and get started!
