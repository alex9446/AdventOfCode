pub fn get_char_position(waypoints: &[char], c: &char) -> i64 {
    waypoints.iter().position(|w| w == c).unwrap() as i64
}
