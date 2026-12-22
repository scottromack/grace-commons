# Every old address still answers (unit `library: the files match the tree`, Scott 2026-11-23): each page
# the move put in a folder gets a redirect from the address it had, read from _data/moves.json, the one
# record of the move, so no page carries the list itself. jekyll-redirect-from writes the redirects; this
# generator runs first and hands it each page's old addresses.
#
# The docs are served under /docs/ (unit `site: the front and the docs split, Home first`, Scott and his session
# 2026-12-07): each page moves.json's `served` names keeps its file and takes the address it had with the prefix in
# front, and that address redirects to the new one. The redirects of the earlier moves follow, since a redirect
# leads to the page's address as it now stands.
module GraceMoved
  class Generator < Jekyll::Generator
    priority :highest

    def generate(site)
      moves = site.data["moves"] or return
      back = {}
      moves.fetch("files", {}).each { |old, now| (back[now] ||= []) << old }
      moves.fetch("deleted", {}).each { |old, now| (back[now] ||= []) << old }
      served = moves.fetch("served", {})
      site.pages.each do |page|
        path = page.relative_path.sub(%r{\A/}, "")
        olds = (back[path] || []).map { |old| address(old) }
        # a page moved after the split also had its old path's address under the prefix (Contact Layer, 2026-12-22)
        olds += (back[path] || []).select { |old| GraceMoved.served?(served, old) }.map { |old| "/" + served["prefix"] + address(old)[1..] }
        moves.fetch("dirs", {}).each do |before, after|
          olds << address(before + path[after.length..]) if path.start_with?(after)
        end
        if GraceMoved.served?(served, path)
          was = page.url
          page.data["permalink"] = "/" + served["prefix"] + was.sub(%r{\A/}, "")
          page.instance_variable_set(:@url, nil) # the address is read again from the permalink
          page.data["grace_served_from"] = was
          olds << was
        end
        next if olds.empty?
        from = Array(page.data["redirect_from"])
        page.data["redirect_from"] = (from + olds).uniq
      end
    end

    # the address Jekyll gave a page at `old`: index.md and README.md answer as their folder
    def address(old)
      return "/" + old.sub(%r{(index|README)\.md\z}, "") if old =~ %r{(\A|/)(index|README)\.md\z}
      "/" + old.sub(/\.(md|idd)\z/, ".html")
    end
  end

  # a page `served` names: a path ending in / names every page under that folder
  def self.served?(served, path)
    return false unless served["prefix"]
    Array(served["pages"]).any? { |p| p.end_with?("/") ? path.start_with?(p) : path == p }
  end

  # A served page's relative link was written against the page's address before the split, and what it names may not
  # have moved: a file that is not a page (a model beside an atom, ./models/capability.als), which jekyll-relative-links
  # leaves as written, or a link written as an address (the-spec-layer.html). So each relative link that named something
  # the build writes from the old address, and names nothing from the new one, is written from the root, to where it is.
  REF = /(\s(?:href|src)=")([^"#?:\/][^"#?:]*)([#?][^"]*)?"/

  def self.written(site)
    site.instance_variable_get(:@grace_written) || site.instance_variable_set(:@grace_written,
      (site.static_files.map(&:url) + site.pages.map(&:url)).to_h { |u| [u, true] })
  end

  def self.resolve(base, ref)
    out = File.expand_path(ref, base)
    ref.end_with?("/") && !out.end_with?("/") ? out + "/" : out
  end

  Jekyll::Hooks.register :pages, :post_render do |page|
    was = page.data["grace_served_from"] or next
    known = GraceMoved.written(page.site)
    dir = ->(url) { url.end_with?("/") ? url : File.dirname(url).sub(%r{/?\z}, "/") }
    page.output = page.output.gsub(REF) do
      lead, ref, rest = Regexp.last_match(1), Regexp.last_match(2), Regexp.last_match(3)
      before = GraceMoved.resolve(dir.(was), ref)
      if known[before] && !known[GraceMoved.resolve(dir.(page.url), ref)]
        %(#{lead}#{before}#{rest}")
      else
        Regexp.last_match(0)
      end
    end
  end
end
