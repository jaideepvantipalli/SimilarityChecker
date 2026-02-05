import { useState } from 'react';
import axios from 'axios';
import ResultDisplay from './components/ResultDisplay';
import './App.css';

// Get API URL from environment variable, fallback to localhost for development
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000';

function App() {
    const [sentence1, setSentence1] = useState('');
    const [sentence2, setSentence2] = useState('');
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);

    const handleCalculate = async () => {
        // Validate input
        if (!sentence1.trim() || !sentence2.trim()) {
            setError('Please enter both sentences');
            return;
        }

        setLoading(true);
        setError(null);
        setResult(null);

        try {
            const response = await axios.post(`${API_URL}/api/similarity`, {
                sentence1: sentence1.trim(),
                sentence2: sentence2.trim()
            });

            if (response.data.success) {
                setResult(response.data.data);
            } else {
                setError(response.data.error || 'Failed to calculate similarity');
            }
        } catch (err) {
            console.error('Error:', err);
            setError(
                err.response?.data?.error ||
                'Failed to connect to the server. Make sure the Flask backend is running on port 5000.'
            );
        } finally {
            setLoading(false);
        }
    };

    const handleClear = () => {
        setSentence1('');
        setSentence2('');
        setResult(null);
        setError(null);
    };

    const handleExample = () => {
        setSentence1('I love natural language processing and machine learning');
        setSentence2('Natural language processing is a fascinating field of AI');
        setResult(null);
        setError(null);
    };

    return (
        <div className="app">
            <div className="container">
                {/* Header */}
                <header className="header">
                    <div className="header-content">
                        <h1 className="title">
                            <span className="gradient-text">Text Similarity Checker -by Jaideep Vantipalli</span>
                        </h1>
                        <p className="subtitle">
                            Analyze text similarity using TF-IDF Vectorization and Cosine Similarity
                        </p>
                    </div>
                </header>

                {/* Input Section */}
                <div className="input-section">
                    <div className="input-grid">
                        <div className="input-group">
                            <label htmlFor="sentence1" className="label">
                                <span className="label-text">Sentence 1</span>
                                <span className="label-count">{sentence1.length} characters</span>
                            </label>
                            <textarea
                                id="sentence1"
                                className="textarea"
                                placeholder="Enter your first sentence here..."
                                value={sentence1}
                                onChange={(e) => setSentence1(e.target.value)}
                                rows={5}
                            />
                        </div>

                        <div className="input-group">
                            <label htmlFor="sentence2" className="label">
                                <span className="label-text">Sentence 2</span>
                                <span className="label-count">{sentence2.length} characters</span>
                            </label>
                            <textarea
                                id="sentence2"
                                className="textarea"
                                placeholder="Enter your second sentence here..."
                                value={sentence2}
                                onChange={(e) => setSentence2(e.target.value)}
                                rows={5}
                            />
                        </div>
                    </div>

                    {/* Action Buttons */}
                    <div className="button-group">
                        <button
                            className="btn btn-primary"
                            onClick={handleCalculate}
                            disabled={loading}
                        >
                            {loading ? (
                                <>
                                    <span className="spinner"></span>
                                    Calculating...
                                </>
                            ) : (
                                <>
                                    <svg className="btn-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 7h6m0 10v-3m-3 3h.01M9 17h.01M9 14h.01M12 14h.01M15 11h.01M12 11h.01M9 11h.01M7 21h10a2 2 0 002-2V5a2 2 0 00-2-2H7a2 2 0 00-2 2v14a2 2 0 002 2z" />
                                    </svg>
                                    Calculate Similarity
                                </>
                            )}
                        </button>

                        <button
                            className="btn btn-secondary"
                            onClick={handleExample}
                            disabled={loading}
                        >
                            <svg className="btn-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                            </svg>
                            Try Example
                        </button>

                        <button
                            className="btn btn-outline"
                            onClick={handleClear}
                            disabled={loading}
                        >
                            <svg className="btn-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                            </svg>
                            Clear
                        </button>
                    </div>

                    {/* Error Message */}
                    {error && (
                        <div className="alert alert-error">
                            <svg className="alert-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                            </svg>
                            <span>{error}</span>
                        </div>
                    )}
                </div>

                {/* Results Section */}
                {result && <ResultDisplay result={result} />}

                {/* Footer */}
                <footer className="footer">
                    <p>Built with TF-IDF Vectorization & Cosine Similarity Algorithm</p>
                    <p className="footer-tech">React.js + Python Flask + scikit-learn</p>
                </footer>
            </div>
        </div>
    );
}

export default App;
