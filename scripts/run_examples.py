"""Run every Python example, each in its own temporary folder, and report failures.

Usage:
    python scripts/run_examples.py              # everything
    python scripts/run_examples.py labs/03      # paths starting with this prefix
Set DOWHY_PYTHON to the interpreter of the DoWhy environment to include that example.
"""
import os, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    prefix = sys.argv[1].replace("\\", "/") if len(sys.argv) > 1 else ""
    files = sorted(p for top in ("labs", "capstones") for p in (ROOT / top).rglob("*.py"))
    files = [p for p in files if p.relative_to(ROOT).as_posix().startswith(prefix)]
    env = dict(os.environ, MPLBACKEND="Agg", PYTHONWARNINGS="ignore", PYTHONUTF8="1", TQDM_DISABLE="1")
    passed, failed, skipped = 0, [], []
    for path in files:
        name = path.relative_to(ROOT).as_posix()
        python = sys.executable
        if path.name == "case_dowhy.py":
            python = os.environ.get("DOWHY_PYTHON")
            if not python:
                skipped.append(name); continue
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as work:
            try:
                run = subprocess.run([python, str(path)], cwd=work, env=env, capture_output=True,
                                     text=True, encoding="utf-8", errors="replace", timeout=300)
                ok, detail = run.returncode == 0, run.stderr.strip().splitlines()[-1:]
            except subprocess.TimeoutExpired:
                ok, detail = False, ["timed out"]
        if ok:
            passed += 1
        else:
            failed.append(name); print("FAIL", name, *detail, flush=True)
    for name in skipped:
        print("SKIP", name, "(set DOWHY_PYTHON)")
    print(f"passed {passed}, failed {len(failed)}, skipped {len(skipped)}")
    if not files:
        print("no examples matched")
    sys.exit(1 if failed or not files else 0)

if __name__ == "__main__":
    main()
