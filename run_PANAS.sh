#!/bin/bash
echo "Running PANAS (Positive And Negative Affect Schedule) - ALL emotions"
echo ""
python run_emotionbench.py --model moonshotai/kimi-k2-instruct-0905 --questionnaire PANAS --emotion ALL --select-count 5 --default-shuffle-count 2 --emotion-shuffle-count 1 --test-count 1
echo ""
echo "PANAS completed!"
