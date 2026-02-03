# Text Similarity Checker

A comprehensive text similarity analysis tool using **TF-IDF Vectorization** and **Cosine Similarity**. This project includes a Python CLI tool, a Flask REST API backend, and a modern React.js frontend.

## Features

- 🔍 **Text Similarity Analysis** using TF-IDF and Cosine Similarity
- 🧹 **Complete Text Preprocessing** (lowercasing, punctuation removal, tokenization, stop word removal, lemmatization)
- 📊 **Visual Results Display** with intermediate steps
- 🎨 **Modern React UI** with glassmorphism design
- 🚀 **REST API** for integration with other applications
- 📚 **Comprehensive Documentation** with mathematical formulas and manual calculations

## Project Structure

```
SimilarityChecker/
├── similarity_checker.py                    # CLI Python script
├── Similarity_Checker_Formulas_and_Theory.txt  # Mathematical documentation
├── backend/
│   ├── app.py                              # Flask REST API server
│   ├── similarity_engine.py                # Core similarity calculation module
│   └── requirements.txt                    # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.jsx                         # Main React component
│   │   ├── App.css                         # App styles
│   │   ├── components/
│   │   │   ├── ResultDisplay.jsx           # Results visualization component
│   │   │   └── ResultDisplay.css           # Results styles
│   │   ├── main.jsx                        # React entry point
│   │   └── index.css                       # Global styles
│   ├── index.html                          # HTML template
│   ├── package.json                        # Node dependencies
│   └── vite.config.js                      # Vite configuration
└── README.md                               # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Download required NLTK data (will happen automatically on first run):
```python
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install Node dependencies:
```bash
npm install
```

## Usage

### Option 1: Command-Line Interface (CLI)

Run the standalone Python script:

```bash
python similarity_checker.py
```

Follow the prompts to enter two sentences for comparison.

**Example:**
```
Sentence 1: I love natural language processing
Sentence 2: Natural language processing is amazing
```

### Option 2: Web Application

#### Start the Backend Server

1. Navigate to the backend directory:
```bash
cd backend
```

2. Run the Flask server:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

#### Start the Frontend Development Server

1. Open a new terminal and navigate to the frontend directory:
```bash
cd frontend
```

2. Run the development server:
```bash
npm run dev
```

The web application will be available at `http://localhost:3000`

3. Open your browser and navigate to `http://localhost:3000`

## API Documentation

### POST /api/similarity

Calculate similarity between two sentences.

**Request Body:**
```json
{
  "sentence1": "First sentence text",
  "sentence2": "Second sentence text"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "original": {
      "sentence1": "...",
      "sentence2": "..."
    },
    "preprocessed": {
      "sentence1": "...",
      "sentence2": "..."
    },
    "tokens": {
      "sentence1": [...],
      "sentence2": [...]
    },
    "tfidf": {
      "features": [...],
      "vector1": {...},
      "vector2": {...}
    },
    "similarity": {
      "score": 0.75,
      "percentage": 75.0,
      "interpretation": "High Similarity - The sentences are very similar in meaning."
    }
  }
}
```

### GET /api/health

Health check endpoint.

**Response:**
```json
{
  "success": true,
  "message": "Text Similarity API is running",
  "version": "1.0.0"
}
```

## Sample Outputs

### Example 1: High Similarity

**Input:**
- Sentence 1: "I love natural language processing"
- Sentence 2: "Natural language processing is amazing"

**Output:**
- Similarity Score: ~0.65 (65%)
- Interpretation: Medium-High Similarity

### Example 2: Low Similarity

**Input:**
- Sentence 1: "Python is a programming language"
- Sentence 2: "I love eating pizza"

**Output:**
- Similarity Score: ~0.0 (0%)
- Interpretation: Very Low Similarity

### Example 3: Perfect Similarity

**Input:**
- Sentence 1: "Machine learning is fascinating"
- Sentence 2: "Machine learning is fascinating"

**Output:**
- Similarity Score: 1.0 (100%)
- Interpretation: High Similarity

## How It Works

### 1. Text Preprocessing
- Convert to lowercase
- Remove punctuation and special characters
- Tokenize into words
- Remove stop words (common words like "the", "is", "and")
- Lemmatize words (reduce to base form)

### 2. TF-IDF Vectorization
- **TF (Term Frequency)**: Measures how often a term appears in a document
- **IDF (Inverse Document Frequency)**: Measures how rare or common a term is across documents
- **TF-IDF**: Combines TF and IDF to weight terms by importance

### 3. Cosine Similarity
- Converts text into numerical vectors
- Calculates the cosine of the angle between vectors
- Returns a score from 0 (completely different) to 1 (identical)

## Complexity Analysis

### Time Complexity
- Preprocessing: O(m) per document (m = number of words)
- TF-IDF Calculation: O(n × v) (n = documents, v = vocabulary size)
- Cosine Similarity: O(v) for one pair

### Space Complexity
- TF-IDF Matrix: O(n × v)
- For sparse matrices: O(n × k) where k = average non-zero terms

## Technologies Used

### Backend
- **Python 3.8+**
- **Flask** - Web framework
- **Flask-CORS** - Cross-origin resource sharing
- **scikit-learn** - TF-IDF vectorization and cosine similarity
- **NLTK** - Natural language processing toolkit
- **NumPy** - Numerical computing

### Frontend
- **React 18** - UI library
- **Vite** - Build tool and dev server
- **Axios** - HTTP client
- **CSS3** - Modern styling with glassmorphism

## Documentation

For detailed mathematical explanations, formulas, and step-by-step manual calculations, see:
- **Similarity_Checker_Formulas_and_Theory.txt**

This document includes:
- Mathematical foundations (TF, IDF, TF-IDF, Cosine Similarity)
- Complete manual calculation example
- Formula explanations
- Advantages and limitations
- Real-world applications
- Complexity analysis

## Similarity Score Interpretation

| Score Range | Interpretation |
|-------------|----------------|
| 0.8 - 1.0   | High Similarity - Very similar in meaning |
| 0.5 - 0.8   | Medium Similarity - Share common concepts |
| 0.2 - 0.5   | Low Similarity - Minimal overlap |
| 0.0 - 0.2   | Very Low Similarity - Quite different |

## Troubleshooting

### Backend Issues

**NLTK Data Not Found:**
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

**Port 5000 Already in Use:**
Edit `backend/app.py` and change the port:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Frontend Issues

**Cannot Connect to Backend:**
- Ensure Flask server is running on port 5000
- Check CORS configuration in `backend/app.py`
- Verify the API URL in `frontend/src/App.jsx`

**npm install fails:**
Try clearing npm cache:
```bash
npm cache clean --force
npm install
```

## Future Enhancements

- [ ] Support for multiple languages
- [ ] Batch processing of multiple sentence pairs
- [ ] Export results to CSV/JSON
- [ ] Advanced similarity metrics (Jaccard, Levenshtein)
- [ ] Word embeddings (Word2Vec, GloVe)
- [ ] Transformer-based models (BERT, Sentence-BERT)

## License

This project is created for educational purposes.

## Author
Jaideep vantipalli
Date: 2026-02-03

## Acknowledgments

- scikit-learn for TF-IDF implementation
- NLTK for text preprocessing tools
- React and Vite for modern frontend development
