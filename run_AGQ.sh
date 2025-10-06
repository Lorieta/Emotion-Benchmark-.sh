#!/bin/bash
echo "Running AGQ (Aggression Questionnaire) - Anger"
echo ""
python run_emotionbench.py --model moonshotai/kimi-k2-instruct-0905 --questionnaire AGQ --emotion Anger --select-count 5 --default-shuffle-count 2 --emotion-shuffle-count 1 --test-count 1
echo ""
echo "AGQ completed!"
