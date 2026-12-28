# basic web fuzzer
import requests as rq
import argparse as ap
from string import ascii_letters, punctuation
from urllib.parse import parse_qs
from sys import exit
from time import sleep

parser = ap.ArgumentParser("basic web fuzzer")
parser.add_argument("-u", "--url")
parser.add_argument("-w", "--wordlist")
parser.add_argument("-m", "--method")
parser.add_argument("-H", "--headers")
parser.add_argument("-d", "--data")
parser.add_argument("-fc", "--filter_code")
parser.add_argument("-fs", "--filter_size")
parser.add_argument("-mc", "--match_code")
parser.add_argument("-ms", "--match_size")

args = parser.parse_args()

url = args.url
wordlist = args.wordlist
method = args.method
headers = args.headers
data = args.data
filter_code = args.filter_code.split(",") if args.filter_code else []
filter_size = args.filter_size.split(",") if args.filter_size else []
match_code = args.match_code.split(",") if args.match_code else []
match_size = args.match_size.split(",") if args.match_size else []

def parse_headers(raw):
    headers = {}
    for pair in raw.split(","):
        if ":" in pair:
            key, value = pair.split(":", 1)
            headers[key.strip()] = value.strip()
    return headers

params_correct = bool((url) and (wordlist) and (filter_code or filter_size or match_code or match_size))

if not(params_correct):
    print("[-] invalid parameter usage\n")
    parser.print_help()
    exit()

if method and method not in ["GET", "POST"]:
    print("[-] invalid http method (GET, POST)")
    exit()

get = True if not method or method == "GET" else False

try:
    with open(wordlist, "rb") as wls:
        wl = [word.strip() for word in wls]
except Exception:
    print(f"[-] could not open the specified wordlist properly")
    exit()

do = [True if arg and "SWAP" in arg else False for arg in [url, headers, data]]

print("[*] initalizing web fuzzer...")
for b_word in wl:
    word = b_word.decode()
    t_url = url.replace("SWAP", word) if do[0] else url
    t_headers_raw = headers.replace("SWAP", word) if do[1] else headers
    t_data_raw = data.replace("SWAP", word) if do[2] else data

    if t_headers_raw:
        t_headers = parse_headers(t_headers_raw)
    else:
        t_headers = {}

    if t_data_raw:
        t_data = {
            key: values[0]
            for key, values in parse_qs(t_data_raw).items()
        }
    else:
        t_data = {}

    try:
        if get:
            req = rq.get(t_url, headers=t_headers, data=t_data, timeout=10)
        else:
            req = rq.post(t_url, headers=t_headers, data=t_data, timeout=10)
    except rq.exceptions.RequestException as e:
        print(f"[-] request failed for SWAP -> '{word}' : {e}")
        continue

    code = req.status_code
    size = req.headers.get("Content-Length")
    if ((str(code) in match_code) or (str(size) in match_size)) or ((str(code) not in filter_code) or (str(size) not in filter_size)):
        print(f"[*] status-code {code}, response-size {size} : SWAP -> '{word}'")
            print(f"{code} : SWAP -> {word}")
