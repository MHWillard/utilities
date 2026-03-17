#!/usr/bin/env python3
"""
Launch multiple URLs in a new instance of Chrome, one per tab.
URLs are read from a text file specified by the URLS_FILE environment variable.
Chrome executable path is specified by the CHROME_PATH environment variable.
"""

import os
import subprocess
import sys
from pathlib import Path

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
except ImportError:
    print("Error: python-dotenv package is required.")
    print("Install it with: pip install python-dotenv")
    sys.exit(1)

# Get the directory where this script is located
script_dir = Path(__file__).resolve().parent
env_path = script_dir / '.env'

if env_path.exists():
    load_dotenv(env_path)
else:
    print(f"Warning: .env file not found at {env_path}")
    print("Please create a .env file with URLS_FILE and CHROME_PATH variables.")


def get_env_var(name: str, description: str) -> str:
    """Get an environment variable or exit with an error message."""
    value = os.environ.get(name)
    if not value:
        print(f"Error: Environment variable '{name}' is not set.")
        print(f"Description: {description}")
        sys.exit(1)
    return value


def read_urls_from_file(file_path: str) -> list[str]:
    """Read URLs from a text file, one per line."""
    # Resolve relative paths from the script's directory
    script_dir = Path(__file__).resolve().parent
    resolved_path = script_dir / file_path
    
    if not resolved_path.exists():
        print(f"Error: URL file not found: {resolved_path}")
        sys.exit(1)
    
    with open(resolved_path, 'r', encoding='utf-8') as f:
        urls = []
        for line in f:
            url = line.strip()
            # Skip empty lines and comments
            if url and not url.startswith('#'):
                urls.append(url)
    
    if not urls:
        print("Error: No valid URLs found in the file.")
        sys.exit(1)
    
    return urls


def launch_chrome_with_urls(chrome_path: str, urls: list[str]) -> None:
    """Launch Chrome with all URLs in separate tabs."""
    if not os.path.exists(chrome_path):
        print(f"Error: Chrome executable not found: {chrome_path}")
        sys.exit(1)
    
    # Build the command with all URLs
    # Chrome will open all URLs in new tabs in a single window
    command = [chrome_path] + urls
    
    print(f"Launching Chrome with {len(urls)} URL(s)...")
    print(f"Chrome path: {chrome_path}")
    for i, url in enumerate(urls, 1):
        print(f"  Tab {i}: {url}")
    
    # Start Chrome as a new process
    # Using CREATE_NEW_PROCESS_GROUP to ensure it runs independently
    subprocess.Popen(
        command,
        creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    
    print("Chrome launched successfully!")
    sys.exit(0)


def main() -> None:
    """Main entry point."""
    # Get environment variables
    urls_file = get_env_var(
        'URLS_FILE',
        'Path to the text file containing URLs (one per line)'
    )
    chrome_path = get_env_var(
        'CHROME_PATH',
        'Path to the Chrome executable (chrome.exe)'
    )
    
    # Read URLs from file
    urls = read_urls_from_file(urls_file)
    
    # Launch Chrome with URLs
    launch_chrome_with_urls(chrome_path, urls)


if __name__ == '__main__':
    main()
