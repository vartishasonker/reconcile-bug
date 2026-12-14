#!/bin/bash
set +e

mkdir -p /logs/verifier
score=0

run_test() {
    python3 -m pytest /tests/test_state.py -k "$1" -q
    if [ $? -eq 0 ]; then
        score=$((score + 1))
    fi
}

run_test "test_only_valid_status_is_counted"
run_test "test_invalid_amount_counts_as_failed"
run_test "test_decimal_arithmetic_is_accurate"
run_test "test_missing_amount_counts_as_failed"
run_test "test_default_file_arguments"

awk -v score="$score" 'BEGIN {
    printf "%.2f\n", score / 5
}' > /logs/verifier/reward.txt
