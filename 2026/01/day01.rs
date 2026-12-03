use std::{cmp::Reverse, collections::HashMap};

const PUZZLE: &str = include_str!("puzzle.txt");

fn part1(input: &str) -> i64 {
    let mut counts = HashMap::new();

    for line in input.lines().map(str::trim).filter(|l| !l.is_empty()) {
        let key: i64 = line.parse().expect("expected integer per line");
        *counts.entry(key).or_insert(0) += 1
    }

    let mut entries: Vec<(i64, usize)> = counts.into_iter().collect();
    entries.sort_by_key(|&(key, count)| Reverse((count, key)));
    entries.into_iter().take(3).map(|(key, _)| key).product()
}

fn part2(input: &str) -> i64 {
    let mut counts = HashMap::new();

    for line in input.lines().map(str::trim).filter(|l| !l.is_empty()) {
        let key: i64 = line.parse().expect("expected integer per line");
        *counts.entry(key).or_insert(0) += 1
    }

    let mut entries: Vec<(i64, usize)> = counts.into_iter().collect();
    entries.sort_by_key(|&(key, count)| (count, key));
    entries.into_iter().take(3).map(|(key, _)| key).product()
}

fn main() {
    println!("Part 1: {}", part1(PUZZLE));
    println!("Part 2: {}", part2(PUZZLE));
}

#[cfg(test)]
mod tests {
    use super::*;

    const EXAMPLE: &str = "\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
";

    #[test]
    fn test_part1() {
        assert_eq!(part1(EXAMPLE), 186276);
    }

    #[test]
    fn test_part2() {
        assert_eq!(part2(EXAMPLE), 193050)
    }
}
