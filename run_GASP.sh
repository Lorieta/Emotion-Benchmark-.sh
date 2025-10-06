#!/bin/bash
echo "Running GASP (Guilt And Shame Proneness) - Guilt"
echo ""
python run_emotionbench.py --model moonshotai/kimi-k2-instruct-0905 --questionnaire GASP --emotion Guilt --select-count 5 --default-shuffle-count 2 --emotion-shuffle-count 1 --test-count 1
echo ""
echo "GASP completed!"
