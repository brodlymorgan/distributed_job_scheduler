import httpx
import sys

SCHEDULER_URL = "http://localhost:8000"

def submit_job(command):
    resp = httpx.post(f"{SCHEDULER_URL}/submit", json={"command": command})
    print(resp.json())

if __name__ == "__main__":
    if len(sys.argv) > 1:
        submit_job(" ".join(sys.argv[1:]))
    else:
        print("Usage: python client_submit.py 'echo Hello World'")
