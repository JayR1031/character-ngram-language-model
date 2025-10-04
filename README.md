# Character-Based N-Gram Language Model

## CS5100 Homework 1 - Build Your Character-Based Language Model

**Course:** CS 5100  
**Date:** 09/16/2025  
**Author:** Jay Rodriguez

## Project Overview

This project implements a character-based N-gram language model trained on the **Kaggle "Job Descriptions 2025" dataset**. The model learns character-level patterns from job-related text and generates new text based on probabilistic character sequences.

## Dataset Selection

### Kaggle "Job Descriptions 2025" Dataset

The training data consists of diverse job-related language from various roles and fields, including:
- Job titles
- Required skills
- Job responsibilities
- Qualifications
- Company descriptions

### Data Preparation

All fields were concatenated into a single text corpus with proper formatting cleanup to provide:
- Larger vocabulary of character patterns
- More varied training examples
- Rich, professional language context
- Diverse job styles and terminology

## Model Implementation

### Character N-Gram Approach

The model uses character-level n-grams to:
1. Build probability distributions of character sequences
2. Learn patterns from the training corpus
3. Generate new text by predicting subsequent characters
4. Create realistic-sounding job descriptions

### Key Features

- **Variable N-gram Size**: Tested with n=2, 5, 20, and 50
- **Probabilistic Generation**: Uses learned character patterns to generate text
- **Markov Model**: Episodic approach where future depends on recent history, not full past

### Testing Prompts Used

- "Data Science" - testing realistic thematic job text
- "Machine Learning" - comparing technical phrases
- "2,5,20,50" - testing unstructured input
- "Responsibilities include" - generating job duty sentences

## Key Learnings

### Impact of Training Data

The choice of the Job Descriptions dataset provided:
- **Benefits**: Rich, diverse professional language patterns
- **Challenges**: Mixed job styles leading to occasional unusual phrase combinations
- **Trade-offs**: Greater variety vs. potential inconsistency with lower n-gram sizes

### Real-World Implications

**Training Data Sources for Language Models:**
- Internet webpages and social media
- Books and academic papers
- News articles and Wikipedia
- Curated datasets from data labeling companies

**Potential Biases:**
- Cultural perspectives from predominantly Western/English sources
- Stereotypes and misinformation from internet content
- Annotator assumptions affecting ambiguous content interpretation
- Underrepresentation of certain viewpoints and languages

### Cross-Domain Performance

When training on one type of text (e.g., lyrics) and testing on another (e.g., medical text):
- Lower probability of determining subsequent patterns
- Significantly reduced effectiveness
- Model references smaller, mismatched library
- Poor character generation from learned probabilities

## Technical Implementation

### Technologies Used

- **Python**: Core programming language
- **Pandas Library**: Data cleaning and manipulation
- **Kaggle**: Dataset source and learning platform
- **collections module**: Probability distribution tracking

### Data Processing Pipeline

1. Load CSV file from Kaggle
2. Concatenate relevant fields
3. Clean and sanitize text data
4. Review data shape and structure
5. Build character n-gram model
6. Implement text generation functions

## Resources Used

1. **[Kaggle "Job Descriptions 2025" Dataset](https://www.kaggle.com/)** - Primary training data source
2. **Python Pandas Documentation** - Data manipulation guidance
3. **Python collections Documentation** - Probability tracking implementation
4. **AIMA 4e Textbook** - Background reading on N-gram models
5. **[Geeks for Geeks - How to use Kaggle](https://www.geeksforgeeks.org/)** - Learning Kaggle platform
6. **[Intro to Machine Learning - Kaggle](https://www.kaggle.com/learn)** - ML fundamentals

### AI Tools Used

**Perplexity AI (powered by GPT-4 Turbo from OpenAI)**
- Code guidance and debugging
- Conceptual explanations of character N-gram models
- Sample code snippets and best practices
- Technical write-up formulation

**Example Prompts:**
- "Can you summarize what I need to do and the steps I should take here?"
- "I want to use this Kaggle data set."
- "When you mean concatenate do you mean for all of the fields in one large concatenation?"
- "I'd like a more complete and detailed code output..."
- "Did I do this correctly?"
- "Help me with my write up and also include my prompts that led me to the solution"

## Project Reflection

### Challenges

The most difficult aspect was understanding the learning sequence:
1. Should I learn Kaggle first?
2. Should I understand Pandas library?
3. Should I focus on the model logic and functions?

Identifying knowledge gaps and prioritizing learning was crucial. The solution process:
1. Understanding Kaggle platform
2. Comprehending assignment requirements
3. Analyzing the dataset structure
4. Learning Pandas for data cleaning
5. Implementing the model solution

### Rewards

The most rewarding aspects:
- Learning what a **corpus** is and how it's used
- Understanding data cleaning with Pandas
- Successfully implementing a working model
- Discovering this is an **episodic example of Markov Models**
- Gaining hands-on experience with something entirely new

### Real-World Insights

**Key Takeaway:** Working with clean and synthesized data makes development easier, but real-world data requires extensive:
- Cleaning and sanitization
- Structure review and shape analysis
- Intuitive understanding before coding
- Preparation and planning

## Time Investment

Total time: **5-6 hours**
- Dataset selection and review
- Understanding data shape and requirements
- Learning Pandas library (YouTube tutorials, Kaggle channel)
- Python implementation
- Testing and refinement

## Future Improvements

- Experiment with larger n-gram sizes
- Test on different datasets
- Implement temperature-based generation
- Add context-aware generation
- Create interactive demo

## How to Use

```python
# Example usage (add your actual code here)
# Load the model
# Generate text with different n-gram sizes
# Test with various prompts
```

## Acknowledgments

- Thanks to the Kaggle community for the Job Descriptions dataset
- CS5100 course staff for assignment design
- AI tools (Perplexity) for learning support

## License

This project was created for educational purposes as part of CS5100 coursework.

---

*Note: This project demonstrates the fundamental concepts of character-based language modeling and serves as an introduction to probabilistic text generation and Markov models.*
