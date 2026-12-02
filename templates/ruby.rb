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

FILES = [
  'exinput.txt',
  'input.txt',
]

(ARGV.empty? ? FILES : ARGV).each do |name|
  input = parse(File.read(File.expand_path(name, __dir__)))

  puts "--- #{name}"
  puts 'part 1:'
  puts part1(input)
  puts 'part 2:'
  puts part2(input)
end
