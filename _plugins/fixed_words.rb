# A rule's fixed words explain themselves (unit `site: a rule's fixed words explain themselves, tried on Task`, Scott
# 2026-12-01 12:13 PM Central: "Sure and perhaps a link in docs or a title tag?"). What each fixed word means is written
# once, in how/GRACE-lang.md under the heading The fixed words (bf8e2cef), as one `Term <WORD>: <line>` declaration
# each; this file reads those lines at the build and writes no meaning of its own.
#
# The generator makes the reading key, "How to read a rule" (how/how-to-read-a-rule.html): each word, its line and one
# example line from the library, each word under its own anchor. The hook works on each page `fixed_words.pages` in
# _config.yml names, and on no other: in a rule's code block each fixed word carries its line as a title (the same
# text as the key's), each bracketed name that is a heading of the page links to that heading, and one link at the top
# leads to the key. All of it is done here, at the build, and none of it runs in the browser; the words look as they
# did until they are hovered.
require "json"

module GraceFixedWords
  GRAMMAR = "how/GRACE-lang.md"
  HEADING = "The fixed words"
  KEY_DIR = "how"
  KEY_NAME = "how-to-read-a-rule.md"     # Markdown, so the build converts it; served as how-to-read-a-rule.html
  KEY_TITLE = "How to read a rule"
  # a rule line: its label (a family and a number: `Operation 35`, `Non-goal 4`, an indented `Invariant 2.1`,
  # `Sizing 5a`, `open invocations 3`), a colon, the rule
  RULE = /\A\s*[A-Za-z][A-Za-z' -]*? \d+[a-z]?(?:\.\d+[a-z]?)*: \S/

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
    alts = words(site).map { |w| w[:word] }.sort_by { |w| -w.length }.map { |w| Regexp.escape(w) }
    /(?<![A-Za-z0-9_])(#{alts.join("|")})(?![A-Za-z0-9_])/
  end

  # read again at each build, so `npm run dev` picks up an edited line
  def forget
    @words = nil
    @theme_words = nil
  end

  def pages_switched(site)
    Array((site.config["fixed_words"] || {})["pages"])
  end

  def key_url(site)
    "#{site.baseurl}/#{KEY_DIR}/#{KEY_NAME.sub(/\.md\z/, ".html")}"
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
      words = GraceFixedWords.words(site)
      pattern = GraceFixedWords.word_pattern(site)
      examples = examples(site, pattern)
      page = Jekyll::PageWithoutAFile.new(site, site.source, GraceFixedWords::KEY_DIR, GraceFixedWords::KEY_NAME)
      page.data["title"] = GraceFixedWords::KEY_TITLE
      page.data["nav_exclude"] = true
      page.data["render_with_liquid"] = false
      page.content = body(site, words, examples)
      site.pages << page
    end

    # each word's example: the shortest rule line of an atom's page that holds the word, a whole rule before the opening
    # line of a group (one that ends in a colon), the first page and line on a tie
    def examples(site, pattern)
      best = {}
      atoms = site.pages.select { |p| p.relative_path =~ %r{\Alibrary/atoms/[^/]+\.idd\z} }
      atoms.sort_by(&:relative_path).each do |p|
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

    def body(site, words, examples)
      out = []
      out << "# #{GraceFixedWords::KEY_TITLE}"
      out << ""
      out << "A rule of a pattern is one sentence of plain English with a few words in capitals. Those are the fixed words: " \
             "each means one thing, the same in every rule of every pattern. Each is here with its one line and one rule " \
             "of the library that uses it. The lines are written once, in [GRACE lang](#{site.baseurl}/how/GRACE-lang.html#the-fixed-words), " \
             "and this page is built from them."
      group = nil
      words.each do |w|
        if w[:group] != group
          group = w[:group]
          out << ""
          out << "## #{group}" if group
        end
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
          out << "From [#{ex[:page].data["title"] || ex[:page].name}](#{url})."
        else
          out << "No rule of the library uses it yet."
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
  # holds a rule is coloured here instead, by the same steps with the same classes and the same word lists (the theme's
  # assets/js/grace-words.js), and its class `language-plaintext` becomes `grace-rules`, which the script does not
  # select. The words look as the script left them; every other block, and every other page, is the script's as before.
  MODAL = "text-orange-700"
  WORD = "text-violet-700"
  ACTION = "text-sky-700"
  LABEL = "opacity-50"
  SURFACE = "opacity-60"
  # kramdown's plain block; in a list item it puts spaces between the two closing tags
  BLOCK = %r{<div class="language-plaintext highlighter-rouge"><div class="highlight"><pre class="highlight"><code>(.*?)</code></pre></div>(\s*)</div>}m

  def self.theme_words(site)
    @theme_words ||= {}
    @theme_words[site.source] ||= begin
      path = File.join(site.theme.root, "assets/js/grace-words.js")
      js = File.read(path, encoding: "utf-8")
      JSON.parse(js[js.index("{")..js.rindex("}")])
    end
  end

  def self.span(cls, s)
    %(<span class="#{cls}">#{s}</span>)
  end

  # grace-highlight.js's token step: a bracketed name, MUST NOT, or a run of two or more capitals
  def self.colour(body, tw, &bracket)
    modal = /\b(?:MUST NOT|#{tw["modal"].join("|")})\b/
    reserved = /\b(?:#{tw["reserved"].join("|")})\b/
    body.gsub(/(\[[^\]\n]+\])|\b(MUST NOT|[A-Z]{2,})\b|([^\[A-Z]+|[\[A-Z])/) do
      t = Regexp.last_match(0)
      if Regexp.last_match(1) then bracket ? bracket.call(t) : span(ACTION, escape(t))
      elsif Regexp.last_match(2) then t.match?(modal) ? span(MODAL, t) : t.match?(reserved) ? span(WORD, t) : escape(t)
      else escape(t)
      end
    end
  end

  # one line of a rule block: grace-highlight.js's line(), and on a rule line each fixed word inside a span that carries
  # its line as a title, and each bracketed name that is a heading of the page inside a link to it
  def self.line(text, site, heads)
    tw = theme_words(site)
    surface = /\A(\s*)((?:#{tw["surface"].join("|")}):)(.*)\z/
    if (m = text.match(surface))
      return escape(m[1]) + span(SURFACE, escape(m[2] + m[3]))
    end
    lead = ""
    body = text
    if (l = text.match(/\A(\s*)([A-Z][A-Za-z ]*? \d+(?:\.\d+)?[a-z]?:)/))
      lead = escape(l[1]) + span(LABEL, escape(l[2]))
      body = text[l[0].length..]
    end
    return lead + colour(body, tw) unless text =~ RULE
    lines = words(site).to_h { |w| [w[:word], w[:line]] }
    link = lambda do |t|
      id = heads[t[1..-2]]
      id ? %(<a class="rule-name" href="##{id}">#{span(ACTION, escape(t))}</a>) : span(ACTION, escape(t))
    end
    # a fixed word is found first, the longest first; inside it, and around it, the tokens are coloured as the script does
    out = +""
    at = 0
    body.scan(word_pattern(site)) do
      m = Regexp.last_match
      out << colour(body[at...m.begin(0)], tw, &link)
      out << %(<span class="fixed-word" title="#{escape(lines.fetch(m[1]))}">#{colour(m[1], tw)}</span>)
      at = m.end(0)
    end
    lead + out + colour(body[at..], tw, &link)
  end

  def self.dress(site, html)
    heads = headings(html)
    html = html.gsub(BLOCK) do
      whole, inner, gap = Regexp.last_match(0), Regexp.last_match(1), Regexp.last_match(2)
      text = unescape(inner)
      next whole unless !inner.include?("<") && text.each_line.any? { |l| l =~ RULE }
      coloured = text.split("\n", -1).map { |l| line(l, site, heads) }.join("\n")
      %(<div class="grace-rules highlighter-rouge"><div class="highlight"><pre class="highlight"><code>#{coloured}</code></pre></div>#{gap}</div>)
    end
    html.sub("</h1>", %(</h1>\n<p class="fixed-words-key"><a href="#{key_url(site)}">#{KEY_TITLE}</a></p>))
  end
end

Jekyll::Hooks.register :site, :after_reset do |_site|
  GraceFixedWords.forget
end

Jekyll::Hooks.register :pages, :post_convert do |page|
  next unless GraceFixedWords.pages_switched(page.site).include?(page.relative_path)
  page.content = GraceFixedWords.dress(page.site, page.content)
end
