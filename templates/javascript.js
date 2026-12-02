const {
  readFileSync,
  toTally,
  transpose,
  rotate,
} = require("../../js_modules/helpers.js");
const { existsSync } = require("fs");
const { basename, join } = require("path");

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

const args = process.argv.slice(2);
const defaults = ["exinput.txt", "input.txt"].map((name) => join(__dirname, name));
const paths = args.length > 0 ? args : defaults;

for (const path of paths) {
  const name = basename(path);

  if (args.length === 0 && !(existsSync(path) && readFileSync(path, "utf-8").trim())) {
    console.log(`(skipping ${name}: missing or empty)`);
    continue;
  }

  const input = parse(readFileSync(path, "utf-8"));

  console.log(`--- ${name}`);
  console.log("part 1:", part1(input));
  console.log("part 2:", part2(input));
}
