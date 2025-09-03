
# Internet Speed Complaint Bot

A Python automation script that measures your internet speed using [Speedtest.net](https://www.speedtest.net/) and tweets your internet provider if the speed is below your promised plan.

## Features
- Measures download and upload speed.
- Logs in to Twitter (X.com) automatically.
- Posts a tweet to complain about slow internet speeds.
- Uses Selenium for browser automation.

## Requirements
- Python 3.7+
- Google Chrome
- ChromeDriver compatible with your Chrome version
- Selenium

## Installation
1. Clone this repository:
```bash
git clone https://github.com/yourusername/internet-speed-bot.git
```
2. Install dependencies:
```bash
pip install selenium
```
3. Make sure ChromeDriver is in your PATH or in the project folder.

## Usage
1. Open the script `internet_speed_bot.py`.
2. Replace your Twitter credentials and desired speed plan in the script.
3. Run the script:
```bash
python internet_speed_bot.py
```
4. Follow any CAPTCHA prompts if needed.

## Disclaimer
Use this script responsibly. Automating social media accounts may violate their terms of service.
