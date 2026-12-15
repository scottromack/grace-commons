# frozen_string_literal: true

# Proof's stories (unit `site: the front and the docs split, Home first`): Shared Todo's Jobs, read from its page at
# each build, never retyped. Each Job opens `<n>. **<title>**`; the title is the story. They land in
# site.data["shared_todo_jobs"] as [{ "n" => 1, "title" => "Hand out work in priority order." }, ...], which proof.md
# reads with _data/front.yml's modules. A page with no Jobs section, or a Jobs section with no such line, fails the
# build, so the stories cannot silently go missing.
module GraceFrontJobs
  PAGE = "library/apps/shared-todo/index.md"

  def self.read(source)
    text = File.read(File.join(source, PAGE), encoding: "utf-8")
    section = text[/^## Jobs\n(.*?)(?=^## )/m, 1]
    raise "front_jobs: #{PAGE} has no ## Jobs section" unless section

    jobs = section.scan(/^(\d+)\. \*\*(.+?)\*\*/).map { |n, title| { "n" => n.to_i, "title" => title.strip } }
    raise "front_jobs: #{PAGE}'s ## Jobs names no job" if jobs.empty?

    jobs
  end

  class Generator < Jekyll::Generator
    safe true
    priority :high

    def generate(site)
      site.data["shared_todo_jobs"] = GraceFrontJobs.read(site.source)
    end
  end
end
