import subprocess
from datetime import datetime

LOG_FILE = "cleanup.log"

def run(cmd):
    return subprocess.getoutput(cmd)

def log(msg):
    with open(LOG_FILE, "a") as f:
        f.write("\n" + "="*50 + "\n")
        f.write(str(datetime.now()) + "\n")
        f.write(msg + "\n")

def main():

    print("Starting cleanup...")

    images_before = run("docker images")

    prune = run("docker image prune -f")

    images_after = run("docker images")

    report = f"""
CLEANUP REPORT

BEFORE:
{images_before}

PRUNE RESULT:
{prune}

AFTER:
{images_after}
"""

    print(report)
    log(report)

if __name__ == "__main__":
    main()
