"""
Unit tests for Intent Classifier
"""

import sys
import os 
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__),'../..')))

from AI-assistant-system.intent_classifier.py import intent_classifier

def test_greeting_intent():
    """Test greeting detection"""
    classifier = IntentClassifier()

    test_cases = [
        "hello",
        "hi there",
        "good morning",
        "hey"
    ]
    
    for text in test_cases:
        result = classifier.classify(text)
        assert result['name'] == 'greeting'
        assert result['confidence'] >= 90


def test_time_query_intent():
    """Test time query detection"""
    classifier = IntentClassifier()
    
    test_cases = [
        "what time is it",
        "what's the time",
        "tell me the time",
        "current time"
    ]
    
    for text in test_cases:
        result = classifier.classify(text)
        assert result['name'] == 'time_query'
        assert result['confidence'] >= 90


def test_joke_request_intent():
    """Test joke request detection"""
    classifier = IntentClassifier()
    
    test_cases = [
        "tell me a joke",
        "make me laugh",
        "something funny"
    ]
    
    for text in test_cases:
        result = classifier.classify(text)
        assert result['name'] == 'joke_request'
        assert result['confidence'] >= 90


def test_general_intent():
    """Test general/unknown intent"""
    classifier = IntentClassifier()
    
    result = classifier.classify("this is a random message")
    assert result['name'] == 'general'
    assert result['confidence'] == 50


def test_custom_intent():
    """Test adding custom intent"""
    classifier = IntentClassifier()
    
    classifier.add_custom_intent(
        'test_intent',
        [r'test pattern'],
        confidence=85
    )
    
    result = classifier.classify("test pattern")
    assert result['name'] == 'test_intent'
    assert result['confidence'] == 85


def test_get_all_intents():
    """Test getting all intent names"""
    classifier = IntentClassifier()
    intents = classifier.get_all_intents()
    
    assert 'greeting' in intents
    assert 'time_query' in intents
    assert 'joke_request' in intents
    assert len(intents) > 10


if __name__ == "__main__":
    print("Running Intent Classifier tests...")
    test_greeting_intent()
    print("✅ Greeting intent test passed")
    test_time_query_intent()
    print("✅ Time query intent test passed")
    test_joke_request_intent()
    print("✅ Joke request intent test passed")
    test_general_intent()
    print("✅ General intent test passed")
    test_custom_intent()
    print("✅ Custom intent test passed")
    test_get_all_intents()
    print("✅ Get all intents test passed")
    print("\n✅ All tests passed!")