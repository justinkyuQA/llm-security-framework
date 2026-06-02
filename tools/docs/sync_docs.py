import os
import subprocess

def run_git_log(limit=20):
    """
    Robust git log reader (no shell, Termux-safe).
    """

    try:
        repo_root = subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"]
        ).decode().strip()

        cmd = [
            "git",
            "-C",
            repo_root,
            "log",
            f"-n{limit}",
            "--pretty=format:%h|%ad|%s",
            "--date=iso"
        ]

        result = subprocess.check_output(cmd).decode()

        commits = []
        for line in result.splitlines():
            parts = line.split("|", 2)
            if len(parts) != 3:
                continue

            h, date, msg = parts
            commits.append({
                "hash": h,
                "date": date,
                "message": msg
            })

        return commits

    except subprocess.CalledProcessError:
        print("[WARN] Git command failed. Are you in a valid repo?")
        return []
    except FileNotFoundError:
        print("[ERROR] Git not installed or PATH broken")
        return []
def sync():
    print("SYNC RUNNING")
    commits = run_git_log()
    print(len(commits))


if __name__ == "__main__":
    sync()
