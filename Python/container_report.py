import subprocess
from datetime import datetime

def run(cmd):
    return subprocess.getoutput(cmd)

def count_lines(text):
    return len([x for x in text.split("\n") if x.strip()])

def main():

    running = run("docker ps")
    all_containers = run("docker ps -a")
    images = run("docker images")

    running_count = count_lines(running) - 1
    total_count = count_lines(all_containers) - 1
    image_count = count_lines(images) - 1

    report = f"""
CONTAINER REPORT
Generated: {datetime.now()}

Running Containers: {running_count}
Total Containers: {total_count}
Images: {image_count}
"""

    print(report)

    with open("container_report.log", "a") as f:
        f.write(report + "\n")

if __name__ == "__main__":
    main()
