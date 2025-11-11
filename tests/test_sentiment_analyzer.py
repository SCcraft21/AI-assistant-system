"""
Unit tests for Sentiment Analyzer
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from jarvis_ai.core.sentiment_analyzer import SentimentAnalyzer


def test_joy_sentiment():
    """Test joy/happy sentiment detection"""
    analyzer = SentimentAnalyzer()
    
    test_cases = [
        "I'm so happy today!",
        "This is amazing and wonderful!",
        "I love this, it's perfect!"
    ]
    
    for text in test_cases:
        result = analyzer.analyze(text)
        assert result['dominant_emotion'] == 'joy'
        assert result['is_positive'] == True


def test_sadness_sentiment():
    """Test sadness sentiment detection"""
    analyzer = SentimentAnalyzer()
    
    test_cases = [
        "I'm feeling sad today",
        "This is terrible and awful",
        "I'm disappointed and unhappy"
    ]
    
    for text in test_cases:
        result = analyzer.analyze(text)
        assert result['dominant_emotion'] == 'sadness'
        assert result['is_negative'] == True


def test_anger_sentiment():
    """Test anger sentiment detection"""
    analyzer = SentimentAnalyzer()
    
    test_cases = [
        "I'm so angry right now",
        "This is frustrating and annoying",
        "I'm furious about this"
    ]
    
    for text in test_cases:
        result = analyzer.analyze(text)
        assert result['dominant_emotion'] == 'anger'
        assert result['is_negative'] == True


def test_curiosity_sentiment():
    """Test curiosity sentiment detection"""
    analyzer = SentimentAnalyzer()
    
    test_cases = [
        "Why does this happen?",
        "How does this work?",
        "I'm curious about this"
    ]
    
    for text in test_cases:
        result = analyzer.analyze(text)
        assert result['dominant_emotion'] == 'curiosity'


def test_neutral_sentiment():
    """Test neutral sentiment"""
    analyzer = SentimentAnalyzer()
    
    result = analyzer.analyze("The sky is blue")
    assert result['dominant_emotion'] == 'neutral'
    assert result['is_neutral'] == True


def test_get_emotion_shortcut():
    """Test get_emotion shortcut method"""
    analyzer = SentimentAnalyzer()
    
    emotion = analyzer.get_emotion("I'm so happy!")
    assert emotion == 'joy'


def test_custom_emotion():
    """Test adding custom emotion keywords"""
    analyzer = SentimentAnalyzer()
    
    analyzer.add_emotion_keywords('excitement', ['pumped', 'hyped', 'stoked'])
    result = analyzer.analyze("I'm so pumped and hyped!")
    assert result['dominant_emotion'] == 'excitement'


if __name__ == "__main__":
    print("Running Sentiment Analyzer tests...")
    test_joy_sentiment()
    print("✅ Joy sentiment test passed")
    test_sadness_sentiment()
    print("✅ Sadness sentiment test passed")
    test_anger_sentiment()
    print("✅ Anger sentiment test passed")
    test_curiosity_sentiment()
    print("✅ Curiosity sentiment test passed")
    test_neutral_sentiment()
    print("✅ Neutral sentiment test passed")
    test_get_emotion_shortcut()
    print("✅ Get emotion shortcut test passed")
    test_custom_emotion()
    print("✅ Custom emotion test passed")
    print("\n✅ All tests passed!")