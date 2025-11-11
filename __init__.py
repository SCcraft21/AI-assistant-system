"""
JARVIS AI - Multi-Layered Intelligence System
Just A Rather Very Intelligent System

A sophisticated AI assistant with 6-layer processing architecture
featuring intent classification, sentiment analysis, context management,
and natural language generation.

Author: Your Name
Version: 1.0.0
License: MIT
"""

__version__ = "1.0.0"
__author__ = "Shitij Chatterjee"
__description__ = "Advanced AI with 6-layer processing architecture"
__license__ = "MIT"

# Import main engine for easy access
from .core.engine import JarvisEngine

# Export main components
__all__ = ['JarvisEngine']


def get_version() -> str:
    """Get JARVIS version"""
    return __version__


def get_info() -> dict:
    """Get JARVIS information"""
    return {
        'name': 'JARVIS AI',
        'version': __version__,
        'author': __author__,
        'description': __description__,
        'license': __license__
    }