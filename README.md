# 🦊 FoxOsint v3.0.1-beta

<p align="center">
  <pre>
  ⠀⠀⠀⠀⠀⠀⠀⠀⢠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⢧⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⣦⡀⠀⠀⠀⠀⠀⠤⠤⣤⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀
  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣦⣄⡀⠀⠀⠀⠀⠈⠙⠻⣶⣤⡀⠀⠀⠀⠀⠀
  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⢿⣶⣤⣄⡀⠀⠀⠀⠀⠈⢻⣿⣷⣄⠀⠀⠀
  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠻⢿⣿⣶⣤⣤⣀⣀⣀⣀⣠⣾⣿⣿⣿⣷⣄
  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣈⣹⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⣿⣿⣿⣷⣄
  ⠀⠀⠀⠀⠀⣀⣠⣤⣤⣤⣤⣤⣄⣀⣤⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⣀⠉⢿⣿⣿⣷
  ⠀⠀⡠⠶⠛⠋⠉⠉⠙⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣄⡀
  ⠀⠀⠀⠀⠀⠀⣠⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣦⣤⣀
  ⠀⠀⣠⣴⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠋⠁⠀⠙⣿⣿⣇⠙⢿⣦⡀⠘⠇⠀⠙⢿⡏⠉⠻⣿⡝⠻⣿⣿⣿⣷
  ⠠⠞⠉⠀⢨⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠀⠀⠀⠀⢹⣿⣿⣆⠀⠙⢿⣄⠈⠀⠈⠃⠀⠘⠇⠀⠘⣿⠙⣿
  ⠠⠁⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⢻⣿⣿⣷⣤⣀⠙⠷⣄⠀⠀⠀⠀⠀⠀⠀⠇
  ⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠻⣿⣿⣦⡀⠈⠛⢶⣤⣀⣀⣀⣀⡀⠀
  ⠀⢀⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⠀⠀⠀⠈⠻⢿⣿⣟⡉⠀⡀⠀⠉⠛⠛⠻⢭⡉⠂
  ⢠⡿⠋⢹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⠀⠀⠉⠛⠿⠯⠤⠀⠀⠀⠈⠂
  ⡜⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣦⣄⠀⠀⠀⠀
  ⠁⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣦⣀⠀
  ⠀⢠⣿⠿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⣄
  ⣾⠁⠈⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢟⢯⣻⢾⢻⣿⣿⣿⣦⡀
  ⠇⠀⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡟⢻⣽⣻⣽⣿⣿⣿⣿⣄
  ⠀⠀⠙⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣏⣽⣿⣿⣿⣿⣿⣿⡄
  ⠀⠀⢻⣿⣿⣯⣿⣿⣿⣯⣿⣻⣿⣿⣿⣿⣿⡻⣿⣿⣿⣿⣿⣿⡇
  ⠀⠀⠘⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠃
  </pre>
</p>

<h3 align="center">Advanced Phone Number OSINT Tool</h3>
<p align="center">
  <b>Developer:</b> <i>@FF3_B | 𝐅𝐎𝐗</i><br>
  <b>Channel:</b> <a href="https://t.me/KMF1231">@KMF1231 | 𝐒𝐀𝐁𝐎𝐂𝐎𝐃𝐄</a><br>
  <b>Channel 2:</b> <a href="https://t.me/Fox01_0">@Fox01_0 | 𓏺َِƒَِ᥆َِꪎَِꫝُِꪖَِᥴُِƙَِ</a>
</p>



## 📖 Table of Contents

1. [Overview](#overview)
2. [Features](#features)
3. [Installation](#installation)
4. [Quick Start](#quick-start)
5. [Usage](#usage)
   - [Command Line Options](#command-line-options)
   - [Interactive Mode](#interactive-mode)
   - [Bulk Processing](#bulk-processing)
6. [Detailed Command Reference](#detailed-command-reference)
7. [Configuration](#configuration)
8. [History & Logging](#history--logging)
9. [External API Integration](#external-api-integration)
10. [Encoding & Hashing](#encoding--hashing)
11. [Spoofing & Generation](#spoofing--generation)
12. [Examples](#examples)
13. [Files & Directories](#files--directories)
14. [Dependencies](#dependencies)
15. [Troubleshooting](#troubleshooting)
16. [Contributing](#contributing)
17. [License](#license)
18. [Credits](#credits)
19. [Roadmap](#roadmap)



## 🧐 Overview

**FoxOsint** is a powerful, multi-function command-line tool for phone number intelligence gathering (OSINT).  
It extracts detailed information about any international phone number, validates it, identifies its carrier, geographic location, timezones, number type, and much more.  
The tool is built with flexibility in mind: it supports JSON/CSV output, file saving, bulk processing, interactive shell, and external API lookups.  

Whether you’re a security researcher, penetration tester, or just curious, FoxOsint provides everything you need right from the terminal.



## ✨ Features

- ✅ **Validation & Possibility Checks** – Verify if a number is valid and possible.
- 📡 **Carrier Detection** – Get the original network operator.
- 🌍 **Geographic Region** – Determine the country/region of the number.
- 🕒 **Timezone Identification** – List all associated timezones.
- 🔢 **Number Formatting** – Convert to E.164, National, or International format.
- 🏷️ **Number Type** – Mobile, Fixed, Toll‑Free, etc.
- 💾 **Export Options** – JSON, CSV, plain text, and save directly to file.
- 🗺️ **Google Maps Launch** – Instantly open the location in your browser.
- 🧪 **Encoding & Hashing** – Base64, Hex, MD5, SHA1, SHA256.
- 🎭 **Number Spoofing** – Change country code while keeping the rest.
- 🎲 **Fake Number Generation** – Produce valid-looking fake numbers.
- 📡 **External API Lookup** – Enrich data using AbstractAPI (key required).
- 📚 **Bulk Processing** – Process entire lists of numbers with multithreading.
- 💬 **Interactive Mode** – An interactive shell for continuous analysis.
- 🔧 **Configurable** – User‑agent, language, proxy, timeout, API key, etc.
- 📝 **History Tracking** – Records every command and number.
- 🪵 **Logging** – Optional file‑based logging for debugging and auditing.
- 🌈 **Colored Output** – Beautiful terminal experience (can be disabled).
- 🧩 **Self‑Test** – Built‑in test to ensure everything works.
- ⚡ **Fast & Lightweight** – Minimal dependencies, rapid execution.


## 💽 Installation

### Prerequisites
- Python **3.6** or higher
- pip (Python package manager)
- Git (optional, for cloning)

### Step 1 – Clone or Download
```bash
git clone https://github.com/yourusername/foxosint.git
cd foxosint
```

Or simply download the foxosint.py script.

Step 2 – Install Dependencies

```bash
pip install -r requirements.txt
```

If you don’t have the requirements.txt file, install manually:

```bash
pip install phonenumbers fake_useragent requests
```

· phonenumbers is mandatory.
· fake_useragent and requests are optional but recommended for full functionality.

Step 3 – Run

```bash
python foxosint.py --help
```


🚀 Quick Start

Get all information about a number:

```bash
python foxosint.py +14155552671 --all
```

Enter interactive mode:

```bash
python foxosint.py -i
```

Set your API key (for advanced lookups):

```bash
python foxosint.py --set-api-key YOUR_ABSTRACT_API_KEY
```

Enable logging:

```bash
python foxosint.py --set-log
```


📚 Usage

```
foxosint.py <number> [options]
```

If no options are given, --all is executed by default.

Command Line Options

🔍 Basic Number Analysis

Flag Description
--validate Check if the number is valid
--possible Check if the number is possible
--carrier Display the carrier name
--region Show geographic region
--timezone List associated timezones
--countrycode, --cc Show country calling code
--national Show national significant number
--international Show international format
--e164 Show E.164 format
--type, --number-type Show number type (MOBILE, FIXED_LINE, etc.)
--all, --info Display all available info (default if no other flag)

📄 Output Formatting

Flag Description
--json Output as JSON
--csv Output as CSV (with header)
--format <fmt> Format number: national, international, e164
--save <filename> Save result to file (format determined by extension: .json, .csv, .txt)

🔐 Encoding & Hashing

Flag Description
--encode-base64 Encode number in Base64
--encode-hex Encode number in hexadecimal
--hash-md5 MD5 hash of the number
--hash-sha1 SHA1 hash
--hash-sha256 SHA256 hash

🕵️‍♂️ Advanced Operations

Flag Description
--spoof <COUNTRY_CODE> Spoof the number with a new country code
--generate-fake Generate a random valid fake number
--map Open Google Maps with the region of the number
--lookup Perform external API lookup (requires --set-api-key)
--bulk <FILE> Process a list of numbers from a file (one per line)
--interactive, -i Launch interactive shell

⚙️ Configuration

Flag Description
--set-api-key <KEY> Save AbstractAPI key
--set-language <lang> Set output language (en, ar, fr)
--set-proxy <PROXY> Set HTTP/HTTPS proxy
--set-timeout <SEC> Set request timeout in seconds
--set-log Enable file logging
--no-log Disable file logging
--config Print current configuration
--user-agent <UA> Set a custom User‑Agent string
--random-agent Print a random User‑Agent (requires fake_useragent)

ℹ️ Other

Flag Description
--history Print command history
--clear-history Delete the history file
--version, -v Show version
--help, -h Display this help message
--about About this tool
--credits Show credits
--license Show license information
--update-check Mock update check
--self-test Run a self‑test
--verbose Enable verbose output (execution time)
--quiet Suppress extra messages
--no-color Disable terminal colors


💬 Interactive Mode

Run python foxosint.py -i to drop into an interactive shell:

```
foxosint> +14155552671 all
foxosint> +12025550123 carrier
foxosint> +33123456789 json
foxosint> exit
```

The prompt accepts <number> <command> pairs. All single‑number commands are available.


📦 Bulk Processing

Create a file numbers.txt:

```
+14155552671
+12025550123
+33123456789
+491234567890
```

Run bulk analysis:

```bash
python foxosint.py --bulk numbers.txt --all
```

You can combine bulk with any command flag (e.g., --validate, --carrier, --json).
Numbers are processed in parallel using multithreading for maximum speed.


🔎 Detailed Command Reference

Every command extracts data from a phonenumbers.PhoneNumber object using Google’s libphonenumber library.
Here is what each data point means:

· valid: Strict validation according to the number’s length and prefix rules.
· possible: Quick check based on length only (less strict).
· carrier: The original operator that issued the number (if known).
· region: Human‑readable location (e.g., “California, United States”).
· timezone: List of IANA timezones (e.g., America/Los_Angeles).
· country_code: Numeric country calling code (e.g., 1 for US).
· national / international / e164: Different formatting styles.
· type: Enum like MOBILE, FIXED_LINE, TOLL_FREE, etc.

The --all flag prints all of it in a pretty JSON dictionary.


🧩 Configuration

Configuration is stored in ~/.foxosint_config.json and can be edited manually or via flags.
Default structure:

```json
{
  "language": "en",
  "output_format": "text",
  "default_timeout": 10,
  "proxy": null,
  "api_key": null,
  "user_agent": "FoxOsint/3.0"
}
```

· language: Changes the language of carrier/region descriptions (en, ar, fr).
· proxy: Must be a full URL like http://user:pass@host:port.
· api_key: Used for --lookup and external API calls.
· user_agent: Override the User‑Agent header for requests.
· verbose / quiet: Not persistent – passed as flags when running.

Use --config to view your current settings.


📜 History & Logging

· History: Each command is saved to ~/.foxosint_history.
    View with --history, delete with --clear-history.
· Logging: Enabled via --set-log. All debug/error/events go to ~/.foxosint.log.
    Disable with --no-log.

Logging is useful for auditing or debugging batch operations.


🌐 External API Integration

FoxOsint supports enrichment through AbstractAPI’s Phone Validation service.

1. Get a free API key from AbstractAPI.
2. Save it: python foxosint.py --set-api-key YOUR_KEY.
3. Use: python foxosint.py +14155552671 --lookup.

The API returns extra details like line type, risk score, carrier (more accurate), and more.

Note: Requires the requests library.


🔐 Encoding & Hashing

For privacy or obfuscation, you can hash/encode the raw number string:

· Base64: --encode-base64 → reversible.
· Hex: --encode-hex → number → hexadecimal bytes.
· MD5: --hash-md5 → 128‑bit hash.
· SHA1: --hash-sha1 → 160‑bit hash.
· SHA256: --hash-sha256 → 256‑bit hash.

These operate on the literal input string (including the + sign), so they are useful for pseudonymization.


🎭 Spoofing & Generation

· --spoof <CC>: Takes the national part of the parsed number and applies a new country code.
    Example: python foxosint.py +14155552671 --spoof GB will output +44155552671 (if valid).
· --generate-fake: Randomly picks a country and its mobile example number, prints it in E.164 format.


💡 Examples

1. Get all info about a known number

```bash
python foxosint.py +12025550123 --all
```

2. Check if a number is valid and possible

```bash
python foxosint.py +9999999999 --validate --possible
```

3. Save output as CSV

```bash
python foxosint.py +491234567890 --csv > my_number.csv
```

4. Save directly to a JSON file

```bash
python foxosint.py +33123456789 --save result.json
```

5. Open the region in Google Maps

```bash
python foxosint.py +14155552671 --map
```

6. Encode and hash a number

```bash
python foxosint.py +12025550123 --encode-base64
python foxosint.py +12025550123 --hash-sha256
```

7. Bulk validate a list of numbers

```bash
echo "+1234567890" > list.txt
echo "+9876543210" >> list.txt
python foxosint.py --bulk list.txt --validate
```

8. Interactive mode with several queries

```bash
python foxosint.py -i
foxosint> +14155552671 carrier
foxosint> +12025550123 timezone
foxosint> +33123456789 json
foxosint> exit
```

9. Set French language and check region

```bash
python foxosint.py --set-language fr
python foxosint.py +33612345678 --region
```

10. Use a proxy for API lookups

```bash
python foxosint.py --set-proxy http://127.0.0.1:8080
python foxosint.py +14155552671 --lookup
```


📁 Files & Directories

File / Path Purpose
foxosint.py Main script
~/.foxosint_config.json Persistent configuration
~/.foxosint_history Command history log
~/.foxosint.log Debug logging (if enabled)

All files are stored in the user’s home directory.


📦 Dependencies

Core

· phonenumbers – Google’s phone number parsing/validation library.

Optional (but highly recommended)

· fake_useragent – Random User‑Agent generation for API requests.
· requests – HTTP library for external API lookup.

Install all with:

```bash
pip install phonenumbers fake_useragent requests
```

The tool gracefully degrades if optional libraries are missing: it will use a fallback User‑Agent and skip API calls.


🛠️ Troubleshooting

Problem Solution
Invalid phone number format Ensure number starts with + and country code (e.g., +14155552671).
requests library not installed Run pip install requests to enable external lookups.
fake_useragent not installed Install it to get random User‑Agents, or ignore; a fallback is used.
No API key set Use --set-api-key before using --lookup.
File not found in bulk mode Check the path and ensure the file exists.
History not saving Check write permissions to your home directory.
Colors not appearing Pass --no-color to disable them, or ensure your terminal supports ANSI.


🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.
Make sure to update tests as appropriate.

📄 License

This project is licensed under the MIT License – see the --license flag for details.


🧑‍💻 Credits

· Developer: FF3_B | 𝐅𝐎𝐗
· Channels:
  · @KMF1231 – 𝐒𝐀𝐁𝐎𝐂𝐎𝐃𝐄
  · @Fox01_0 – 𓏺َِƒَِ᥆َِꪎَِꫝُِꪖَِᥴُِƙَِ
· Library Powering the Core: Google’s libphonenumber
· Special Thanks: The open‑source community for argparse, logging, and Python.


🛤️ Roadmap

· Web interface (Flask/FastAPI)
· More external APIs (NumVerify, Twilio, etc.)
· Docker support
· SQLite storage for history
· Automated daily OSINT reports via cron
· Graphical map preview (instead of opening browser)
· Plugin system for custom modules


<p align="center">
  <sub>Built with ❤️ by Fox Security Labs</sub>
</p>