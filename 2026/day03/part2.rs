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
            for search_row in index..=rows_limit {
                for next_tree in (tree+1)..=columns_limit {
                    if trees[search_row].contains(&next_tree) {
                        let column_distance: usize = next_tree - tree;
                        let row_distance: usize = search_row - index;
                        
                        if row_distance > *tree { continue; }
                        let bl_index: usize = index + column_distance;
                        let bl_tree: usize = tree - row_distance;

                        let br_index: usize = bl_index + row_distance;
                        let br_tree: usize = bl_tree + column_distance;

                        if br_index > rows_limit { continue; }

                        if trees[bl_index].contains(&bl_tree) && trees[br_index].contains(&br_tree) {
                            tree_found += 1;
                        }
                    }
                }
            }
        }
    }

    tree_found
}
