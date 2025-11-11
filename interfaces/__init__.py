"""
User Interface Modules

This package contains all available user interfaces for JARVIS:
- CLI: Command-line interface
- Gradio: Web-based interface
- Flask: REST API with browser UI
- FastAPI: Modern async API
- Tkinter: Desktop GUI

Each interface uses the same core JarvisEngine but provides
different ways to interact with the AI.
"""

__all__ = []

# Note: Interfaces are imported dynamically to avoid dependency issues
# Import them directly when needed:
# from interfaces.cli_interface import launch_cli
# from interfaces.gradio_interface import launch_gradio
# etc.