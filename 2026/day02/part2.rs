
use std::collections::HashMap;

use crate::day02::share::get_char_position;

pub fn solve(input: &str) -> i64 {
    let waypoints: Vec<char> = "roygbv".chars().collect();

    let original_program: Vec<char> = input.chars().filter(|c| *c != '\n').collect();

    let mut occurrences: HashMap<char, i64> = HashMap::new();

    for c in &original_program {
        if waypoints.contains(c) {
            *occurrences.entry(*c).or_insert(0) += 1;
        }
    }

    let mut next_char: char = 'r';
    let mut total_moves: i64 = 0;

    while !occurrences.is_empty() {
        if occurrences.contains_key(&next_char) {
            let count: i64 = *occurrences.get(&next_char).unwrap();
            total_moves += count * 6;
            occurrences.remove(&next_char);
        } else {
            let mut most_moves: (char, i64) = (next_char, 0);
            let lc_pos = get_char_position(&waypoints, &next_char);
            for k in occurrences.keys().copied() {
                let k: char = k;
                let k_pos = get_char_position(&waypoints, &k);
                let mut moves: i64 = k_pos - lc_pos;
                if moves < 1 { moves = 6 + moves }
                if moves > most_moves.1 { most_moves = (k, moves) }
            }
            next_char = most_moves.0;
            total_moves += most_moves.1;
            *occurrences.get_mut(&next_char).unwrap() -= 1;
        }
    }

    total_moves
}
