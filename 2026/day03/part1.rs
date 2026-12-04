use std::collections::HashSet;

fn detect_tree(line: &str) -> HashSet<usize> {
    line.chars().enumerate().filter_map(|(i, t)| (t == '#').then_some(i)).collect()
}

pub fn solve(input: &str) -> usize {
    let lines: Vec<&str> = input.split('\n').filter(|l| !l.is_empty()).collect();
    let trees: Vec<HashSet<usize>> = lines.iter().map(|line| detect_tree(line)).collect();

    let rows_limit: usize = trees.len() - 1;
    let columns_limit: usize = lines[0].chars().count() - 1;

    let mut tree_found: usize = 0;

    for (index, tree_line) in trees.iter().enumerate() {
        if index == rows_limit { continue; } // last row of tree
        for tree in tree_line {
            if *tree == columns_limit { continue; } // last column of tree
            for next_tree in (tree+1)..=columns_limit {
                if trees[index].contains(&next_tree) {
                    let next_row: usize = next_tree - tree + index;
                    if next_row > rows_limit { continue; }
                    if trees[next_row].contains(tree) && trees[next_row].contains(&next_tree) {
                        tree_found += 1;
                    }
                }
            }
        }
    }

    tree_found
}
