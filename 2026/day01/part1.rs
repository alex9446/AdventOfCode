use std::collections::HashMap;

pub fn solve(input: &str) -> i64 {
    let input_lines: Vec<i64> = input.split('\n').filter(|l| !l.is_empty()).map(|l| l.parse().unwrap()).collect();
    let mut counts: HashMap<i64, i32> = HashMap::new();
    for x in input_lines {
        *counts.entry(x).or_insert(0) += 1;
    }
    
    let mut input_sorted: Vec<(&i64, &i32)> = counts.iter().collect();
    input_sorted.sort_by_key(|(_, value)| *value);
    input_sorted.reverse();
    input_sorted.truncate(3);
    let most_3: Vec<i64> = input_sorted.iter().map(|(key, _)| **key).collect();
    let total: i64 = most_3.iter().product();
    
    total
}
