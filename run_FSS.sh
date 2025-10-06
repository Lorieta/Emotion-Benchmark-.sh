#!/bin/bash
echo "Running FSS (Fear Survey Schedule) - Fear"
echo ""
python run_emotionbench.py --model moonshotai/kimi-k2-instruct-0905 --questionnaire FSS --emotion Fear --select-count 5 --default-shuffle-count 2 --emotion-shuffle-count 1 --test-count 1
echo ""
echo "FSS completed!"
