pub fn select_arm(scores: Vec<f64>) -> usize {
    let mut best_index = 0usize;
    let mut best_score = f64::MIN;

    for (idx, score) in scores.iter().enumerate() {
        if *score > best_score {
            best_score = *score;
            best_index = idx;
        }
    }

    best_index
}

