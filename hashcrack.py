# very basic hash cracker
import hashlib as hl
import argparse as ap
from sys import exit

parser = ap.ArgumentParser("basic web fuzzer")
parser.add_argument("-H", "--hash")
parser.add_argument("-w", "--wordlist")
parser.add_argument("-f", "--format")
args = parser.parse_args()

hash = args.hash
wordlist = args.wordlist
format = args.format

params_correct = (hash and wordlist and format)

if not params_correct:
    print("[-] invalid parameter usage")
    parser.print_help()
    exit()

hash.strip()
format.strip()

try:
    with open(wordlist, "r") as wl:
        for word in wl:
            word.strip()
            print(f"[*] probing: {word}{" "*10}", end="\r")
            if hl.new(format, word.encode()).hexdigest().strip() == hash:
                print(f"[+] {hash} : {word}")
                exit()
        print("[-] failed to crack hash")
except Exception:
    print("[-] there has been an exception, please check the format and wordlist parameters")
    exit()
