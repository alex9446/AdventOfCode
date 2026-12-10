use crate::day04::share::calc_instructions;


pub fn solve(input: &str) -> usize {
    let lines: Vec<&str> = input.split('\n').filter(|l| !l.is_empty()).collect();

    lines.iter().map(|line| calc_instructions(line)).sum()
}
