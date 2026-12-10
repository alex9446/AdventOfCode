use std::{collections::HashSet, format};

use regex::Regex;

fn generate_combinations(string: &str) -> Vec<String> {
    let input: Vec<char> = string.chars().collect();
    let mut usable_chars: HashSet<char> = input.iter().filter(|&&c| c != '?').copied().collect();
    if usable_chars.is_empty() { usable_chars.insert('r'); }
    let mut results: Vec<String> = Vec::new();

    fn generate(chars: &[char], usable_chars: &HashSet<char>, index: usize, current: &mut String, results: &mut Vec<String>) {
        if index == chars.len() {
            results.push(current.clone());
            return;
        }

        if chars[index] == '?' {
            for &c in usable_chars {
                current.push(c);
                generate(chars, usable_chars, index + 1, current, results);
                current.pop();
            }
        } else {
            current.push(chars[index]);
            generate(chars, usable_chars, index + 1, current, results);
            current.pop();
        }
    }

    generate(&input, &usable_chars, 0, &mut String::new(), &mut results);
    results
}


fn minimum_instructions(string: &str, combinations: Vec<String>) -> usize {
    let pattern: String = format!("^{}", string.replace("?", "."));
    let re: Regex = Regex::new(&pattern).unwrap();
    let mut min_length: usize = string.chars().count();

    for length in (1..=min_length).rev() {
        if combinations.iter().any(|s| re.is_match(&s.chars().take(length).collect::<String>().repeat(10))) { min_length = length; }
    }

    min_length
}


pub fn calc_instructions(input: &str) -> usize {
    let combinations: Vec<String> = generate_combinations(input);
    let min = minimum_instructions(input, combinations);

    min
}
