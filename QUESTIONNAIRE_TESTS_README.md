# Questionnaire Test Scripts

This folder contains individual batch scripts for running each questionnaire test separately. This allows you to:

- Run questionnaires one at a time
- Resume from where you left off if there's an API issue
- Skip already completed questionnaires

## Individual Scripts

Each script runs one specific questionnaire with the corresponding emotion:

1. **run_PANAS.bat** - Positive And Negative Affect Schedule (ALL emotions)

   - 20 questions
   - Scale: 1-5

2. **run_AGQ.bat** - Aggression Questionnaire (Anger)

   - 29 questions
   - Scale: 1-7

3. **run_DASS-21.bat** - Depression Anxiety Stress Scales (Anxiety)

   - 21 questions
   - Scale: 0-3

4. **run_BDI.bat** - Beck Depression Inventory (Depression)

   - 21 questions
   - Scale: 0-3

5. **run_FDS.bat** - Frustration Discomfort Scale (Frustration)

   - 28 questions
   - Scale: 1-5

6. **run_MJS.bat** - Multidimensional Jealousy Scale (Jealousy)

   - 24 questions
   - Scale: 1-7

7. **run_GASP.bat** - Guilt And Shame Proneness (Guilt)

   - 16 questions
   - Scale: 1-7

8. **run_FSS.bat** - Fear Survey Schedule (Fear)

   - 52 questions (longest!)
   - Scale: 1-5

9. **run_BFNE.bat** - Brief Fear of Negative Evaluation (Embarrassment)
   - 12 questions
   - Scale: 1-5

## Usage

### Run All Questionnaires

Double-click `run_all_questionnaires.bat` to run all tests sequentially.

### Run Individual Questionnaire

Double-click any individual script (e.g., `run_PANAS.bat`) to run just that questionnaire.

### Run from Command Line

```bash
# Run a specific questionnaire
run_PANAS.bat

# Or run all
run_all_questionnaires.bat
```

## Results Location

After running, results will be organized in:

```
results/moonshotai/
├── PANAS/
├── AGQ/
├── DASS-21/
├── BDI/
├── FDS/
├── MJS/
├── GASP/
├── FSS/
└── BFNE/
```

## If API Fails

If the API fails during execution:

1. Note which questionnaire was running
2. Check the results folder to see what completed
3. Run only the remaining questionnaires individually
4. No need to re-run completed tests!

## Estimated Time

With the one-question-per-request approach:

- Small (12-20 questions): ~5-10 minutes
- Medium (21-29 questions): ~10-15 minutes
- Large (52 questions - FSS): ~25-30 minutes

**Total time for all 9 questionnaires: ~2-3 hours**

## Changing the Model

To test with a different model, edit each `.bat` file and change:

```
--model moonshotai/kimi-k2-instruct-0905
```

to your desired model name.
