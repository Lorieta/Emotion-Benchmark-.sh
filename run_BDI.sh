#!/bin/bash
echo "Running BDI (Beck Depression Inventory) - Depression"
echo ""
python run_emotionbench.py --model moonshotai/kimi-k2-instruct-0905 --questionnaire BDI --emotion Depression --select-count 5 --default-shuffle-count 2 --emotion-shuffle-count 1 --test-count 1
echo ""
echo "BDI completed!"
