# Taxonomy — the generated views

`generate_graph.py` writes, from the corpus and nothing else, the views a reader opens instead of the pages: the Catalog ([`library/catalog.md`](../../library/catalog.md)) and the bond graph ([`library/graph.md`](../../library/graph.md)), both drawn by [`tools/grace/catalog.py`](../grace/catalog.py) from the atoms' need and offer lines; each app's connections page; and the site's card data, `_data/patterns.json` (read by `_includes/pattern-card.html`) and `_data/stats.json` (the counts a site page prints as `{{ site.data.stats.patterns }}`).

```bash
python3 tools/taxonomy/generate_graph.py .
```

The linter's `V-views-current` fails when a view differs from what the generator writes now. `test_stats.py` covers the counts.

The usage-derived classifier (`reverse_index.py`), the atoms page's table it fed (`generate_views.py`) and the taxonomy note (`library/atoms/_TAXONOMY.md`) left the tree on 2026-12-23 with the composition graph they read (unit `docs: the sweep's deletes`); git holds them.
