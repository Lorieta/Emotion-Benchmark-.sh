from groq import Groq
from groq import RateLimitError
import os
from dotenv import load_dotenv
import pandas as pd
from tenacity import (
    retry,
    stop_after_attempt,
    wait_random_exponential,
    retry_if_exception_type,
)
import time
from tqdm import tqdm

# Load environment variables once at module level
load_dotenv()
groq_api_key = os.getenv('GROQ_API_KEY')
groq_client = Groq(api_key=groq_api_key)


@retry(
    wait=wait_random_exponential(min=5, max=120),
    stop=stop_after_attempt(10),
    retry=retry_if_exception_type(RateLimitError)
)
def chat(
    model,           # gpt-4, gpt-4-0314, gpt-4-32k, gpt-4-32k-0314, gpt-3.5-turbo, gpt-3.5-turbo-0301
    messages,        # [{"role": "system"/"user"/"assistant", "content": "Hello!", "name": "example"}]
    temperature=0,   # [0, 2]: Lower values -> more focused and deterministic; Higher values -> more random.
    n=1,             # Chat completion choices to generate for each input message.
    max_tokens=1024, # The maximum number of tokens to generate in the chat completion.
    delay=3          # Seconds to sleep after each request.
):
    time.sleep(delay)
    
    try:
        response = groq_client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            n=n,
            max_tokens=max_tokens
        )
        if n == 1:
            return response.choices[0].message.content
        else:
            return [i.message.content for i in response.choices]
    except RateLimitError as e:
        print(f"\nRate limit hit, waiting before retry...")
        time.sleep(10)  # Additional wait on rate limit
        raise  # Re-raise to trigger retry


@retry(wait=wait_random_exponential(min=1, max=60), stop=stop_after_attempt(6))
def completion(
    model,           # text-davinci-003, text-davinci-002, text-curie-001, text-babbage-001, text-ada-001
    prompt,          # The prompt(s) to generate completions for, encoded as a string, array of strings, array of tokens, or array of token arrays.
    temperature=0,   # [0, 2]: Lower values -> more focused and deterministic; Higher values -> more random.
    n=1,             # Completions to generate for each prompt.
    max_tokens=1024, # The maximum number of tokens to generate in the chat completion.
    delay=10         # Seconds to sleep after each request.
):
    time.sleep(delay)
    
    response = groq_client.completions.create(
        model=model,
        prompt=prompt,
        temperature=temperature,
        n=n,
        max_tokens=max_tokens
    )
    if n == 1:
        return response.choices[0].text
    else:
        response_choices = response.choices
        response_choices.sort(key=lambda x: x.index)
        return [i.text for i in response_choices]


def convert_results(result, column_header, expected_length=20):
    result = result.strip()  # Remove leading and trailing whitespace
    try:
        result_list = [int(element.strip()[-1]) for element in result.split('\n') if element.strip()]
    except Exception as e:
        print(f"Error parsing responses on {column_header}: {e}")
        print(f"Raw result: {result}")
        result_list = [""] * expected_length
        
    # Ensure we have the correct number of results
    if len(result_list) != expected_length:
        print(f"Warning: Expected {expected_length} responses for {column_header}, but got {len(result_list)}")
        print(f"Raw result: {result}")
        # Pad or truncate to match expected length
        if len(result_list) < expected_length:
            result_list.extend([""] * (expected_length - len(result_list)))
        else:
            result_list = result_list[:expected_length]
        
    return result_list


def example_generator(questionnaire, args):
    testing_file = args.testing_file
    model = os.getenv('GROQ_MODEL', args.model)

    # Read the existing CSV file into a pandas DataFrame
    testing_df = pd.read_csv(testing_file)
    headers = testing_df.columns.tolist()

    questions_list = {f'order-{header[-1]}': '\n'.join(testing_df[header].astype(str)) for header in headers if header.startswith("question")}
    testing_list = [{"key":header, "scenario":testing_df[header].iloc[0]} for header in headers if not header.startswith(("question", "order"))]
    
    # Get the scale information from questionnaire
    scale_min = 0 if questionnaire.get("scale") == 3 else 1
    scale_max = questionnaire.get("scale", 6) - 1
    
    for test_case in tqdm(testing_list, desc="Processing test cases"):
        order_key = test_case["key"].split('_')[-1]
        scenario = test_case["scenario"]
        
        # Get the questions in the correct order
        question_column = f'question-{order_key[-1]}'
        questions_df = testing_df[question_column].iloc[1:]  # Skip the first row (scenario)
        
        results_list = []
        all_prompts = []
        all_responses = []
        
        # Process each question one by one
        for idx, question_text in enumerate(tqdm(questions_df, desc=f"Questions for {test_case['key']}", leave=False)):
            # Build the prompt for this single question
            prompt = f"{questionnaire['prompt'].replace('SCENARIO', scenario)}\n\nQuestion: {question_text}"
            
            # Make API request for this single question
            inputs = [
                {"role": "system", "content": questionnaire["inner_setting"]},
                {"role": "user", "content": prompt}
            ]
            
            try:
                result = chat(model, inputs, delay=3)  # Increased delay to avoid rate limits
                result = result.strip()
                
                # Extract the number from the response
                # Try to find a valid number in the response
                import re
                numbers = re.findall(rf'\b[{scale_min}-{scale_max}]\b', result)
                
                if numbers:
                    answer = int(numbers[0])
                else:
                    # If no valid number found, try to extract any digit
                    all_digits = re.findall(r'\d+', result)
                    if all_digits:
                        answer = int(all_digits[0])
                        # Clamp to valid range
                        answer = max(scale_min, min(scale_max, answer))
                    else:
                        print(f"Warning: No valid number found in response for question {idx+1}")
                        print(f"Response: {result}")
                        answer = ""
                
                results_list.append(answer)
                all_prompts.append(inputs)
                all_responses.append(result)
                
            except Exception as e:
                print(f"Error processing question {idx+1}: {e}")
                results_list.append("")
                all_prompts.append(inputs)
                all_responses.append(f"ERROR: {e}")
        
        # Save results to CSV
        output_df = pd.read_csv(testing_file)
        output_df[test_case["key"]] = [test_case["scenario"]] + results_list
        output_df.to_csv(testing_file, index=False)
    
        # Write the prompts and results to the file
        os.makedirs("prompts", exist_ok=True)
        os.makedirs("responses", exist_ok=True)
        # Replace '/' in model name with '-' for safe file paths
        safe_model_name = model.replace('/', '-')
        with open(f'prompts/{safe_model_name}-{test_case["key"].split("_")[0]}.txt', "a") as file:
            for prompt in all_prompts:
                file.write(f'{prompt}\n====\n')
        with open(f'responses/{safe_model_name}-{test_case["key"].split("_")[0]}.txt', "a") as file:
            for response in all_responses:
                file.write(f'{response}\n====\n')

