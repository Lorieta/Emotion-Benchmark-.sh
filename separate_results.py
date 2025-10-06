import os
import shutil
import glob

# Define questionnaire names based on questionnaires.json
questionnaires = ['PANAS', 'BFNE', 'FSS', 'AGQ', 'FDS', 'BDI', 'DASS-21', 'GASP', 'MJS']

# Function to organize files in a directory
def organize_results(source_dir, dir_name):
    print(f'\n=== Organizing {dir_name} ===')
    
    # Create folders for each questionnaire
    for questionnaire in questionnaires:
        questionnaire_dir = os.path.join(source_dir, questionnaire)
        os.makedirs(questionnaire_dir, exist_ok=True)
    
    # Find all CSV files with -testing or -situations pattern
    csv_files = glob.glob(os.path.join(source_dir, '*-testing.csv'))
    csv_files += glob.glob(os.path.join(source_dir, '*-situations.csv'))
    
    # Move files to their respective questionnaire folders
    moved_count = 0
    for csv_file in csv_files:
        filename = os.path.basename(csv_file)
        
        # Determine which questionnaire this file belongs to
        for questionnaire in questionnaires:
            if f'-{questionnaire}-' in filename:
                dest_dir = os.path.join(source_dir, questionnaire)
                dest_file = os.path.join(dest_dir, filename)
                
                # Move the file
                shutil.move(csv_file, dest_file)
                print(f'Moved: {filename} -> {questionnaire}/')
                moved_count += 1
                break
    
    return moved_count

# Organize Challenging Bench results (GPT models)
challenging_bench_dir = r'c:\Users\John Carlo\EmotionBench\results\Challenging Bench'
count1 = organize_results(challenging_bench_dir, 'Challenging Bench')

# Organize Moonshotai results (Kimi model)
moonshotai_results_dir = r'c:\Users\John Carlo\EmotionBench\results\moonshotai'
count2 = organize_results(moonshotai_results_dir, 'Moonshotai Results')

# Organize Moonshotai situations
moonshotai_situations_dir = r'c:\Users\John Carlo\EmotionBench\situations\moonshotai'
count3 = organize_results(moonshotai_situations_dir, 'Moonshotai Situations')

print(f'\n=== Summary ===')
print(f'Total files organized: {count1 + count2 + count3}')
print(f'  - Challenging Bench: {count1} files')
print(f'  - Moonshotai Results: {count2} files')
print(f'  - Moonshotai Situations: {count3} files')
