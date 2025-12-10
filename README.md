# YouTube Subscription Autoplay

A simple desktop app that opens YouTube in Chrome and autoplays a video from your subscriptions with a single click.

## Features

- One-click play button to start a subscription video
- Uses your existing Chrome profile (keeps you logged in)
- Clean, simple GUI interface
- Automatically finds and plays the first video in your subscriptions feed

## Prerequisites

- Python 3.8 or higher
- Google Chrome browser installed
- You must be logged into YouTube in Chrome

## Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd Claude
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### GUI Application (Recommended)

Run the app with the play button:

```bash
python app.py
```

Click the red play button to open Chrome and start playing a video from your subscriptions.

### Command Line

You can also run directly from the command line:

```bash
python youtube_autoplay.py
```

## How It Works

1. The app opens Chrome using Selenium WebDriver
2. It uses your existing Chrome profile to maintain your YouTube login
3. Navigates to the YouTube subscriptions feed
4. Automatically clicks the first video to start playback
5. The browser stays open so you can continue watching

## Troubleshooting

### "Could not find subscription videos"

This usually means you're not logged into YouTube. Solutions:
- Make sure Chrome is closed before running the app (can't share profiles)
- Log into YouTube in Chrome first, then try again
- The browser will stay open so you can log in manually

### Chrome profile issues

If you have issues with the Chrome profile:
- Close all Chrome windows before running the app
- The app uses your default Chrome profile by default

### WebDriver issues

If ChromeDriver fails to install:
```bash
pip install --upgrade webdriver-manager
```

## Project Structure

```
.
├── app.py              # GUI application with play button
├── youtube_autoplay.py # Core autoplay functionality
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── CLAUDE.md          # AI assistant guide
```

## License

MIT License
