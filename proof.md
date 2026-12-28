---
title: Proof
front_bare: true
hero:
  h1: Proof
---
{%- comment -%}
Proof (unit `site: the front and the docs split, Home first`, revised 2026-12-09). The words are Scott's, word for word:
grace-council assets/design/front-copy.md, "Proof" (Scott, 2026-12-09 1:49 PM Central: "This is good but in needs todo
1.1"), so it is written for the shared to-do app and goes live when sharing does. Evidence (evidence.md) stays in the
docs as its long form.

Read from the system, never retyped: the stories are Shared Todo's Jobs (_plugins/front_jobs.rb), each shown once the
module that brings it is live (_data/front.yml's modules, _config.yml's front_live_modules) and marked proven once
`proof: Shared Todo's stories proven end to end` has proven it (_data/front.yml's proven); the counts and their dates are
_data/stats.json's (tools/taxonomy/generate_graph.py).

The numbers say only what was counted (the 21:01Z decisions of 2026-12-09, by Scott's session under his "whatever you
thing", applied in unit `site: the front's preview takes Scott's notes`): the first line is the patterns' own models'
states (`states_models_millions`), the twins' line carries their own count (`twins`), and the date is the span of the
counted ledger lines (`states_counted_from` to `states_counted`). The cost block and the ladder's Measurement door are
left off until a ledger is measured: evidence/measurement.md's last row is 2026-06-04.
{%- endcomment -%}
{%- assign stats = site.data.stats %}
{%- assign front = site.data.front %}
{%- assign live = site.front_live_modules | default: empty %}
{%- capture stories %}
  {%- for job in site.data.shared_todo_jobs %}
    {%- assign shown = false %}
    {%- for module in front.modules %}
      {%- if module.jobs contains job.n and live contains module.name %}{% assign shown = true %}{% endif %}
    {%- endfor %}
    {%- if shown %}
      <li>{{ job.title }}{% if front.proven contains job.n %} <span class="ml-1 rounded-full border border-brand-600/40 px-2 py-0.5 text-xs font-medium text-brand-700">proven</span>{% endif %}</li>
    {%- endif %}
  {%- endfor %}
{%- endcapture %}
{%- comment %}The span of the counted lines' dates, its month and year said once where they are shared.{% endcomment %}
{%- assign from = stats.states_counted_from %}
{%- assign to = stats.states_counted %}
{%- assign from_month = from | slice: 0, 7 %}
{%- assign to_month = to | slice: 0, 7 %}
{%- assign from_year = from | slice: 0, 4 %}
{%- assign to_year = to | slice: 0, 4 %}
{%- if from == to %}
  {%- capture counted %}{{ to | date: "%-d %B %Y" }}{% endcapture %}
{%- elsif from_month == to_month %}
  {%- capture counted %}{{ from | date: "%-d" }} to {{ to | date: "%-d %B %Y" }}{% endcapture %}
{%- elsif from_year == to_year %}
  {%- capture counted %}{{ from | date: "%-d %B" }} to {{ to | date: "%-d %B %Y" }}{% endcapture %}
{%- else %}
  {%- capture counted %}{{ from | date: "%-d %B %Y" }} to {{ to | date: "%-d %B %Y" }}{% endcapture %}
{%- endif %}
<div class="grid gap-6">
  <section class="raised rounded-2xl p-6 md:p-10">
    <h2 class="text-2xl font-bold tracking-tight text-neutral-950">The app</h2>
    <p class="mt-4 max-w-3xl leading-relaxed text-neutral-800">The to-do app, with lists you share. It is small on purpose: the first whole thing built from the library, every rule on its page written in plain English and checked before its code was built.</p>
    <p class="mt-6 flex flex-wrap gap-4">
      <a class="inline-block rounded-lg bg-neutral-900 px-5 py-3 font-medium text-white no-underline transition hover:bg-neutral-700 motion-reduce:transition-none" href="https://todo.gracecommons.dev/">Open the to-do app</a>
      <a class="inline-block rounded-lg border border-neutral-500/40 px-5 py-3 font-medium text-neutral-900 no-underline transition hover:bg-neutral-500/20 motion-reduce:transition-none" href="{% link library/apps/shared-todo/index.md %}">Read its patterns</a>
    </p>
  </section>

  {%- if stories contains "<li>" %}
  <section class="raised rounded-2xl p-6 md:p-10">
    <h2 class="text-2xl font-bold tracking-tight text-neutral-950">Its stories, in plain words</h2>
    <ul class="mt-4 max-w-3xl list-disc space-y-2 pl-5 leading-relaxed text-neutral-800">
      {{ stories }}
    </ul>
  </section>
  {%- endif %}

  <section class="raised rounded-2xl p-6 md:p-10">
    <h2 class="text-2xl font-bold tracking-tight text-neutral-950">The numbers</h2>
    <ul class="mt-4 max-w-3xl list-disc space-y-2 pl-5 leading-relaxed text-neutral-800 [&_a]:underline [&_a]:decoration-current/40 [&_a]:underline-offset-2 [&_a:hover]:decoration-current">
      <li>The library holds {{ stats.patterns }} atoms and app pages today, {{ stats.done }} of them marked done. <a href="{% link log/roadmap.md %}">See each one, with its status and date</a></li>
      <li>The machine walked {{ stats.states_models_millions }} million situations the patterns can get into, within the bounds each spec declares. Zero failures.</li>
      <li>We broke the rules on purpose, {{ stats.twins }} times. The checks caught every one.</li>
      <li>Counted {{ counted }}. The checks run in public; anyone can run them again. <a href="{% link evidence/verify.md %}">Run them yourself</a></li>
    </ul>
  </section>

  <section class="raised rounded-2xl p-6 md:p-10">
    <h2 class="text-2xl font-bold tracking-tight text-neutral-950">Proved, so far</h2>
    {%- assign proof = stats.proof %}
    {%- assign named = proof.named %}
    {%- capture names %}{% for n in named %}{% if forloop.first %}{% elsif forloop.last %} and {% else %}, {% endif %}{{ n }}{% endfor %}{% endcapture %}
    <p class="mt-4 max-w-3xl leading-relaxed text-neutral-800">{% if named.size == 0 %}No pattern carries a finished Rocq proof yet.{% else %}{{ named.size }} pattern{% if named.size != 1 %}s{% endif %} carried finished Rocq proofs on {{ proof.read }}: <strong class="text-neutral-950">{{ names }}</strong>.{% endif %} Each proof is about the generated code and sits beside it. The other to-do patterns have their statements generated and their proofs still to come.</p>
    <p class="mt-4 max-w-3xl leading-relaxed text-neutral-800">Of the {{ proof.generated }} statements generated for the to-do patterns on {{ proof.read }}, {{ proof.proved }} are proved, {{ proof.false }} are shown false and {{ proof.open }} are still open.</p>
  </section>

  <details class="raised rounded-2xl p-6 md:p-10 [&_summary]:cursor-pointer">
    <summary class="font-medium text-neutral-900">Read more: the ladder</summary>
    <p class="mt-4 max-w-3xl leading-relaxed text-neutral-800">For skeptics and developers, the doors, in order of distrust:</p>
    <div class="mt-4 overflow-x-auto">
      <table class="w-full min-w-[36rem] text-left text-sm leading-relaxed text-neutral-800 [&_a]:underline [&_a]:decoration-current/40 [&_a]:underline-offset-2 [&_a:hover]:decoration-current">
        <thead class="border-b border-neutral-500/30 text-xs uppercase tracking-wide text-neutral-600">
          <tr><th scope="col" class="py-2 pr-4 font-medium">Rung</th><th scope="col" class="py-2 pr-4 font-medium">The question it answers</th><th scope="col" class="py-2 font-medium">The door</th></tr>
        </thead>
        <tbody class="divide-y divide-neutral-500/20 align-top">
          <tr><th scope="row" class="py-3 pr-4 font-medium text-neutral-950">It runs</th><td class="py-3 pr-4">"Is this real software or a paper exercise?"</td><td class="py-3"><a href="https://todo.gracecommons.dev/">The to-do app</a> – a live deployment, built from named patterns</td></tr>
          <tr><th scope="row" class="py-3 pr-4 font-medium text-neutral-950">You can check it</th><td class="py-3 pr-4">"Why should I believe your numbers?"</td><td class="py-3"><a href="{% link evidence/verify.md %}">Verify It Yourself</a> – the full evidence chain, re-runnable from a cold clone, negative control included</td></tr>
          <tr><th scope="row" class="py-3 pr-4 font-medium text-neutral-950">It is continuously checked</th><td class="py-3 pr-4">"What about next week?"</td><td class="py-3"><a href="{% link evidence/status.md %}">Live Status</a> – the CI gates, rendered from GitHub's record, never hand-written</td></tr>
          <tr><th scope="row" class="py-3 pr-4 font-medium text-neutral-950">It is enforced</th><td class="py-3 pr-4">"Which of the grammar's must-reject rules does the checker really hold?"</td><td class="py-3"><a href="{% link evidence/enforcement.md %}">What the checker enforces</a> – each rule, the check that holds it, and what slips through</td></tr>
        </tbody>
      </table>
    </div>
    <p class="mt-4 max-w-3xl leading-relaxed text-neutral-800">One rung has no door here, on purpose: <em>proved</em>. The model checks and their broken twins live with the patterns; the Rocq proofs live with the generated code. The three that exist are named above.</p>
  </details>
</div>
