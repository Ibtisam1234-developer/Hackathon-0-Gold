import os
import subprocess
import time
import json
import signal
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from error_handler import ErrorHandler
from circuit_breaker import CircuitBreaker

error_handler = ErrorHandler()

# Simplified Orchestrator for Gold Tier
VAULT_ROOT = "."
# Change PID location to a directory that exists on Windows within the project
PID_DIR = os.path.join(VAULT_ROOT, "tmp_pids")
os.makedirs(PID_DIR, exist_ok=True)

PROCESSES = {
    "gmail_watcher": ["python", "gmail_watcher.py"],
    "filesystem_watcher": ["python", "filesystem_watcher.py"],
    "whatsapp_webhook": ["uvicorn", "whatsapp_webhook:app", "--port", "8000"],
    "linkedin_poster": ["python", "linkedin_poster.py"]
}
PIDS = {}

def start_processes():
    for name, cmd in PROCESSES.items():
        try:
            p = subprocess.Popen(cmd)
            PIDS[name] = p.pid
            # Use project-relative path for PIDs instead of /tmp/
            pid_file = os.path.join(PID_DIR, f"{name}.pid")
            with open(pid_file, "w") as f:
                f.write(str(p.pid))
            print(f"Started {name} (PID: {p.pid})")
        except Exception as e:
            print(f"Failed to start {name}: {e}")

def stop_processes(signum, frame):
    print("Shutting down processes...")
    for name, pid in PIDS.items():
        try:
            os.kill(pid, signal.SIGTERM)
        except:
            pass
    exit(0)

# Folder Watcher to trigger reasoning loop
class OrchestratorHandler(FileSystemEventHandler):
    def on_created(self, event):
        print(f"DEBUG: Watcher event detected: {event.src_path}")
        if "Needs_Action" in event.src_path:
            print(f"New task detected: {event.src_path}")
            subprocess.run(["python", "Vault/reasoning_loop.py"])
        elif "Approved" in event.src_path:
            filename = os.path.basename(event.src_path)
            print(f"New approved file detected: {filename}")
            if filename.startswith("LINKEDIN_"):
                result = subprocess.run(["python", os.path.join(VAULT_ROOT, "linkedin_poster.py"), "--process-approved"], capture_output=True, text=True)
                print(f"LinkedIn Result: {result.stdout}")
            elif filename.startswith("FACEBOOK_"):
                result = subprocess.run(["python", os.path.join(VAULT_ROOT, "facebook_poster.py"), "--process-approved"], capture_output=True, text=True)
                print(f"Facebook Result: {result.stdout}")
            elif filename.startswith("IG_"):
                result = subprocess.run(["python", os.path.join(VAULT_ROOT, "instagram_poster.py"), "--process-approved"], capture_output=True, text=True)
                print(f"Instagram Result: {result.stdout}")
        else:
            print(f"DEBUG: Event not in Needs_Action or Approved: {event.src_path}")

if __name__ == "__main__":
    signal.signal(signal.SIGINT, stop_processes)
    signal.signal(signal.SIGTERM, stop_processes)

    start_processes()

    observer = Observer()
    observer.schedule(OrchestratorHandler(), os.path.join(VAULT_ROOT, "Needs_Action"), recursive=False)
    observer.schedule(OrchestratorHandler(), os.path.join(VAULT_ROOT, "Approved"), recursive=False)
    observer.start()

    try:
        while True:
            # Heartbeat
            with open(os.path.join(VAULT_ROOT, "system_status.json"), "w") as f:
                json.dump({"last_heartbeat": datetime.now().isoformat()}, f)
            time.sleep(60)
    except KeyboardInterrupt:
        stop_processes(None, None)
