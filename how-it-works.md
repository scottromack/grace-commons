---
title: How Grace works
front_bare: true
hero:
  h1: How Grace works
---
{%- comment -%}
How (unit `site: the front and the docs split, Home first`, revised 2026-12-09): the four steps the Grace connector
already says (Say, Draft, Review, Build), so the site and the chat say one thing. The words are Scott's, word for word:
grace-council assets/design/front-copy.md, "How". Step 4 gains "or Grace builds it for you" only when the builder is
offered to others (Scott, 2026-12-09 12:43 PM Central), and Start Here's "Build it yourself" goes with it.
{%- endcomment -%}
<div class="grid gap-6">
  <ol class="grid gap-6 md:grid-cols-2">
    <li class="raised rounded-2xl p-6">
      <h2 class="text-xl font-bold text-neutral-950">1. Say.</h2>
      <p class="mt-2 leading-relaxed text-neutral-800">Tell Grace what the software should do, in plain words, the way you'd explain it to a new hire.</p>
    </li>
    <li class="raised rounded-2xl p-6">
      <h2 class="text-xl font-bold text-neutral-950">2. Draft.</h2>
      <p class="mt-2 leading-relaxed text-neutral-800">Grace finds the patterns that already cover it and drafts only what's missing. You read it in plain English. This is where AI helps: turning your words into rules.</p>
    </li>
    <li class="raised rounded-2xl p-6">
      <h2 class="text-xl font-bold text-neutral-950">3. Review.</h2>
      <p class="mt-2 leading-relaxed text-neutral-800">Nothing is sent until you say yes. Then Grace's review tests it: AI readers look for gaps, and machine checks try to break it. The choices that are yours come back as plain questions.</p>
    </li>
    <li class="raised rounded-2xl p-6">
      <h2 class="text-xl font-bold text-neutral-950">4. Build.</h2>
      <p class="mt-2 leading-relaxed text-neutral-800">The code is generated from the reviewed patterns: the same rules always give the same code. You get the reviewed bundle and build from it.</p>
      <p class="mt-4 leading-relaxed text-neutral-800"><strong class="text-neutral-950">Try it now</strong> (beta): <a class="underline decoration-current/40 underline-offset-2 hover:decoration-current" href="{% link readme.md %}">Start here</a></p>
    </li>
  </ol>

  <details class="raised rounded-2xl p-6 [&_summary]:cursor-pointer">
    <summary class="font-medium text-neutral-900">Read more</summary>
    <ul class="mt-4 list-disc space-y-2 pl-5 leading-relaxed text-neutral-800 [&_a]:underline [&_a]:decoration-current/40 [&_a]:underline-offset-2 [&_a:hover]:decoration-current">
      <li><a href="{% link how/method.md %}">The method</a></li>
      <li><a href="{% link how/GRACE-lang.md %}">The language</a></li>
      <li><a href="{% link how/pressure-testing.md %}">How a pattern is pressure-tested</a></li>
    </ul>
  </details>
</div>
