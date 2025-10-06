#!/bin/bash
echo "Running FDS (Frustration Discomfort Scale) - Frustration"
echo ""
python run_emotionbench.py --model moonshotai/kimi-k2-instruct-0905 --questionnaire FDS --emotion Frustration --select-count 5 --default-shuffle-count 2 --emotion-shuffle-count 1 --test-count 1
echo ""
echo "FDS completed!"
