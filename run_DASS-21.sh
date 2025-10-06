#!/bin/bash
echo "Running DASS-21 (Short-form Depression Anxiety Stress Scales) - Anxiety"
echo ""
python run_emotionbench.py --model moonshotai/kimi-k2-instruct-0905 --questionnaire DASS-21 --emotion Anxiety --select-count 5 --default-shuffle-count 2 --emotion-shuffle-count 1 --test-count 1
echo ""
echo "DASS-21 completed!"
