"""
Unit tests for JARVIS Engine
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from jarvis_ai.core.engine import JarvisEngine


def test_engine_initialization():
    """Test engine initializes correctly"""
    engine = JarvisEngine()
    
    assert engine.intent_classifier is not None
    assert engine.entity_extractor is not None
    assert engine.sentiment_analyzer is not None
    assert engine.context_manager is not None
    assert engine.response_generator is not None
    assert engine.memory_manager is not None


def test_basic_processing():
    """Test basic message processing"""
    engine = JarvisEngine()
    
    result = engine.process("Hello JARVIS")
    
    assert 'response' in result
    assert 'reasoning' in result
    assert 'personality' in result
    assert 'intent' in result
    assert 'sentiment' in result
    assert 'processing_time' in result
    assert isinstance(result['response'], str)
    assert len(result['response']) > 0


def test_greeting_processing():
    """Test greeting message processing"""
    engine = JarvisEngine()
    
    result = engine.process("Hello")
    
    assert result['intent']['name'] == 'greeting'
    assert result['intent']['confidence'] >= 90
    assert len(result['response']) > 0


def test_time_query_processing():
    """Test time query processing"""
    engine = JarvisEngine()
    
    result = engine.process("What time is it?")
    
    assert result['intent']['name'] == 'time_query'
    assert 'time' in result['response'].lower() or ':' in result['response']


def test_joke_request_processing():
    """Test joke request processing"""
    engine = JarvisEngine()
    
    result = engine.process("Tell me a joke")
    
    assert result['intent']['name'] == 'joke_request'
    assert len(result['response']) > 0


def test_processing_layers():
    """Test processing layers are recorded"""
    engine = JarvisEngine()
    
    result = engine.process("Hello")
    
    assert 'processing_layers' in result
    assert len(result['processing_layers']) > 0
    assert any('Layer 1' in layer for layer in result['processing_layers'])
    assert any('Layer 6' in layer for layer in result['processing_layers'])


def test_memory_persistence():
    """Test memory persists across interactions"""
    engine = JarvisEngine()
    
    # First interaction
    engine.process("Hello")
    stats1 = engine.memory_manager.get_learning_stats()
    assert stats1['interactions'] == 1
    
    # Second interaction
    engine.process("What time is it?")
    stats2 = engine.memory_manager.get_learning_stats()
    assert stats2['interactions'] == 2


def test_context_tracking():
    """Test context is tracked"""
    engine = JarvisEngine()
    
    engine.process("Hello JARVIS")
    context = engine.get_context_summary()
    
    assert context['topics_count'] >= 1
    assert context['conversation_length'] >= 1


def test_conversation_history():
    """Test conversation history"""
    engine = JarvisEngine()
    
    engine.process("Hello")
    engine.process("What time is it?")
    
    history = engine.get_conversation_history(10)
    assert len(history) == 2
    assert history[0]['input'] == "Hello"
    assert history[1]['input'] == "What time is it?"


def test_reset_functionality():
    """Test reset clears memory and context"""
    engine = JarvisEngine()
    
    # Add some data
    engine.process("Hello")
    engine.process("What time is it?")
    
    # Reset
    engine.reset()
    
    # Check everything is cleared
    stats = engine.memory_manager.get_learning_stats()
    assert stats['interactions'] == 0
    
    context = engine.get_context_summary()
    assert context['topics_count'] == 0
    assert context['conversation_length'] == 0


def test_sentiment_detection():
    """Test sentiment is detected correctly"""
    engine = JarvisEngine()
    
    result = engine.process("I'm so happy today!")
    assert result['sentiment'] in ['joy', 'neutral']


def test_entity_extraction():
    """Test entities are extracted"""
    engine = JarvisEngine()
    
    result = engine.process("Call me at 2:30 PM tomorrow")
    assert 'entities' in result


if __name__ == "__main__":
    print("Running JARVIS Engine tests...")
    test_engine_initialization()
    print("✅ Engine initialization test passed")
    test_basic_processing()
    print("✅ Basic processing test passed")
    test_greeting_processing()
    print("✅ Greeting processing test passed")
    test_time_query_processing()
    print("✅ Time query processing test passed")
    test_joke_request_processing()
    print("✅ Joke request processing test passed")
    test_processing_layers()
    print("✅ Processing layers test passed")
    test_memory_persistence()
    print("✅ Memory persistence test passed")
    test_context_tracking()
    print("✅ Context tracking test passed")
    test_conversation_history()
    print("✅ Conversation history test passed")
    test_reset_functionality()
    print("✅ Reset functionality test passed")
    test_sentiment_detection()
    print("✅ Sentiment detection test passed")
    test_entity_extraction()
    print("✅ Entity extraction test passed")
    print("\n✅ All tests passed!")