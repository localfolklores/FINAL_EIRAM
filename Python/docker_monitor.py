import subprocess
from datetime import datetime

LOG_FILE = "docker_monitor.log"

def run(cmd):
    result = subprocess.getoutput(cmd)
    return result

def log(data):
    with open(LOG_FILE, "a") as f:
        f.write("\n" + "="*50 + "\n")
        f.write(str(datetime.now()) + "\n")
        f.write(data + "\n")

def main():
    print("Running Docker Monitor...")

    containers = run("docker ps")
    images = run("docker images")

    output = f"""
DOCKER MONITOR REPORT

--- CONTAINERS ---
{containers}

--- IMAGES ---
{images}
"""

    print(output)
    log(output)

if __name__ == "__main__":
    main()
