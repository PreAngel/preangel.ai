# Pages filters future posts at build time. Use the last successful build's
# start time so a missed run is retried without republishing every day.
require "date"
require "time"
require "yaml"

last = Time.iso8601(ARGV.fetch(0))
now = ARGV[1] ? Time.iso8601(ARGV[1]) : Time.now
Dir["docs/_posts/*.md"].sort.each do |path|
  header = File.read(path).split(/^---\s*$/, 3)[1]
  next unless header

  post = YAML.safe_load(header, permitted_classes: [Date, Time])
  next if post["published"] == false

  date = post["date"] || File.basename(path)[0, 10]
  release = date.is_a?(Time) ? date : Time.parse(date.to_s)
  puts path if last < release && release <= now
end
