"""
JARVIS AI - Main Entry Point
Choose and launch your preferred interface
"""

import sys
from typing import Optional

def show_menu() -> str:
    """Display interface selection menu"""
    print("\n"+"="*70)
    print("JARVIS AI - Multi-Layered Intelligence System")
    print("="*70)
    print("\n Choose your interface:\n")
    print("1. Gradio Web Interface (Recommended)")
    print("2. Flask Web API")
    print("3. FastAPI")
    print("4. Command-Line Interface (CLI)")
    print("5.Tkinter Desktop GUI")
    print("\n"+"="*70)

    return input("\n Enter your choice (1-5):").strip()

def launch_interface(choice: str) -> None:
    """"Launch Selected interface"""

    if choice == '1' or choice.lower() == 'gradio':
        from interfaces.gradio_interface import lauch_gradio
        launch_gradio()

 elif choice == '2' or choice.lower() == 'flask':
        from interfaces.flask_interface import launch_flask
        launch_flask()
    
    elif choice == '3' or choice.lower() == 'fastapi':
        from interfaces.fastapi_interface import launch_fastapi
        launch_fastapi()
    
    elif choice == '4' or choice.lower() == 'cli':
        from interfaces.cli_interface import launch_cli
        launch_cli()
    
    elif choice == '5' or choice.lower() == 'tkinter':
        from interfaces.tkinter_interface import launch_tkinter
        launch_tkinter()
    
    else:
        print("\n❌ Invalid choice. Please run again and select 1-5.")


def main() -> None:
    """Main entry point"""
    # Check for command-line arguments
    if len(sys.argv) > 1:
        choice = sys.argv[1].lower()
        launch_interface(choice)
    else:
        # Interactive menu
        choice = show_menu()
        launch_interface(choice)

if __name__ == "__main__":
      main()