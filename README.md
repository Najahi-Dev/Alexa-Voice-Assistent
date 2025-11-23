# Alexa-like Assistant (Python)

This repository contains a small Alexa-like assistant script `app.py` that listens for simple voice commands (when voice dependencies are installed) or accepts typed commands as a fallback.

**Project:**

- **File:** `app.py` — Main assistant script
- **Dependencies:** listed in `requirements.txt`

**Requirements**

- Python 3.8+ (3.10 recommended)
- Optional packages for voice features: `SpeechRecognition`, `pyttsx3`, `pywhatkit`, `wikipedia`, `pyjokes`
- For microphone input on Windows, `PyAudio` is usually required (may need a prebuilt wheel).

**Installation (Windows PowerShell)**

1. Create and activate a virtual environment (recommended):

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies (optional — text input fallback works without these):

```
python -m pip install -r .\requirements.txt
```

Note: Installing `PyAudio` on Windows often requires a prebuilt wheel from trusted sources or Visual C++ build tools.

**Run the assistant**

```
python .\app.py
```

Behavior:

- If voice packages and a working microphone are available, say the wake-word `alexa` followed by a command.
- If voice support is not available, you will be prompted to type commands.
- Supported commands (examples): `play Shape of You`, `what time is it`, `who is Ada Lovelace`, `tell me a joke`, `are you single`.

To exit, type `exit` or press `Ctrl+C`.

**Files**

- `app.py` — assistant script
- `requirements.txt` — dependency hints

**Notes & Troubleshooting**

- The script prints missing dependency names and an install hint if packages are absent, but will continue to run in text-input mode.
- If you want voice input to work reliably on Windows, install `PyAudio` suitable for your Python version. If installation fails, use typed commands instead.

If you want, I can add a small example script demonstrating typed-only usage or help create a script to install prebuilt `PyAudio` wheels for Windows.
