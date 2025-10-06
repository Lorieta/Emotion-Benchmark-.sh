@echo off
echo Running MJS (Multidimensional Jealousy Scale) - Jealousy
echo.
python run_emotionbench.py --model moonshotai/kimi-k2-instruct-0905 --questionnaire MJS --emotion Jealousy --select-count 5 --default-shuffle-count 2 --emotion-shuffle-count 1 --test-count 1
echo.
echo MJS completed!
pause
