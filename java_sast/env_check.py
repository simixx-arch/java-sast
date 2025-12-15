import shutil
import sys

def check_environment():
    if not shutil.which("java"):
        print("[!] Java not found in PATH")
        sys.exit(1)

    print("[+] Java detected")
