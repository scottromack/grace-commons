---
title: Atoms
nav_order: 3
has_children: true
---

# Atoms

An atom is one freestanding idea, with its state, its actions and its rules; the [Catalog](../catalog.md) says what each one is, needs and offers.

{% assign atoms = site.pages | where_exp: "p", "p.path contains 'library/atoms/'" | where_exp: "p", "p.name != 'index.md'" | sort: "title" %}
{% for a in atoms %}
- [{{ a.title }}]({{ a.url | relative_url }})
{%- endfor %}
