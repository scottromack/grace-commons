# A rule's reserved words explain themselves (unit `site: a rule's fixed words explain themselves, tried on Task`, Scott
# 2026-12-01 12:13 PM Central: "Sure and perhaps a link in docs or a title tag?"), on every pattern, one colour for each
# group (unit `site: the fixed words on every pattern, one colour for each group`, Scott 2026-12-03 12:20 to 12:32 PM
# Central). What each reserved word means, and the group it stands in, is written once, in how/GRACE-lang.md under the
# heading Reserved words (bf8e2cef): a group's line ("Must and may:"), then one `Term <WORD>: <line>` declaration for each
# of its words. This file reads those lines at the build and writes no meaning of its own. The groups the key and the
# colours follow, and their classes, are the theme's one table (jtd-inks tools/grace-words.mjs, written into its
# assets/js/grace-words.js), read here as the theme's script reads it, so the two cannot differ: GRACE lang's groups, the
# time words together as Timing (Scott, 2026-12-03 12:51 PM Central). The key is a definition list in straight Tailwind
# classes, small and tight, each group's heading in its colour (unit `site: the fixed words key, smaller, straight Tailwind,
# magenta for Authority`, Scott 2026-12-04 11:11 and 11:12 AM Central: "the h4s are huge", "pretty sure definition list
# would be better"); the site's stylesheet reads this file as a source for them.
#
# The key is GRACE lang's own first section (unit `method: GRACE lang is its own overview, each section folded under a plain
# summary`, Scott 2026-12-03 1:11 to 1:15 PM Central: "it would make the full version slightly longer but it would be SSOT.
# We already have too many pages"): on how/GRACE-lang.html, under the anchor #reserved-words, each group in its colour and
# each word with its one line, open; every numbered section after it folds its body under its plain summary, the NOTE: line
# that opens the section. The page "How to read a rule" (how/how-to-read-a-rule.html) and each pattern's own key
# (how/how-to-read-a-rule/<page>.html) are gone, each address a redirect to that anchor. The hook works on each page
# `reserved_words` in _config.yml switches on, and on no other: in a rule's code block each reserved word carries its line as a
# title (the same text as the key's), each bracketed name that is a heading of the page links to that heading, and one link
# at the top leads to the key. All of it is done here, at the build, and none of it runs in the browser: a link to an anchor
# inside a folded section, and a browser's search for text inside one, open the section by the browser's own handling of
# <details> (measured 2026-12-04 in Chrome 158 and WebKit 26, Safari's engine, with script off), so no script is added.
require "json"

module GraceReservedWords
  GRAMMAR = "how/GRACE-lang.md"
  HEADING = "Reserved words"
  KEY_TITLE = "How to read a rule"     # the patterns' link to the key
  KEY_ID = "reserved-words"           # the key's anchor on GRACE lang's page
  LINES_ID = "reserved-words-lines"   # the heading the lines are written under, in section 3
  OLD_ID = "the-fixed-words"          # the key's anchor before the rename, kept on the key
  OLD_KEY = "/how/how-to-read-a-rule"  # the key's old address, and its folder of each pattern's key; each now redirects
  # a rule line: its label (a family and a number: `Operation 35`, `Non-goal 4`, an indented `Invariant 2.1`,
  # `Sizing 5a`, `open invocations 3`), a colon, the rule
  RULE = /\A\s*[A-Za-z][A-Za-z' -]*? \d+[a-z]?(?:\.\d+[a-z]?)*: \S/
  # the same label, taken apart: the indentation, then the label with its colon (the theme's script reads it so)
  LABEL = /\A(\s*)([A-Za-z][A-Za-z' -]*? \d+[a-z]?(?:\.\d+[a-z]?)*:)(?= \S)/

  module_function

  # [{word:, line:, group:, anchor:}] in the grammar's order, read from the Term lines under the heading
  def words(site)
    @words ||= {}
    @words[site.source] ||= begin
      text = File.read(File.join(site.source, GRAMMAR), encoding: "utf-8")
      out = []
      group = nil
      inside = false
      text.each_line do |raw|
        line = raw.chomp
        if line =~ /\A(#+) (.*)\z/
          break if inside
          inside = (Regexp.last_match(2).strip == HEADING)
          next
        end
        next unless inside
        if line =~ /\ATerm ([A-Z]+(?: [A-Z]+)*): (.+)\z/
          word = Regexp.last_match(1)
          out << { word: word, line: Regexp.last_match(2).strip, group: group, anchor: word.downcase.tr(" ", "-") }
        elsif line =~ /\A([A-Z][^:]*):\z/
          group = Regexp.last_match(1)
        end
      end
      raise "#{GRAMMAR}: no Term line under #### #{HEADING}" if out.empty?
      out
    end
  end

  # one pattern for every reserved word, the longest first, so MUST NOT is read before MUST and ONLY IF before IF;
  # a word stands alone (Casing 3: a lower-case or run-in token is no reserved word)
  def word_pattern(site)
    @word_pattern ||= {}
    @word_pattern[site.source] ||= begin
      alts = words(site).map { |w| w[:word] }.sort_by { |w| -w.length }.map { |w| Regexp.escape(w) }
      /(?<![A-Za-z0-9_])(#{alts.join("|")})(?![A-Za-z0-9_])/
    end
  end

  # the theme's script's token step: a bracketed name, or a reserved word
  def token_pattern(site)
    @token_pattern ||= {}
    @token_pattern[site.source] ||= /(\[[^\]\n]+\])|#{word_pattern(site)}/
  end

  # a note line: WHY:, UX:, PROVISIONAL: or NOTE: (the force prefixes, the theme's "surface" words)
  def surface_pattern(site)
    @surface_pattern ||= {}
    @surface_pattern[site.source] ||= /\A(\s*)((?:#{theme_words(site)["surface"].join("|")}):)(.*)\z/
  end

  # each reserved word to its line
  def word_lines(site)
    @word_lines ||= {}
    @word_lines[site.source] ||= words(site).to_h { |w| [w[:word], w[:line]] }
  end

  # the theme's assets/js/grace-words.js: {"surface" => [...], "groups" => [{"name", "words", "class"}], "classes" => {...}}
  def theme_words(site)
    @theme_words ||= {}
    @theme_words[site.source] ||= begin
      path = File.join(site.theme.root, "assets/js/grace-words.js")
      js = File.read(path, encoding: "utf-8")
      tw = JSON.parse(js[js.index("{")..js.rindex("}")])
      unless tw["groups"] && tw["classes"]
        raise "#{path}: no groups or classes; the theme is older than one colour for each group of reserved words"
      end
      tw
    end
  end

  # the theme's groups, each word in it with its line from the grammar: [{name:, class:, words: [word hash]}]; the theme's
  # words and the grammar's must be the same, each once, or the build stops (regenerate grace-words.js)
  def groups(site)
    @groups ||= {}
    @groups[site.source] ||= begin
      by = words(site).to_h { |w| [w[:word], w] }
      tw = theme_words(site)["groups"]
      have = tw.flat_map { |g| g["words"] }
      if have.sort != by.keys.sort || have.uniq.size != have.size
        raise "the theme's grace-words.js groups #{have.inspect}, not #{GRAMMAR}'s reserved words #{by.keys.inspect}; regenerate it"
      end
      tw.map { |g| { name: g["name"], class: g["class"], words: g["words"].map { |w| by.fetch(w) } } }
    end
  end

  # each reserved word to its group's class; nil where the table gives the group no colour
  def word_classes(site)
    @word_classes ||= {}
    @word_classes[site.source] ||= groups(site).flat_map { |g| g[:words].map { |w| [w[:word], g[:class]] } }.to_h
  end

  # read again at each build, so `npm run dev` picks up an edited line
  def forget
    @words = nil
    @theme_words = nil
    @word_classes = nil
    @groups = nil
    @word_pattern = nil
    @token_pattern = nil
    @surface_pattern = nil
    @word_lines = nil
  end

  # `reserved_words: pages:` and `except:` in _config.yml, each a list of paths or globs
  def switched?(site, rel)
    conf = site.config["reserved_words"] || {}
    hit = ->(list) { Array(list).any? { |g| File.fnmatch?(g, rel, File::FNM_PATHNAME) } }
    hit.call(conf["pages"]) && !hit.call(conf["except"])
  end

  # the key's address: GRACE lang's page where the site serves it (under /docs/ since `site: the front and the docs
  # split, Home first`), read from the page, so a move of the page moves the link
  def key_url(site)
    "#{site.baseurl}#{grammar_url(site)}##{KEY_ID}"
  end

  def grammar_url(site)
    page = site.pages.find { |p| p.relative_path.sub(%r{\A/}, "") == GRAMMAR } or raise "#{GRAMMAR}: no such page"
    page.url
  end

  def slug(page)
    File.basename(page.relative_path).sub(/\.[^.]+\z/, "")
  end

  def escape(s)
    s.gsub("&", "&amp;").gsub("<", "&lt;").gsub(">", "&gt;").gsub('"', "&quot;")
  end

  def unescape(s)
    s.gsub("&lt;", "<").gsub("&gt;", ">").gsub("&quot;", '"').gsub("&#39;", "'").gsub("&amp;", "&")
  end

  class Generator < Jekyll::Generator
    priority :low

    # each old key's address answers with a redirect to the key on GRACE lang's page: the page "How to read a rule", and
    # one for each switched page, as the pages had them
    def generate(site)
      GraceReservedWords.groups(site) # the theme's groups; a word the theme and the grammar do not share stops the build
      to = "#{GraceReservedWords.grammar_url(site)}##{GraceReservedWords::KEY_ID}"
      olds = ["#{GraceReservedWords::OLD_KEY}.html"]
      seen = {}
      site.pages.select { |p| GraceReservedWords.switched?(site, p.relative_path) }.sort_by(&:relative_path).each do |p|
        slug = GraceReservedWords.slug(p)
        raise "reserved words: #{p.relative_path} and #{seen[slug]} would share a key, #{slug}" if seen[slug]
        seen[slug] = p.relative_path
        olds << "#{GraceReservedWords::OLD_KEY}/#{slug}.html"
      end
      olds.each do |from|
        page = JekyllRedirectFrom::RedirectPage.from_paths(site, from, to)
        page.data["nav_exclude"] = true
        page.data["search_exclude"] = true
        site.pages << page
      end
    end
  end

  # The key, as GRACE lang's first section: its heading, then each group of the theme's table under its heading in its
  # group's class, each word with its line, open; straight Tailwind classes, the stylesheet adds none of its own. The list
  # is not-prose, so the typography plugin's margins on dt and dd, which outrank a class on the element, do not apply
  KEY_HEAD = "mt-4 mb-1 text-sm font-semibold"
  KEY_LIST = "not-prose mb-3 grid grid-cols-1 gap-x-6 text-sm leading-snug sm:grid-cols-[11rem_1fr] sm:gap-y-1"
  KEY_WORD = "font-mono font-semibold"
  KEY_LINE = "mb-1.5 sm:mb-0"

  def self.key(site)
    out = +""
    out << %(<h3 id="#{KEY_ID}"><span id="#{OLD_ID}"></span>0. Reserved words</h3>\n)
    out << %(<details class="grace-fold" open><summary>The words in capitals in a rule. Each means one thing, the same in ) +
           %(every rule of every pattern, and each group of them has its colour. Each line is written once, in ) +
           %(<a href="##{LINES_ID}">section 3</a>, and this key is built from it.</summary>\n)
    groups(site).each do |g|
      id = "reserved-words-#{g[:name].downcase.gsub(/[^a-z0-9]+/, "-")}"
      out << %(<h4 id="#{id}" class="#{[KEY_HEAD, g[:class]].compact.join(" ")}">#{escape(g[:name])}</h4>\n)
      out << %(<dl class="#{KEY_LIST}">\n)
      g[:words].each do |w|
        word = g[:class] ? %(<span class="#{g[:class]}">#{escape(w[:word])}</span>) : escape(w[:word])
        out << %(<dt id="#{w[:anchor]}" class="#{KEY_WORD}">#{word}</dt>)
        out << %(<dd class="#{KEY_LINE}">#{escape(w[:line])}</dd>\n)
      end
      out << "</dl>\n"
    end
    out << "</details>\n<hr />\n"
  end

  # GRACE lang's page: the key first, then each numbered section's body folded under its summary, the NOTE: line under
  # its heading; the section's rules, terms and WHY: lines are inside the fold as written, so the source is the one text
  def self.fold(page, html)
    site = page.site
    html = html.sub(%(<h4 id="#{KEY_ID}">), %(<h4 id="#{LINES_ID}">))
    first = html.index("<h3 ") or raise "#{GRAMMAR}: no numbered section"
    head = html[0...first]
    sections = html[first..].split(/(?=<h3 )/)
    folded = sections.map do |sec|
      m = sec.match(%r{\A(<h3 [^>]*>(.*?)</h3>)\s*<p>NOTE: (.*?)</p>\s*(.*?)(\s*<hr />\s*)?\z}m)
      raise "#{GRAMMAR}: the section #{sec[/<h3 [^>]*>(.*?)<\/h3>/m, 1]} opens with no NOTE: line to fold under" unless m
      heading, summary, body, rule = m[1], m[3], m[4], m[5]
      %(#{heading}\n<details class="grace-fold"><summary>#{summary}</summary>\n#{body}\n</details>#{rule || "\n"})
    end
    head + key(site) + folded.join
  end

  # the page's headings, as kramdown wrote them: the text of each to its id, the first heading of a text winning
  def self.headings(html)
    map = {}
    html.scan(%r{<h[1-6] id="([^"]+)"[^>]*>(.*?)</h[1-6]>}m) do |id, inner|
      text = unescape(inner.gsub(/<[^>]+>/, "")).strip
      map[text] ||= id
    end
    map
  end

  # The theme colours a rule block in the browser (jtd-inks assets/js/grace-highlight.js): it sets each plain code
  # block's HTML from its text, which would take off a title or a link written here. So on a switched page a block that
  # holds a rule is coloured here instead, by the same steps with the same classes and the same words, and its class
  # `language-plaintext` becomes `grace-rules`, which the script does not select. The words look as the script would
  # colour them; every other block, and every other page, is the script's as before.
  # kramdown's plain block; in a list item it puts spaces between the two closing tags
  BLOCK = %r{<div class="language-plaintext highlighter-rouge"><div class="highlight"><pre class="highlight"><code>(.*?)</code></pre></div>(\s*)</div>}m

  # the script's span(): nothing to wrap, or no class, is the text alone
  def self.span(cls, s)
    cls && !s.empty? ? %(<span class="#{cls}">#{s}</span>) : s
  end

  # one line of a rule block: grace-highlight.js's line(), and on a rule line each reserved word inside a span that carries
  # its line as a title, and each bracketed name that is a heading of the page inside a link to it
  def self.line(text, site, heads)
    tw = theme_words(site)
    c = tw["classes"]
    if (m = text.match(surface_pattern(site)))
      return escape(m[1]) + span(c["surface"], escape(m[2] + m[3]))
    end
    r = text.match(LABEL)
    plain = r ? c["plain"] : nil # gray only on a rule line
    lead = ""
    body = text
    if r
      lead = escape(r[1]) + span(c["label"], escape(r[2]))
      body = text[r[0].length..]
    end
    lines = word_lines(site)
    classes = word_classes(site)
    out = +""
    at = 0
    body.scan(token_pattern(site)) do
      m = Regexp.last_match
      out << span(plain, escape(body[at...m.begin(0)]))
      if m[1]
        name = span(c["action"], escape(m[1]))
        id = r && heads[m[1][1..-2]]
        out << (id ? %(<a class="rule-name" href="##{id}">#{name}</a>) : name)
      else
        word = span(classes[m[2]] || plain, m[2])
        out << (r ? %(<span class="reserved-word" title="#{escape(lines.fetch(m[2]))}">#{word}</span>) : word)
      end
      at = m.end(0)
    end
    lead + out + span(plain, escape(body[at..]))
  end

  def self.dress(page, html)
    site = page.site
    heads = headings(html)
    html = html.gsub(BLOCK) do
      whole, inner, gap = Regexp.last_match(0), Regexp.last_match(1), Regexp.last_match(2)
      text = unescape(inner)
      next whole unless !inner.include?("<") && text.each_line.any? { |l| l =~ RULE }
      coloured = text.split("\n", -1).map { |l| line(l, site, heads) }.join("\n")
      %(<div class="grace-rules highlighter-rouge"><div class="highlight"><pre class="highlight"><code>#{coloured}</code></pre></div>#{gap}</div>)
    end
    html.sub("</h1>", %(</h1>\n<p class="reserved-words-key"><a href="#{key_url(site)}">#{KEY_TITLE}</a></p>))
  end
end

Jekyll::Hooks.register :site, :after_reset do |_site|
  GraceReservedWords.forget
end

Jekyll::Hooks.register :pages, :post_convert do |page|
  if page.relative_path == GraceReservedWords::GRAMMAR
    page.content = GraceReservedWords.fold(page, page.content)
  elsif GraceReservedWords.switched?(page.site, page.relative_path)
    page.content = GraceReservedWords.dress(page, page.content)
  end
end
