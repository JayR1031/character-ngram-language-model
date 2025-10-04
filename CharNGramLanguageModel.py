"""
Name: Jay Rodriguez
Course: CS 5100 - Foundations of Artificial Intelligence
Assignment: Homework 1 - Character N-Gram Language Model
Date: September 16, 2025
Description: This file contains the implementation of a character n-gram language model.
"""

# Required libraries
import pandas as pd  # For reading and handling CSV data
import random   # For random choices in generation 
from collections import defaultdict, Counter # For building the frequency model

class CharNGramLanguageModel:
    def __init__(self, n, text):
        # n: context size for N-grams (number of previous characters to look at)
        # text: entire training corpus as a single string
        self.n = n 
        self.model = defaultdict(Counter) # Mapping context -> counts of next character
        eos_token = '<EOS>'  # End-of-sequence marker
        text += eos_token # Ensure model learns how sequences end
        
        # Build the N-gram frequency model
        for i in range(len(text) - n):
            context = text[i:i+n] # Current context of n characters / # Current context (n-length substring
            next_char = text[i+n] # Character that follows the context
            self.model[context][next_char] += 1 # Count occurrence
            
        # Convert frequency counts to probability distributions
        self.probs = {}
        for context, counter in self.model.items():
            total = sum(counter.values()) # Number of times this context seen
            self.probs[context] = {char: count / total for char, count in counter.items()} # Prob distribution
            
            
    def generate_character(self, prompt):
         # Use last n characters of prompt to pick next character
        context = prompt[-self.n:]
        choices, weights = [], []
        if context in self.probs:
            choices, weights = zip(*self.probs[context].items())
            return random.choices(choices, weights=weights)[0] # Weighted sampling from learned probs
        else:
            # For unseen contexts, pick a random alphabet character or space (back-off)
            return random.choice(list('abcdefghijklmnopqrstuvwxyz '))
    
    
    def generate(self, prompt, max_len=500):
         # Generate new text, one character at a time, until <EOS> or max_len reached
        result = prompt
        for _ in range(max_len):
            next_char = self.generate_character(result)
            if next_char == '<EOS>':
                break
            result += next_char
        return result


def build_corpus_from_csv(csv_path):
    df = pd.read_csv(csv_path)
    fields_to_use = ['Title', 'ExperienceLevel', 'Skills', 'Responsibilities', 'Keywords']
    def clean_and_combine_fields(row, fields):
        combined = []
        for field in fields:
            val = str(row[field]) if pd.notnull(row[field]) else ''  # Handle missing/NaN
            val = val.replace(';', ',')
            val = val.replace('\n', ' ').replace('\r', ' ')
            combined.append(val.strip())
        return ' '.join(combined)
    corpus_list = [clean_and_combine_fields(row, fields_to_use) for _, row in df.iterrows()]
    eos_token = '<EOS>'
    corpus = f'{eos_token} '.join(corpus_list) + f' {eos_token}' # Add EOS between records
    return corpus

if __name__ == "__main__":
    # Load and prepare training data
    csv_path = "job_dataset.csv"
    print("Loading and cleaning dataset...")
    corpus = build_corpus_from_csv(csv_path)
    print(f"Corpus length (characters): {len(corpus)}")

    # Test various N-gram sizes
    for n in [2, 5, 20, 50]:
        print(f"\n=== Test with n={n} ===")
        prompt = input(f"Enter a prompt (at least {n} characters) for n={n}: ")
        if len(prompt) < n:
            print(f"Prompt too short for n={n}. Padding with spaces.")
            prompt = prompt.rjust(n)
        model = CharNGramLanguageModel(n, corpus)
        generated = model.generate(prompt, max_len=500)
        print(f"Generated text (n={n}):\n{generated}\n")            