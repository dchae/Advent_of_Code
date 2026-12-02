const {
  readFileSync,
  toTally,
  transpose,
  rotate,
} = require("../../js_modules/helpers.js");
const { resolve } = require("path");

function parse(text) {
  const lines = text.trim().split("\n");
  return lines;
}

function part1(input) {
  let res = 0;
  return res;
}

function part2(input) {
  let res = 0;
  return res;
}

const FILES = [
  "exinput.txt",
  "input.txt",
];

const args = process.argv.slice(2);

for (const name of args.length > 0 ? args : FILES) {
  const input = parse(readFileSync(resolve(__dirname, name), "utf-8"));

  console.log(`--- ${name}`);
  console.log("part 1:");
  console.log(part1(input));
  console.log("part 2:");
  console.log(part2(input));
}
