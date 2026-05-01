import os
import sys
import time
import random
import base64
import hashlib
import webbrowser
import json
import csv
import threading
import logging
import argparse
from datetime import datetime
from functools import wraps

import phonenumbers
from phonenumbers import geocoder, carrier, timezone, PhoneNumberFormat, PhoneNumberType

try:
    from fake_useragent import UserAgent
    FAKE_UA_AVAILABLE = True
except ImportError:
    FAKE_UA_AVAILABLE = False

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False
Z = '\033[1;31m' #احمر
X = '\033[1;33m' #اصفر
Z1 = '\033[2;31m' #احمر ثاني
F = '\033[2;32m' #اخضر
A = '\033[2;34m'#ازرق
C = '\033[2;35m' #وردي
B = '\033[2;36m'#سمائي
Y = '\033[1;34m' #ازرق فاتح
os.system("clear")
Ll=f"""{Z}
⠀⠀⠀⠀⠀⠀⠀⠀⢠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢧⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠤⠤⣤⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣦⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠻⣶⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⢿⣶⣤⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢻⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠻⢿⣿⣶⣤⣤⣀⣀⣀⣀⣠⣾⣿⣿⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣈⣹⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⣿⣿⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣀⣠⣤⣤⣤⣤⣤⣄⣀⣤⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⣀⠉⢿⣿⣿⣷⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⡠⠶⠛⠋⠉⠉⠙⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣄⡀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣦⣤⣀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣀⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡍⠛⠿⣿⡛⢿⣿⣿⣿⣿⣿⣿⣿⣿⣍⡳⣦⡀
⠀⠀⠀⣠⣴⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠋⠁⠀⠙⣿⣿⣇⠙⢿⣦⡀⠘⠇⠀⠙⢿⡏⠉⠻⣿⡝⠻⣿⣿⣿⣷
⠀⢠⠞⠉⠀⢨⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠀⠀⠀⠀⠀⢹⣿⣿⣆⠀⠙⢿⣄⠈⠀⠀⠈⠃⠀⠀⠘⠇⠀⠘⣿⠙⣿
⠠⠁⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⢻⣿⣿⣷⣤⣀⠙⠷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠇
⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠻⣿⣿⣦⡀⠀⠀⠈⠛⢶⣤⣀⣀⣀⣀⡀⠀⠀⠀⠀
⠀⠀⠀⢀⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⢿⣿⣟⡉⠀⡀⠀⠀⠉⠛⠛⠻⢭⡉⠂⠀⠀
⠀⠀⢠⡿⠋⢹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠿⠯⠤⠀⠀⠀⠀⠀⠀⠀⠈⠂⠀⠀
⠀⠀⡜⠀⠀⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣦⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠁⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣦⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢠⣿⠿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣾⠁⠀⠈⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢟⢯⣻⢾⢻⣿⣿⣿⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠇⠀⠀⠀⠀⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡟⢻⣽⣻⣽⣿⣿⣿⣿⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣏⣽⣿⣿⣿⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⣿⣿⣯⣿⣿⣿⣯⣿⣻⣿⣿⣿⣿⣿⡻⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠃

Dev  :  @FF3_B  |  𝐅𝐎𝐗 

★͜─ׂ─ׅ─ׅ͡─ׅ─ׅ͡─ׂ─ׅ─͜☆

Channel  :  @KMF1231  |  𝐒𝐀𝐁𝐎𝐂𝐎𝐃𝐄

★͜─ׂ─ׅ─ׅ͡─ׅ─ׅ͡─ׂ─ׅ─͜☆

Channel 2  :  @Fox01_0  |  𓏺َِƒَِ᥆َِꪎَِꫝُِꪖَِᥴُِƙَِ
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
"""
print (Ll)
HISTORY_FILE = os.path.expanduser("~/.foxosint_history")
CONFIG_FILE = os.path.expanduser("~/.foxosint_config.json")
LOG_FILE = os.path.expanduser("~/.foxosint.log")

DEFAULT_CONFIG = {
    "language": "en",
    "output_format": "text",
    "default_timeout": 10,
    "proxy": None,
    "api_key": None,
    "user_agent": "FoxOsint/3.0"
}

def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                return {**DEFAULT_CONFIG, **json.load(f)}
        except Exception:
            return DEFAULT_CONFIG.copy()
    return DEFAULT_CONFIG.copy()

def save_config(config):
    try:
        with open(CONFIG_FILE, "w") as f:
            json.dump(config, f, indent=2)
    except Exception:
        pass

config = load_config()

def setup_logging():
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.DEBUG,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filemode="a"
    )

if config.get("log_enabled"):
    setup_logging()

def log_event(level, message):
    if config.get("log_enabled"):
        if level == "info":
            logging.info(message)
        elif level == "error":
            logging.error(message)
        else:
            logging.debug(message)

def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        if config.get("verbose"):
            print(f"Execution time: {end - start:.4f}s")
        return result
    return wrapper

def save_history(number, command):
    try:
        with open(HISTORY_FILE, "a") as f:
            f.write(f"{datetime.now().isoformat()} | {number} | {command}\n")
    except Exception:
        pass

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    entries = []
    try:
        with open(HISTORY_FILE, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    entries.append(line)
    except Exception:
        pass
    return entries

def clear_history_file():
    try:
        if os.path.exists(HISTORY_FILE):
            os.remove(HISTORY_FILE)
        print("History cleared")
    except Exception as e:
        print(f"Error clearing history: {e}")

def get_random_user_agent():
    if FAKE_UA_AVAILABLE:
        try:
            ua = UserAgent()
            return ua.random
        except Exception:
            pass
    return "FoxOsint/3.0"

def phone_to_json(parsed):
    return {
        "valid": phonenumbers.is_valid_number(parsed),
        "possible": phonenumbers.is_possible_number(parsed),
        "e164": phonenumbers.format_number(parsed, PhoneNumberFormat.E164),
        "national": phonenumbers.format_number(parsed, PhoneNumberFormat.NATIONAL),
        "international": phonenumbers.format_number(parsed, PhoneNumberFormat.INTERNATIONAL),
        "country_code": parsed.country_code,
        "region": geocoder.description_for_number(parsed, config["language"]),
        "carrier": carrier.name_for_number(parsed, config["language"]),
        "timezones": list(timezone.time_zones_for_number(parsed)),
        "number_type": str(phonenumbers.number_type(parsed))
    }

def parse_number(number_str):
    try:
        parsed = phonenumbers.parse(number_str, None)
        return parsed
    except phonenumbers.NumberParseException:
        return None

@timed
def cmd_validate(parsed):
    valid = phonenumbers.is_valid_number(parsed)
    print(str(valid).lower())
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "validate")

@timed
def cmd_possible(parsed):
    possible = phonenumbers.is_possible_number(parsed)
    print(str(possible).lower())
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "possible")

@timed
def cmd_carrier(parsed):
    name = carrier.name_for_number(parsed, config["language"])
    print(name if name else "Unknown")
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "carrier")

@timed
def cmd_region(parsed):
    desc = geocoder.description_for_number(parsed, config["language"])
    print(desc)
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "region")

@timed
def cmd_timezone(parsed):
    zones = timezone.time_zones_for_number(parsed)
    print(", ".join(zones) if zones else "No timezone")
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "timezone")

@timed
def cmd_country_code(parsed):
    print(parsed.country_code)
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "country_code")

@timed
def cmd_national(parsed):
    print(phonenumbers.format_number(parsed, PhoneNumberFormat.NATIONAL))
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "national")

@timed
def cmd_international(parsed):
    print(phonenumbers.format_number(parsed, PhoneNumberFormat.INTERNATIONAL))
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "international")

@timed
def cmd_e164(parsed):
    print(phonenumbers.format_number(parsed, PhoneNumberFormat.E164))
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "e164")

@timed
def cmd_type(parsed):
    t = phonenumbers.number_type(parsed)
    print(str(t))
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "type")

@timed
def cmd_all_info(parsed):
    data = phone_to_json(parsed)
    print(json.dumps(data, indent=2))
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "all")

@timed
def cmd_format(parsed, fmt):
    if fmt == "national":
        print(phonenumbers.format_number(parsed, PhoneNumberFormat.NATIONAL))
    elif fmt == "international":
        print(phonenumbers.format_number(parsed, PhoneNumberFormat.INTERNATIONAL))
    elif fmt == "e164":
        print(phonenumbers.format_number(parsed, PhoneNumberFormat.E164))
    else:
        print("Invalid format")
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), f"format_{fmt}")

@timed
def cmd_json_output(parsed):
    print(json.dumps(phone_to_json(parsed)))
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "json")

@timed
def cmd_csv_output(parsed):
    data = phone_to_json(parsed)
    keys = data.keys()
    writer = csv.DictWriter(sys.stdout, fieldnames=keys)
    writer.writeheader()
    writer.writerow(data)
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "csv")

@timed
def cmd_save_to_file(parsed, filename):
    data = phone_to_json(parsed)
    ext = os.path.splitext(filename)[1].lower()
    try:
        if ext == ".json":
            with open(filename, "w") as f:
                json.dump(data, f, indent=2)
        elif ext == ".csv":
            with open(filename, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=data.keys())
                writer.writeheader()
                writer.writerow(data)
        else:
            with open(filename, "w") as f:
                json.dump(data, f, indent=2)
        print(f"Saved to {filename}")
    except Exception as e:
        print(f"Error saving file: {e}")
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), f"save_{filename}")

@timed
def cmd_encode_base64(number_str):
    encoded = base64.b64encode(number_str.encode()).decode()
    print(encoded)
    save_history(number_str, "encode_base64")

@timed
def cmd_encode_hex(number_str):
    encoded = number_str.encode().hex()
    print(encoded)
    save_history(number_str, "encode_hex")

@timed
def cmd_hash_md5(number_str):
    h = hashlib.md5(number_str.encode()).hexdigest()
    print(h)
    save_history(number_str, "hash_md5")

@timed
def cmd_hash_sha1(number_str):
    h = hashlib.sha1(number_str.encode()).hexdigest()
    print(h)
    save_history(number_str, "hash_sha1")

@timed
def cmd_hash_sha256(number_str):
    h = hashlib.sha256(number_str.encode()).hexdigest()
    print(h)
    save_history(number_str, "hash_sha256")

@timed
def cmd_generate_fake():
    from phonenumbers import PhoneNumber, PhoneNumberType
    possible_countries = ["US", "GB", "DE", "FR", "JP", "BR", "IN", "NG"]
    country = random.choice(possible_countries)
    example = phonenumbers.example_number_for_type(country, PhoneNumberType.MOBILE)
    if example:
        print(phonenumbers.format_number(example, PhoneNumberFormat.E164))
    else:
        print("+1234567890")
    save_history("fake_generated", "generate_fake")

@timed
def cmd_spoof_country(parsed, new_country_code):
    try:
        new_parsed = phonenumbers.parse(
            phonenumbers.format_number(parsed, PhoneNumberFormat.NATIONAL),
            new_country_code
        )
        spoofed = phonenumbers.format_number(new_parsed, PhoneNumberFormat.E164)
        print(spoofed)
    except Exception as e:
        print(f"Spoof error: {e}")
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), f"spoof_{new_country_code}")

@timed
def cmd_map(parsed):
    region = geocoder.description_for_number(parsed, "en")
    if region:
        url = f"https://www.google.com/maps/place/{region.replace(' ', '+')}"
        webbrowser.open(url)
        print(f"Opening map for {region}")
    else:
        print("No region to map")
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "map")

@timed
def cmd_lookup_api(parsed):
    api_key = config.get("api_key")
    if not api_key:
        print("No API key set. Use --set-api-key")
        return
    if not REQUESTS_AVAILABLE:
        print("requests library not installed")
        return
    headers = {"User-Agent": get_random_user_agent()}
    url = f"https://phonevalidation.abstractapi.com/v1/?api_key={api_key}&phone={phonenumbers.format_number(parsed, PhoneNumberFormat.E164)}"
    try:
        resp = requests.get(url, headers=headers, timeout=config["default_timeout"])
        data = resp.json()
        print(json.dumps(data, indent=2))
    except Exception as e:
        print(f"API request failed: {e}")
    save_history(phonenumbers.format_number(parsed, PhoneNumberFormat.E164), "lookup_api")

@timed
def cmd_bulk(file_path, command):
    if not os.path.exists(file_path):
        print("File not found")
        return
    with open(file_path, "r") as f:
        numbers = [line.strip() for line in f if line.strip()]
    def process(num):
        p = parse_number(num)
        if p:
            print(f"--- {num} ---")
            command(p)
    threads = []
    for num in numbers:
        t = threading.Thread(target=process, args=(num,))
        t.start()
        threads.append(t)
    for t in threads:
        t.join()
    save_history("bulk", f"bulk_{command.__name__}")

@timed
def cmd_interactive():
    print("FoxOsint Interactive Mode. Type 'exit' to quit.")
    while True:
        try:
            cmd_line = input("foxosint> ").strip()
            if not cmd_line:
                continue
            if cmd_line.lower() == "exit":
                break
            parts = cmd_line.split()
            if len(parts) < 2:
                print("Usage: <number> <command>")
                continue
            number_str = parts[0]
            command = parts[1]
            parsed = parse_number(number_str)
            if not parsed:
                print("Invalid number")
                continue
            handle_command(parsed, command, parts[2:] if len(parts) > 2 else [])
            save_history(number_str, command)
        except KeyboardInterrupt:
            print("\nExiting interactive mode.")
            break

def handle_command(parsed, command, args):
    cmd_map = {
        "validate": cmd_validate,
        "possible": cmd_possible,
        "carrier": cmd_carrier,
        "region": cmd_region,
        "timezone": cmd_timezone,
        "countrycode": cmd_country_code,
        "national": cmd_national,
        "international": cmd_international,
        "e164": cmd_e164,
        "type": cmd_type,
        "all": cmd_all_info,
        "json": cmd_json_output,
        "csv": cmd_csv_output,
        "map": cmd_map,
        "lookup": cmd_lookup_api,
    }
    if command in cmd_map:
        if command == "format" and args:
            cmd_format(parsed, args[0])
        elif command == "save" and args:
            cmd_save_to_file(parsed, args[0])
        elif command == "spoof" and args:
            cmd_spoof_country(parsed, args[0])
        else:
            cmd_map[command](parsed)
    else:
        print("Unknown command")

def main():
    parser = argparse.ArgumentParser(
        description="FoxOsint - Phone OSINT Tool",
        add_help=False,
        usage="foxosint.py <number> [options]"
    )
    parser.add_argument("number", nargs="?", help="Phone number in international format")

    group_actions = parser.add_argument_group("Actions")
    group_actions.add_argument("--validate", action="store_true", help="Check if number is valid")
    group_actions.add_argument("--possible", action="store_true", help="Check if number is possible")
    group_actions.add_argument("--carrier", action="store_true", help="Show carrier name")
    group_actions.add_argument("--region", action="store_true", help="Show geographic region")
    group_actions.add_argument("--timezone", action="store_true", help="Show time zones")
    group_actions.add_argument("--countrycode", "--cc", action="store_true", help="Show country code")
    group_actions.add_argument("--national", action="store_true", help="Show national format")
    group_actions.add_argument("--international", action="store_true", help="Show international format")
    group_actions.add_argument("--e164", action="store_true", help="Show E164 format")
    group_actions.add_argument("--type", "--number-type", action="store_true", help="Show number type")
    group_actions.add_argument("--all", "--info", action="store_true", help="Show all available info")
    group_actions.add_argument("--json", action="store_true", help="Output as JSON")
    group_actions.add_argument("--csv", action="store_true", help="Output as CSV")
    group_actions.add_argument("--format", choices=["national","international","e164"], help="Format number")
    group_actions.add_argument("--save", metavar="FILENAME", help="Save info to file (json/csv/txt)")
    group_actions.add_argument("--encode-base64", dest="encode_base64", action="store_true", help="Encode number to base64")
    group_actions.add_argument("--encode-hex", dest="encode_hex", action="store_true", help="Encode number to hex")
    group_actions.add_argument("--hash-md5", dest="hash_md5", action="store_true", help="MD5 hash")
    group_actions.add_argument("--hash-sha1", dest="hash_sha1", action="store_true", help="SHA1 hash")
    group_actions.add_argument("--hash-sha256", dest="hash_sha256", action="store_true", help="SHA256 hash")
    group_actions.add_argument("--generate-fake", dest="generate_fake", action="store_true", help="Generate a fake valid number")
    group_actions.add_argument("--spoof", metavar="COUNTRY_CODE", help="Spoof number with new country code")
    group_actions.add_argument("--map", action="store_true", help="Open Google Maps for region")
    group_actions.add_argument("--lookup", action="store_true", help="Lookup with external API (needs key)")
    group_actions.add_argument("--bulk", metavar="FILE", help="Process numbers from file")
    group_actions.add_argument("--interactive", "-i", action="store_true", help="Interactive mode")

    group_config = parser.add_argument_group("Configuration")
    group_config.add_argument("--set-api-key", metavar="KEY", help="Set API key for external lookup")
    group_config.add_argument("--set-language", choices=["en","ar","fr"], help="Set language for descriptions")
    group_config.add_argument("--set-proxy", metavar="PROXY", help="Set proxy")
    group_config.add_argument("--set-timeout", type=int, help="Set request timeout")
    group_config.add_argument("--set-log", action="store_true", help="Enable logging to file")
    group_config.add_argument("--no-log", action="store_true", help="Disable logging")
    group_config.add_argument("--config", action="store_true", help="Show current config")

    group_other = parser.add_argument_group("Other")
    group_other.add_argument("--history", action="store_true", help="Show command history")
    group_other.add_argument("--clear-history", action="store_true", help="Clear history")
    group_other.add_argument("--version", "-v", action="store_true", help="Show version")
    group_other.add_argument("--help", "-h", action="store_true", help="Show help")
    group_other.add_argument("--verbose", action="store_true", help="Verbose output")
    group_other.add_argument("--quiet", action="store_true", help="Suppress extra messages")
    group_other.add_argument("--no-color", action="store_true", help="Disable colors (default plain)")
    group_other.add_argument("--about", action="store_true", help="About this tool")
    group_other.add_argument("--credits", action="store_true", help="Show credits")
    group_other.add_argument("--license", action="store_true", help="Show license")
    group_other.add_argument("--update-check", action="store_true", help="Check for updates (mock)")
    group_other.add_argument("--self-test", action="store_true", help="Run self-test")
    group_other.add_argument("--random-agent", action="store_true", help="Print random user agent")
    group_other.add_argument("--user-agent", metavar="UA", help="Set custom user agent")

    args = parser.parse_args()

    if args.version:
        print("FoxOsint 3.0.1-beta")
        return
    if args.help:
        parser.print_help()
        return
    if args.about:
        print("FoxOsint - Advanced Phone Number OSINT Tool")
        return
    if args.credits:
        print("Developed by Fox Security Labs")
        return
    if args.license:
        print("MIT License")
        return
    if args.update_check:
        print("Update check: You are running the latest version (mock).")
        return
    if args.self_test:
        test_num = "+14155552671"
        parsed = parse_number(test_num)
        if parsed and phonenumbers.is_valid_number(parsed):
            print("Self-test passed: valid number recognized.")
        else:
            print("Self-test failed.")
        return
    if args.random_agent:
        print(get_random_user_agent())
        return
    if args.user_agent:
        config["user_agent"] = args.user_agent
        save_config(config)
        print(f"User-Agent set to: {args.user_agent}")
        return
    if args.set_api_key:
        config["api_key"] = args.set_api_key
        save_config(config)
        print("API key saved.")
        return
    if args.set_language:
        config["language"] = args.set_language
        save_config(config)
        print(f"Language set to {args.set_language}")
        return
    if args.set_proxy:
        config["proxy"] = args.set_proxy
        save_config(config)
        print(f"Proxy set to {args.set_proxy}")
        return
    if args.set_timeout:
        config["default_timeout"] = args.set_timeout
        save_config(config)
        print(f"Timeout set to {args.set_timeout}s")
        return
    if args.set_log:
        config["log_enabled"] = True
        save_config(config)
        setup_logging()
        print("Logging enabled.")
        return
    if args.no_log:
        config["log_enabled"] = False
        save_config(config)
        print("Logging disabled.")
        return
    if args.config:
        print(json.dumps(config, indent=2))
        return
    if args.history:
        entries = load_history()
        if entries:
            for e in entries:
                print(e)
        else:
            print("No history")
        return
    if args.clear_history:
        clear_history_file()
        return
    if args.verbose:
        config["verbose"] = True
    if args.quiet:
        config["quiet"] = True

    if args.generate_fake:
        cmd_generate_fake()
        return

    if args.interactive:
        cmd_interactive()
        return

    if args.bulk:
        if not args.number and not args.all:
            print("Bulk mode needs a command flag (e.g., --all)")
            return
        chosen_cmd = None
        for cmd_name in ["validate","possible","carrier","region","timezone","countrycode","national","international","e164","type","all","json","csv"]:
            if getattr(args, cmd_name, False):
                chosen_cmd = globals()[f"cmd_{cmd_name}"]
                break
        if chosen_cmd:
            cmd_bulk(args.bulk, chosen_cmd)
        else:
            print("Specify a command for bulk processing")
        return

    if not args.number:
        print("Error: Phone number required. Use --help for usage.")
        sys.exit(1)

    parsed = parse_number(args.number)
    if not parsed:
        print("Invalid phone number format")
        sys.exit(1)

    command_executed = False
    if args.validate:
        cmd_validate(parsed); command_executed = True
    if args.possible:
        cmd_possible(parsed); command_executed = True
    if args.carrier:
        cmd_carrier(parsed); command_executed = True
    if args.region:
        cmd_region(parsed); command_executed = True
    if args.timezone:
        cmd_timezone(parsed); command_executed = True
    if args.countrycode:
        cmd_country_code(parsed); command_executed = True
    if args.national:
        cmd_national(parsed); command_executed = True
    if args.international:
        cmd_international(parsed); command_executed = True
    if args.e164:
        cmd_e164(parsed); command_executed = True
    if args.type:
        cmd_type(parsed); command_executed = True
    if args.all:
        cmd_all_info(parsed); command_executed = True
    if args.json:
        cmd_json_output(parsed); command_executed = True
    if args.csv:
        cmd_csv_output(parsed); command_executed = True
    if args.format:
        cmd_format(parsed, args.format); command_executed = True
    if args.save:
        cmd_save_to_file(parsed, args.save); command_executed = True
    if args.encode_base64:
        cmd_encode_base64(args.number); command_executed = True
    if args.encode_hex:
        cmd_encode_hex(args.number); command_executed = True
    if args.hash_md5:
        cmd_hash_md5(args.number); command_executed = True
    if args.hash_sha1:
        cmd_hash_sha1(args.number); command_executed = True
    if args.hash_sha256:
        cmd_hash_sha256(args.number); command_executed = True
    if args.spoof:
        cmd_spoof_country(parsed, args.spoof); command_executed = True
    if args.map:
        cmd_map(parsed); command_executed = True
    if args.lookup:
        cmd_lookup_api(parsed); command_executed = True

    if not command_executed:
        cmd_all_info(parsed)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted by user")
        sys.exit(0)