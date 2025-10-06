#!/bin/bash
# Master script to run all questionnaires
# Run each questionnaire separately to allow for interruption and resumption

echo "========================================"
echo "Running All Questionnaires"
echo "========================================"
echo ""

bash run_PANAS.sh
bash run_AGQ.sh
bash run_DASS-21.sh
bash run_BDI.sh
bash run_FDS.sh
bash run_MJS.sh
bash run_GASP.sh
bash run_FSS.sh
bash run_BFNE.sh

echo ""
echo "========================================"
echo "All questionnaires completed!"
echo "========================================"
