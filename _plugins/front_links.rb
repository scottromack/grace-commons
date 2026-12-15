# frozen_string_literal: true

# On the front (the pages whose layout is `front`), every link that leaves gracecommons.dev carries ↗ and opens a new
# tab, with no script (unit `site: the front and the docs split, Home first`, Scott's plan of 2026-12-09: "A link that
# leaves gracecommons.dev carries ↗ and opens a new tab; no popup"). A link that already names its target, or already
# ends in ↗, is left as written; a link within the site, or to an address under gracecommons.dev itself, is not
# touched. The to-do app (todo.gracecommons.dev) is another site, so it counts as leaving.
module GraceFrontLinks
  ANCHOR = %r{<a\s([^>]*?)href="(https?://[^"]+)"([^>]*)>(.*?)</a>}m.freeze
  HOME = %r{\Ahttps?://(www\.)?gracecommons\.dev(/|\z)}.freeze
  NOTE = '<span class="sr-only"> (opens in a new tab)</span>'

  def self.mark(html)
    html.gsub(ANCHOR) do
      before, url, after, text = Regexp.last_match.captures
      attrs = "#{before}#{after}"
      next Regexp.last_match[0] if url.match?(HOME) || attrs.include?("target=")

      text = "#{text} ↗" unless text.rstrip.end_with?("↗")
      %(<a #{before}href="#{url}"#{after} target="_blank" rel="noopener">#{text}#{NOTE}</a>)
    end
  end
end

Jekyll::Hooks.register :pages, :post_render do |page|
  next unless page.data["layout"] == "front" && page.output

  page.output = GraceFrontLinks.mark(page.output)
end
