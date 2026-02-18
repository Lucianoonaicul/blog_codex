import argparse
import os
import signal
import subprocess
import sys
import time


def start_process(cmd: list[str], cwd: str, name: str) -> subprocess.Popen:
    print(f"Starting {name}: {' '.join(cmd)}")
    return subprocess.Popen(cmd, cwd=cwd)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Blog Codex frontend + backend.")
    parser.add_argument("--backend-host", default="0.0.0.0")
    parser.add_argument("--backend-port", type=int, default=8000)
    parser.add_argument("--frontend-host", default="127.0.0.1")
    parser.add_argument("--frontend-port", type=int, default=5500)
    args = parser.parse_args()

    repo_root = os.path.dirname(os.path.abspath(__file__))

    backend_cmd = [
        sys.executable,
        "-m",
        "uvicorn",
        "backend.app:app",
        "--reload",
        "--host",
        args.backend_host,
        "--port",
        str(args.backend_port),
    ]
    frontend_cmd = [
        sys.executable,
        "-m",
        "http.server",
        str(args.frontend_port),
        "--bind",
        args.frontend_host,
    ]

    backend = start_process(backend_cmd, cwd=repo_root, name="backend")
    frontend = start_process(frontend_cmd, cwd=repo_root, name="frontend")

    try:
        while True:
            backend_rc = backend.poll()
            frontend_rc = frontend.poll()
            if backend_rc is not None or frontend_rc is not None:
                print("One of the processes exited. Shutting down the other...")
                if backend_rc is None:
                    backend.terminate()
                if frontend_rc is None:
                    frontend.terminate()
                return backend_rc or frontend_rc or 0
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("Stopping...")
        backend.terminate()
        frontend.terminate()
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
