# A rule's fixed words explain themselves (unit `site: a rule's fixed words explain themselves, tried on Task`, Scott
# 2026-12-01 12:13 PM Central: "Sure and perhaps a link in docs or a title tag?"), on every pattern, one colour for each
# group (unit `site: the fixed words on every pattern, one colour for each group`, Scott 2026-12-03 12:20 to 12:32 PM
# Central). What each fixed word means, and the group it stands in, is written once, in how/GRACE-lang.md under the
# heading The fixed words (bf8e2cef): a group's line ("Must and may:"), then one `Term <WORD>: <line>` declaration for each
# of its words. This file reads those lines at the build and writes no meaning of its own. The groups the key and the
# colours follow, and their classes, are the theme's one table (jtd-inks tools/grace-words.mjs, written into its
# assets/js/grace-words.js), read here as the theme's script reads it, so the two cannot differ: GRACE lang's groups, the
# time words together as Timing (Scott, 2026-12-03 12:51 PM Central), which the key says in one line.
#
# The generator makes the reading key, "How to read a rule" (how/how-to-read-a-rule.html, in the menu under How Grace
# Works): each word under its group, its line and one example line from the library, each word under its own anchor;
# and one key for each switched page (how/how-to-read-a-rule/<page>.html), whose examples are that page's own rules where
# it has one. The hook works on each page `fixed_words` in _config.yml switches on, and on no other: in a rule's code block
# each fixed word carries its line as a title (the same text as the key's), each bracketed name that is a heading of the
# page links to that heading, and one link at the top leads to the page's key. All of it is done here, at the build, and
# none of it runs in the browser.
require "json"

module GraceFixedWords
  GRAMMAR = "how/GRACE-lang.md"
  HEADING = "The fixed words"
  KEY_DIR = "how"
  KEY_NAME = "how-to-read-a-rule.md"     # Markdown, so the build converts it; served as how-to-read-a-rule.html
  KEY_TITLE = "How to read a rule"
  KEY_NAV_ORDER = 3                      # under How Grace Works, after GRACE lang (2)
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

  # one pattern for every fixed word, the longest first, so MUST NOT is read before MUST and ONLY IF before IF;
  # a word stands alone (Casing 3: a lower-case or run-in token is no fixed word)
  def word_pattern(site)
    @word_pattern ||= {}
    @word_pattern[site.source] ||= begin
      alts = words(site).map { |w| w[:word] }.sort_by { |w| -w.length }.map { |w| Regexp.escape(w) }
      /(?<![A-Za-z0-9_])(#{alts.join("|")})(?![A-Za-z0-9_])/
    end
  end

  # the theme's script's token step: a bracketed name, or a fixed word
  def token_pattern(site)
    @token_pattern ||= {}
    @token_pattern[site.source] ||= /(\[[^\]\n]+\])|#{word_pattern(site)}/
  end

  # a note line: WHY:, UX:, PROVISIONAL: or NOTE: (the theme's surface words)
  def surface_pattern(site)
    @surface_pattern ||= {}
    @surface_pattern[site.source] ||= /\A(\s*)((?:#{theme_words(site)["surface"].join("|")}):)(.*)\z/
  end

  # each fixed word to its line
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
        raise "#{path}: no groups or classes; the theme is older than one colour for each group of fixed words"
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
        raise "the theme's grace-words.js groups #{have.inspect}, not #{GRAMMAR}'s fixed words #{by.keys.inspect}; regenerate it"
      end
      tw.map { |g| { name: g["name"], class: g["class"], words: g["words"].map { |w| by.fetch(w) } } }
    end
  end

  # each fixed word to its group's class; nil where the table gives the group no colour
  def word_classes(site)
    @word_classes ||= {}
    @word_classes[site.source] ||= groups(site).flat_map { |g| g[:words].map { |w| [w[:word], g[:class]] } }.to_h
  end

  # where a group of the key is not GRACE lang's, the one line that says so: GRACE lang's groups of its words
  def regrouped(group)
    from = group[:words].group_by { |w| w[:group] }
    return nil if from.keys == [group[:name]]
    parts = from.map do |g, ws|
      names = ws.map { |w| w[:word] }
      list = names.size > 1 ? "#{names[0..-2].join(", ")} and #{names[-1]}" : names[0]
      "#{list} under #{g}"
    end
    "GRACE lang lists #{parts.join(", and ")}; this key groups them as #{group[:name]}."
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

  # `fixed_words: pages:` and `except:` in _config.yml, each a list of paths or globs
  def switched?(site, rel)
    conf = site.config["fixed_words"] || {}
    hit = ->(list) { Array(list).any? { |g| File.fnmatch?(g, rel, File::FNM_PATHNAME) } }
    hit.call(conf["pages"]) && !hit.call(conf["except"])
  end

  def key_url(site, page = nil)
    rel = page ? "#{KEY_DIR}/#{KEY_NAME.sub(/\.md\z/, "")}/#{slug(page)}.html" : "#{KEY_DIR}/#{KEY_NAME.sub(/\.md\z/, ".html")}"
    "#{site.baseurl}/#{rel}"
  end

  def slug(page)
    File.basename(page.relative_path).sub(/\.[^.]+\z/, "")
  end

  # the rule lines of a page's fenced code blocks, from its Markdown: [[line, line number]]
  def rule_lines(text)
    out = []
    fence = false
    text.each_line.with_index(1) do |raw, n|
      line = raw.chomp
      if line =~ /\A\s*```/
        fence = !fence
        next
      end
      out << [line, n] if fence && line =~ RULE
    end
    out
  end

  def escape(s)
    s.gsub("&", "&amp;").gsub("<", "&lt;").gsub(">", "&gt;").gsub('"', "&quot;")
  end

  def unescape(s)
    s.gsub("&lt;", "<").gsub("&gt;", ">").gsub("&quot;", '"').gsub("&#39;", "'").gsub("&amp;", "&")
  end

  class Generator < Jekyll::Generator
    priority :low

    def generate(site)
      words = GraceFixedWords.groups(site) # the theme's groups; a word the theme and the grammar do not share stops the build
      pattern = GraceFixedWords.word_pattern(site)
      switched = site.pages.select { |p| GraceFixedWords.switched?(site, p.relative_path) }.sort_by(&:relative_path)
      library = examples(switched, pattern)
      site.pages << key(site, GraceFixedWords::KEY_DIR, GraceFixedWords::KEY_NAME, words, library, nil)
      seen = {}
      switched.each do |p|
        slug = GraceFixedWords.slug(p)
        raise "fixed words: #{p.relative_path} and #{seen[slug]} would share a key, #{slug}" if seen[slug]
        seen[slug] = p.relative_path
        own = library.merge(examples([p], pattern))
        dir = "#{GraceFixedWords::KEY_DIR}/#{GraceFixedWords::KEY_NAME.sub(/\.md\z/, "")}"
        site.pages << key(site, dir, "#{slug}.md", words, own, p)
      end
    end

    def key(site, dir, name, words, examples, for_page)
      page = Jekyll::PageWithoutAFile.new(site, site.source, dir, name)
      page.data["render_with_liquid"] = false
      if for_page
        # one key for each pattern, reached from its page only: not in the menu, the search or the sitemap
        page.data["title"] = "#{GraceFixedWords::KEY_TITLE}: #{title(for_page)}"
        page.data["nav_exclude"] = true
        page.data["search_exclude"] = true
        page.data["sitemap"] = false
        page.data["canonical_url"] = "#{site.config["url"]}#{GraceFixedWords.key_url(site)}"
      else
        page.data["title"] = GraceFixedWords::KEY_TITLE
        page.data["nav_order"] = GraceFixedWords::KEY_NAV_ORDER
      end
      page.content = body(site, words, examples, for_page)
      page
    end

    def title(page)
      page.data["title"] || page.name
    end

    # each word's example: the shortest rule line of the pages given that holds the word, a whole rule before the opening
    # line of a group (one that ends in a colon), the first page and line on a tie
    def examples(pages, pattern)
      best = {}
      pages.each do |p|
        GraceFixedWords.rule_lines(p.content.to_s).each do |raw, _n|
          line = raw.strip
          next if line.include?("`")
          rank = [line.end_with?(":") ? 1 : 0, line.length]
          line.scan(pattern).flatten.uniq.each do |w|
            have = best[w]
            best[w] = { line: line, page: p, rank: rank } if have.nil? || (rank <=> have[:rank]) < 0
          end
        end
      end
      best
    end

    def body(site, words, examples, for_page)
      out = []
      out << "# #{GraceFixedWords::KEY_TITLE}"
      out << ""
      from = if for_page
               "and one rule that uses it: a rule of [#{title(for_page)}](#{site.baseurl}#{for_page.url}) where " \
               "#{title(for_page)} has one, and one of the library otherwise"
             else
               "and one rule of the library that uses it"
             end
      out << "A rule of a pattern is one sentence of plain English with a few words in capitals. Those are the fixed words: " \
             "each means one thing, the same in every rule of every pattern, and each group of them has its colour. Each is " \
             "here with its one line #{from}. The lines are written once, in " \
             "[GRACE lang](#{site.baseurl}/how/GRACE-lang.html#the-fixed-words), and this page is built from them."
      words.each do |group|
        out << ""
        out << "## #{group[:name]}"
        out << "{: .#{group[:class]} }" if group[:class]
        if (line = GraceFixedWords.regrouped(group))
          out << ""
          out << %(<p class="fixed-words-regrouped">#{GraceFixedWords.escape(line)}</p>)
        end
        group[:words].each do |w|
          out << ""
          out << "### #{w[:word]}"
          out << "{: ##{w[:anchor]} }"
          out << ""
          # as HTML, so kramdown leaves the line as written (its typography would make "..." an ellipsis) and the key's
          # text stays the hover's text, character for character
          out << %(<p class="fixed-word-line">#{GraceFixedWords.escape(w[:line])}</p>)
          ex = examples[w[:word]]
          out << ""
          if ex
            url = "#{site.baseurl}#{ex[:page].url}"
            out << "```"
            out << ex[:line]
            out << "```"
            out << ""
            out << "From [#{title(ex[:page])}](#{url})."
          else
            out << "No rule of the library uses it yet."
          end
        end
      end
      out << ""
      out.join("\n")
    end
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

  # one line of a rule block: grace-highlight.js's line(), and on a rule line each fixed word inside a span that carries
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
        out << (r ? %(<span class="fixed-word" title="#{escape(lines.fetch(m[2]))}">#{word}</span>) : word)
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
    html.sub("</h1>", %(</h1>\n<p class="fixed-words-key"><a href="#{key_url(site, page)}">#{KEY_TITLE}</a></p>))
  end
end

Jekyll::Hooks.register :site, :after_reset do |_site|
  GraceFixedWords.forget
end

Jekyll::Hooks.register :pages, :post_convert do |page|
  next unless GraceFixedWords.switched?(page.site, page.relative_path)
  page.content = GraceFixedWords.dress(page, page.content)
end
