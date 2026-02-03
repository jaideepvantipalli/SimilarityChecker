import React from 'react';
import './ResultDisplay.css';

function ResultDisplay({ result }) {
    const { original, preprocessed, tokens, tfidf, similarity } = result;

    // Get similarity color based on score
    const getSimilarityColor = (score) => {
        if (score >= 0.8) return '#4ade80'; // Green
        if (score >= 0.5) return '#60a5fa'; // Blue
        if (score >= 0.2) return '#fbbf24'; // Yellow
        return '#f87171'; // Red
    };

    const similarityColor = getSimilarityColor(similarity.score);

    return (
        <div className="results-section">
            {/* Similarity Score Card */}
            <div className="score-card">
                <h2 className="section-title">Similarity Score</h2>
                <div className="score-display">
                    <div
                        className="score-circle"
                        style={{
                            background: `conic-gradient(${similarityColor} ${similarity.percentage}%, rgba(255,255,255,0.1) 0%)`
                        }}
                    >
                        <div className="score-inner">
                            <div className="score-value">{similarity.percentage}%</div>
                            <div className="score-label">Similar</div>
                        </div>
                    </div>
                    <div className="score-details">
                        <div className="score-metric">
                            <span className="metric-label">Cosine Similarity:</span>
                            <span className="metric-value">{similarity.score.toFixed(4)}</span>
                        </div>
                        <div className="interpretation" style={{ color: similarityColor }}>
                            {similarity.interpretation}
                        </div>
                    </div>
                </div>
            </div>

            {/* Preprocessed Text */}
            <div className="result-card">
                <h3 className="card-title">
                    <svg className="card-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                    </svg>
                    Preprocessed Text
                </h3>
                <div className="text-comparison">
                    <div className="text-box">
                        <div className="text-label">Original Sentence 1:</div>
                        <div className="text-content original">{original.sentence1}</div>
                        <div className="text-label">Cleaned:</div>
                        <div className="text-content cleaned">{preprocessed.sentence1}</div>
                    </div>
                    <div className="text-box">
                        <div className="text-label">Original Sentence 2:</div>
                        <div className="text-content original">{original.sentence2}</div>
                        <div className="text-label">Cleaned:</div>
                        <div className="text-content cleaned">{preprocessed.sentence2}</div>
                    </div>
                </div>
            </div>

            {/* Tokens */}
            <div className="result-card">
                <h3 className="card-title">
                    <svg className="card-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z" />
                    </svg>
                    Tokenized Words
                </h3>
                <div className="tokens-grid">
                    <div className="tokens-box">
                        <div className="tokens-label">Sentence 1 Tokens ({tokens.sentence1.length}):</div>
                        <div className="tokens-list">
                            {tokens.sentence1.map((token, idx) => (
                                <span key={idx} className="token">{token}</span>
                            ))}
                        </div>
                    </div>
                    <div className="tokens-box">
                        <div className="tokens-label">Sentence 2 Tokens ({tokens.sentence2.length}):</div>
                        <div className="tokens-list">
                            {tokens.sentence2.map((token, idx) => (
                                <span key={idx} className="token">{token}</span>
                            ))}
                        </div>
                    </div>
                </div>
            </div>

            {/* TF-IDF Vectors */}
            <div className="result-card">
                <h3 className="card-title">
                    <svg className="card-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                    </svg>
                    TF-IDF Vectors
                </h3>

                <div className="vocabulary-section">
                    <div className="vocab-label">Vocabulary ({tfidf.features.length} unique terms):</div>
                    <div className="vocab-list">
                        {tfidf.features.map((feature, idx) => (
                            <span key={idx} className="vocab-term">{feature}</span>
                        ))}
                    </div>
                </div>

                <div className="vectors-grid">
                    <div className="vector-box">
                        <div className="vector-label">Sentence 1 Vector:</div>
                        <div className="vector-values">
                            {Object.keys(tfidf.vector1).length > 0 ? (
                                Object.entries(tfidf.vector1).map(([term, value]) => (
                                    <div key={term} className="vector-item">
                                        <span className="vector-term">{term}:</span>
                                        <span className="vector-value">{value}</span>
                                        <div
                                            className="vector-bar"
                                            style={{ width: `${value * 100}%` }}
                                        ></div>
                                    </div>
                                ))
                            ) : (
                                <div className="empty-vector">No non-zero values</div>
                            )}
                        </div>
                    </div>

                    <div className="vector-box">
                        <div className="vector-label">Sentence 2 Vector:</div>
                        <div className="vector-values">
                            {Object.keys(tfidf.vector2).length > 0 ? (
                                Object.entries(tfidf.vector2).map(([term, value]) => (
                                    <div key={term} className="vector-item">
                                        <span className="vector-term">{term}:</span>
                                        <span className="vector-value">{value}</span>
                                        <div
                                            className="vector-bar"
                                            style={{ width: `${value * 100}%` }}
                                        ></div>
                                    </div>
                                ))
                            ) : (
                                <div className="empty-vector">No non-zero values</div>
                            )}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}

export default ResultDisplay;
