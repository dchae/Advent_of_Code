def parse(text)
  lines = text.strip.split("\n")
  lines
end

def part1(input)
  res = 0
  res
end

def part2(input)
  res = 0
  res
end

defaults = %w[exinput.txt input.txt].map { |name| File.join(__dir__, name) }
paths = ARGV.empty? ? defaults : ARGV

paths.each do |path|
  name = File.basename(path)

  if ARGV.empty? && !(File.exist?(path) && !File.read(path).strip.empty?)
    puts "(skipping #{name}: missing or empty)"
    next
  end

  input = parse(File.read(path))

  puts "--- #{name}"
  puts "part 1: #{part1(input)}"
  puts "part 2: #{part2(input)}"
end
