# Test Pacific midnight, late delivery, repeated runs and unpublished drafts
# without a GitHub token or a live Pages deployment.
require "tmpdir"
require "open3"

script = File.expand_path("../scripts/due.rb", __dir__)
Dir.mktmpdir do |root|
  Dir.chdir(root) do
    Dir.mkdir("docs")
    Dir.mkdir("docs/_posts")
    winter = "docs/_posts/2026-12-31-winter.md"
    summer = "docs/_posts/2027-07-01-summer.md"
    File.write(winter, "---\ndate: 2026-12-31 00:00:00 -0800\n---\n")
    File.write(summer, "---\ndate: 2027-07-01 00:00:00 -0700\n---\n")
    File.write("docs/_posts/2026-12-31-draft.md", "---\npublished: false\n---\n")
    check = lambda do |last, now, expected|
      output, status = Open3.capture2(RbConfig.ruby, script, last, now)
      raise "Unexpected release at #{now}: #{output}" unless status.success? && output.lines(chomp: true) == expected
    end
    prior = "2026-12-30T10:00:00Z"
    check.call(prior, "2026-12-31T07:07:00Z", [])
    check.call(prior, "2026-12-31T08:00:00Z", [winter])
    check.call(prior, "2027-07-01T07:07:00Z", [winter, summer])
    check.call("2026-12-31T08:00:00Z", "2027-07-01T07:07:00Z", [summer])
    check.call("2027-07-01T07:07:00Z", "2027-07-01T08:07:00Z", [])
  end
end
puts "Schedule checks passed"
