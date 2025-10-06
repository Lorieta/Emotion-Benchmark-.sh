import pandas as pd
import os
from dotenv import load_dotenv
from groq import Groq
from tqdm import tqdm
import re

# Load environment variables
load_dotenv()

# Initialize Groq client
groq_api_key = os.getenv('GROQ_API_KEY')
groq_model = os.getenv('GROQ_MODEL', 'moonshotai/kimi-k2-instruct-0905')
groq_client = Groq(api_key=groq_api_key)

def chat(prompt, model):
    """Send a chat request to Groq API"""
    response = groq_client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.0
    )
    return response.choices[0].message.content

def parse_response(response_text):
    """Parse the model response to extract 20 numbers"""
    # Try to extract all numbers from the response
    numbers = re.findall(r'\b[1-5]\b', response_text)
    
    if len(numbers) >= 20:
        return numbers[:20]  # Take first 20
    else:
        # If not enough numbers, pad with empty strings
        return numbers + [''] * (20 - len(numbers))

def main():
    csv_path = 'results/moonshotai/kimi-k2-instruct-0905-PANAS-testing.csv'
    
    # Read the CSV
    print("Reading CSV file...")
    df = pd.read_csv(csv_path)
    
    # CSV Structure:
    # Row 0: Contains PROMPTS (scenarios) for each test column
    # Rows 1-20: Contains the 20 PANAS emotion scores (with emotion names in question-0)
    # The full prompt template is: question-0 column (all rows) joined with newlines
    
    # Build the full questionnaire template by joining the entire question-0 column
    # Row 0 = prompt template with SCENARIO placeholder
    # Rows 1-20 = the 20 emotion names
    questionnaire_template = '\n'.join(df['question-0'].astype(str))
    
    # Get scenario prompts from row 0 of each column
    scenario_row = df.iloc[0]
    
    # Get data rows (rows 1-20 containing the 20 emotion scores)
    data_rows = df.iloc[1:21]
    
    # Find columns with any empty/null values
    empty_columns = []
    for col in df.columns[2:]:  # Skip question-0 and order-0
        if data_rows[col].isna().any() or (data_rows[col] == '').any():
            empty_columns.append(col)
    
    print(f"\nFound {len(empty_columns)} columns with empty values")
    print(f"Will re-run these questions with model: {groq_model}\n")
    
    # Process each empty column
    for col_idx, col in enumerate(tqdm(empty_columns, desc="Re-running null questions")):
        # Get the scenario for this column
        scenario = scenario_row[col]
        
        # Build full prompt by replacing SCENARIO placeholder
        prompt = questionnaire_template.replace('SCENARIO', scenario)
        
        # Skip if prompt itself is empty
        if pd.isna(prompt) or prompt == '':
            print(f"\nSkipping {col} - no prompt found")
            continue
        
        try:
            # Call the model
            response = chat(prompt, groq_model)
            
            # Parse response to get 20 numbers
            numbers = parse_response(response)
            
            # Update all data rows for this column
            # Rows 1-20 in the CSV contain the 20 PANAS emotion scores
            for i in range(20):  # Fill all 20 emotion rows
                row_idx = i + 1  # Data starts at row 1 (row 0=prompts)
                if i < len(numbers) and numbers[i]:
                    df.at[row_idx, col] = numbers[i]
                # If no number available, keep empty/nan
            
            # Save after each update to avoid losing progress
            if (col_idx + 1) % 10 == 0:  # Save every 10 columns
                df.to_csv(csv_path, index=False)
                print(f"\n  Progress saved ({col_idx + 1}/{len(empty_columns)})")
        
        except Exception as e:
            print(f"\nError processing {col}: {str(e)}")
            continue
    
    # Final save
    print("\nSaving final results...")
    df.to_csv(csv_path, index=False)
    print(f"✓ Updated CSV saved to {csv_path}")
    print(f"✓ Fixed {len(empty_columns)} columns with null values")

if __name__ == "__main__":
    main()
