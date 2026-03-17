# Link Launcher

This is a simple utility I pulled together to open multiple URLs, one per tab, in Chrome. I made it since I had links I was opening every day and I wanted a quick one-shot solution to run. To use:

1. Clone the repo.
2. Run `pip install -r requirements.txt` in command prompt in the repo folder.
3. Create an .env file with the following environment variables:
**URLS_FILE**: Path to a text file containing URLs. The text file should only have one URL per line.
**CHROME_PATH**: Path to your Chrome executable. Usually that'll be  `C:\Program Files\Google\Chrome\Application\chrome.exe`.

Once you're done, just run launch_urls.bat and it'll open them all up in Chrome.

This was created in Python using a simple AI agent (Ollama using qwen3-coder-next:cloud).