"""
Similarity Engine Module

Core text similarity calculation logic using TF-IDF and Cosine Similarity.
This module is used by both the CLI and the Flask API.

Author: NLP Engineer
Date: 2026-02-03
"""

import re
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
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)


def preprocess_text(text):
    """
    Preprocess the input text by performing:
    1. Lowercase conversion
    2. Punctuation and special character removal
    3. Tokenization
    4. Stop word removal
    5. Lemmatization
    
    Args:
        text (str): Input text to preprocess
        
    Returns:
        tuple: (cleaned_text, tokens_list)
    """
    # Convert to lowercase
    text_lower = text.lower()
    
    # Remove punctuation and special characters (keep only alphabetic)
    text_cleaned = re.sub(r'[^a-z\s]', '', text_lower)
    
    # Tokenize into words
    tokens = word_tokenize(text_cleaned)
    
    # Remove stop words
    stop_words = set(stopwords.words('english'))
    tokens_no_stopwords = [word for word in tokens if word not in stop_words and word.strip()]
    
    # Lemmatize words
    lemmatizer = WordNetLemmatizer()
    lemmatized_tokens = [lemmatizer.lemmatize(word) for word in tokens_no_stopwords]
    
    # Reconstruct cleaned text
    cleaned_text = ' '.join(lemmatized_tokens)
    
    return cleaned_text, lemmatized_tokens


def interpret_similarity(score):
    """
    Interpret the similarity score with a human-readable message.
    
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


def calculate_similarity(sentence1, sentence2):
    """
    Calculate similarity between two sentences and return all intermediate results.
    
    Args:
        sentence1 (str): First sentence
        sentence2 (str): Second sentence
        
    Returns:
        dict: Complete results including preprocessing, TF-IDF, and similarity
    """
    # Preprocess both sentences
    cleaned1, tokens1 = preprocess_text(sentence1)
    cleaned2, tokens2 = preprocess_text(sentence2)
    
    # Check if preprocessing resulted in empty sentences
    if not cleaned1 or not cleaned2:
        return {
            'error': 'After preprocessing, one or both sentences are empty. '
                    'This may happen if sentences contain only stop words or punctuation.'
        }
    
    # Calculate TF-IDF
    vectorizer = TfidfVectorizer()
    corpus = [cleaned1, cleaned2]
    tfidf_matrix = vectorizer.fit_transform(corpus)
    
    # Get feature names and vectors
    feature_names = vectorizer.get_feature_names_out()
    tfidf_array = tfidf_matrix.toarray()
    
    # Create feature-value dictionaries for easier frontend display
    vector1_dict = {}
    vector2_dict = {}
    
    for i, feature in enumerate(feature_names):
        if tfidf_array[0][i] > 0:
            vector1_dict[feature] = round(tfidf_array[0][i], 4)
        if tfidf_array[1][i] > 0:
            vector2_dict[feature] = round(tfidf_array[1][i], 4)
    
    # Calculate cosine similarity
    similarity_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    
    # Prepare result
    result = {
        'original': {
            'sentence1': sentence1,
            'sentence2': sentence2
        },
        'preprocessed': {
            'sentence1': cleaned1,
            'sentence2': cleaned2
        },
        'tokens': {
            'sentence1': tokens1,
            'sentence2': tokens2
        },
        'tfidf': {
            'features': list(feature_names),
            'vector1': vector1_dict,
            'vector2': vector2_dict
        },
        'similarity': {
            'score': round(similarity_score, 4),
            'percentage': round(similarity_score * 100, 2),
            'interpretation': interpret_similarity(similarity_score)
        }
    }
    
    return result
