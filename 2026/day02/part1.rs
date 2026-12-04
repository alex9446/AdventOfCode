use crate::day02::share::get_char_position;

pub fn solve(input: &str) -> i64 {
    let waypoints: Vec<char> = "roygbv".chars().collect();

    let program: Vec<char> = input.chars().filter(|c| *c != '\n').collect();

    let mut prev_pos:i64 = 0;

    let mut distance: i64 = 0;

    for p in &program {
        let wp_pos: i64 = get_char_position(&waypoints, p);
        let mut moves: i64 = wp_pos - prev_pos;
        if moves < 1 { moves = 6 + moves }
        prev_pos = wp_pos;

        distance += moves;
    }

    distance
}
