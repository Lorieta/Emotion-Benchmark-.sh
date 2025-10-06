#!/bin/bash
echo "Running BFNE (Brief Fear of Negative Evaluation) - Embarrassment"
echo ""
python run_emotionbench.py --model moonshotai/kimi-k2-instruct-0905 --questionnaire BFNE --emotion Embarrassment --select-count 5 --default-shuffle-count 2 --emotion-shuffle-count 1 --test-count 1
echo ""
echo "BFNE completed!"
