"""
Text Similarity Checker using TF-IDF and Cosine Similarity

This script compares two sentences and calculates their similarity score
using TF-IDF vectorization and cosine similarity.

Author: NLP Engineer
Date: 2026-02-03
"""

import re
import string
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')


def preprocess_text(text):
    """
    Preprocess the input text by performing the following steps:
    1. Convert to lowercase
    2. Remove punctuation and special characters
    3. Tokenize into words
    4. Remove stop words
    5. Lemmatize words
    
    Args:
        text (str): Input text to preprocess
        
    Returns:
        tuple: (cleaned_text, tokens_list)
    """
    # Step 1: Convert to lowercase
    text_lower = text.lower()
    
    # Step 2: Remove punctuation and special characters
    # Keep only alphabetic characters and spaces
    text_cleaned = re.sub(r'[^a-z\s]', '', text_lower)
    
    # Step 3: Tokenize into words
    tokens = word_tokenize(text_cleaned)
    
    # Step 4: Remove stop words
    stop_words = set(stopwords.words('english'))
    tokens_no_stopwords = [word for word in tokens if word not in stop_words and word.strip()]
    
    # Step 5: Lemmatize words (reduce to base form)
    lemmatizer = WordNetLemmatizer()
    lemmatized_tokens = [lemmatizer.lemmatize(word) for word in tokens_no_stopwords]
    
    # Reconstruct cleaned text
    cleaned_text = ' '.join(lemmatized_tokens)
    
    return cleaned_text, lemmatized_tokens


def calculate_tfidf_and_similarity(sentence1, sentence2):
    """
    Calculate TF-IDF vectors and cosine similarity between two sentences.
    
    Args:
        sentence1 (str): First preprocessed sentence
        sentence2 (str): Second preprocessed sentence
        
    Returns:
        dict: Dictionary containing TF-IDF features, vectors, and similarity score
    """
    # Create TF-IDF vectorizer
    vectorizer = TfidfVectorizer()
    
    # Fit and transform both sentences
    corpus = [sentence1, sentence2]
    tfidf_matrix = vectorizer.fit_transform(corpus)
    
    # Get feature names (vocabulary)
    feature_names = vectorizer.get_feature_names_out()
    
    # Convert sparse matrix to dense array for display
    tfidf_array = tfidf_matrix.toarray()
    
    # Calculate cosine similarity
    similarity_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    
    return {
        'feature_names': feature_names,
        'tfidf_vector_1': tfidf_array[0],
        'tfidf_vector_2': tfidf_array[1],
        'similarity_score': similarity_score
    }


def interpret_similarity(score):
    """
    Interpret the similarity score and provide a human-readable message.
    
    Args:
        score (float): Similarity score between 0 and 1
        
    Returns:
        str: Interpretation message
    """
    if score >= 0.8:
        return "High Similarity - The sentences are very similar in meaning."
    elif score >= 0.5:
        return "Medium Similarity - The sentences share some common concepts."
    elif score >= 0.2:
        return "Low Similarity - The sentences have minimal overlap."
    else:
        return "Very Low Similarity - The sentences are quite different."


def display_results(original1, original2, cleaned1, cleaned2, tokens1, tokens2, tfidf_results):
    """
    Display all intermediate results and final similarity score.
    
    Args:
        original1 (str): Original first sentence
        original2 (str): Original second sentence
        cleaned1 (str): Cleaned first sentence
        cleaned2 (str): Cleaned second sentence
        tokens1 (list): Tokens from first sentence
        tokens2 (list): Tokens from second sentence
        tfidf_results (dict): TF-IDF calculation results
    """
    print("\n" + "="*80)
    print("TEXT SIMILARITY CHECKER - RESULTS")
    print("="*80)
    
    # Original sentences
    print("\n[1] ORIGINAL SENTENCES:")
    print(f"  Sentence 1: {original1}")
    print(f"  Sentence 2: {original2}")
    
    # Preprocessed sentences
    print("\n[2] PREPROCESSED SENTENCES (after cleaning):")
    print(f"  Sentence 1: {cleaned1}")
    print(f"  Sentence 2: {cleaned2}")
    
    # Tokenized words
    print("\n[3] TOKENIZED WORDS:")
    print(f"  Sentence 1 tokens: {tokens1}")
    print(f"  Sentence 2 tokens: {tokens2}")
    
    # TF-IDF features
    print("\n[4] TF-IDF FEATURE NAMES (Vocabulary):")
    print(f"  {list(tfidf_results['feature_names'])}")
    
    # TF-IDF vectors
    print("\n[5] TF-IDF VECTORS:")
    print(f"  Sentence 1 vector:")
    for i, feature in enumerate(tfidf_results['feature_names']):
        if tfidf_results['tfidf_vector_1'][i] > 0:
            print(f"    {feature}: {tfidf_results['tfidf_vector_1'][i]:.4f}")
    
    print(f"\n  Sentence 2 vector:")
    for i, feature in enumerate(tfidf_results['feature_names']):
        if tfidf_results['tfidf_vector_2'][i] > 0:
            print(f"    {feature}: {tfidf_results['tfidf_vector_2'][i]:.4f}")
    
    # Similarity score
    similarity = tfidf_results['similarity_score']
    print("\n[6] COSINE SIMILARITY SCORE:")
    print(f"  Score: {similarity:.4f}")
    print(f"  Percentage: {similarity * 100:.2f}%")
    
    # Interpretation
    print("\n[7] INTERPRETATION:")
    print(f"  {interpret_similarity(similarity)}")
    
    print("\n" + "="*80)


def main():
    """
    Main function to run the text similarity checker.
    """
    print("\n" + "="*80)
    print("WELCOME TO TEXT SIMILARITY CHECKER")
    print("Using TF-IDF Vectorization and Cosine Similarity")
    print("="*80)
    
    # Get user input
    print("\nPlease enter two sentences to compare:")
    sentence1 = input("\nSentence 1: ").strip()
    sentence2 = input("Sentence 2: ").strip()
    
    # Validate input
    if not sentence1 or not sentence2:
        print("\nError: Both sentences must be non-empty!")
        return
    
    # Preprocess both sentences
    print("\n[Processing] Preprocessing sentences...")
    cleaned1, tokens1 = preprocess_text(sentence1)
    cleaned2, tokens2 = preprocess_text(sentence2)
    
    # Check if preprocessing resulted in empty sentences
    if not cleaned1 or not cleaned2:
        print("\nWarning: After preprocessing, one or both sentences are empty.")
        print("This may happen if the sentences contain only stop words or punctuation.")
        print("Similarity score will be 0.")
        print("\n" + "="*80)
        return
    
    # Calculate TF-IDF and similarity
    print("[Processing] Calculating TF-IDF vectors...")
    print("[Processing] Computing cosine similarity...")
    tfidf_results = calculate_tfidf_and_similarity(cleaned1, cleaned2)
    
    # Display all results
    display_results(sentence1, sentence2, cleaned1, cleaned2, 
                   tokens1, tokens2, tfidf_results)


if __name__ == "__main__":
    main()
