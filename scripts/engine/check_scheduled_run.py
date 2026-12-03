import os
import sys
import json
import urllib.request
import datetime

def check_execution_status(repo: str, window_slot: str, token: str = None, current_run_id: str = None) -> bool:
    """
    Checks GitHub Actions runs to determine if the workflow has already run
    successfully during the target 3-hour window for today (8x daily slots).

    window_slot:
      - 'SLOT_0' .. 'SLOT_7' (each covers a 3-hour IST window: 00-03, 03-06, ..., 21-24)

    Returns True if already run / currently running (so skip).
    Returns False if missed (needs to run now).
    """
    url = f"https://api.github.com/repos/{repo}/actions/runs?per_page=40"
    headers = {"User-Agent": "Mozilla/5.0"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode())
            runs = data.get("workflow_runs", [])
    except Exception as e:
        print(f"[Jitter Guard] Warning: Failed to query GitHub API: {e}. Proceeding with production.")
        return False

    now_utc = datetime.datetime.now(datetime.timezone.utc)
    now_ist = now_utc + datetime.timedelta(hours=5, minutes=30)
    today_date = now_ist.date()

    curr_id_str = str(current_run_id) if current_run_id else None

    target_slot_idx = None
    if window_slot.startswith("SLOT_") and window_slot[5:].isdigit():
        target_slot_idx = int(window_slot[5:])

    for r in runs:
        run_id_str = str(r.get("id"))

        # CRITICAL: Ignore current workflow execution
        if curr_id_str and run_id_str == curr_id_str:
            continue

        status = r.get("status")
        if status in ["in_progress", "queued"]:
            print(f"[Jitter Guard] Parallel run {r.get('id')} is currently {status}. Skipping to avoid duplicate overlap.")
            return True

        if r.get("conclusion") == "success":
            created = datetime.datetime.fromisoformat(r["created_at"].replace("Z", "+00:00"))
            created_ist = created + datetime.timedelta(hours=5, minutes=30)

            if created_ist.date() == today_date and target_slot_idx is not None:
                if (created_ist.hour // 3) == target_slot_idx:
                    print(f"[Jitter Guard] ✅ {window_slot} already completed today by run {r.get('id')} at {created_ist.strftime('%H:%M IST')}.")
                    return True

    print(f"[Jitter Guard] ⚡ No completed execution detected for {window_slot} today. Triggering production!")
    return False

if __name__ == "__main__":
    slot = sys.argv[1] if len(sys.argv) > 1 else "SLOT_0"
    repo = os.environ.get("GITHUB_REPOSITORY", "sp25126/anime-AUTO")
    token = os.environ.get("GITHUB_TOKEN", None)
    current_run_id = os.environ.get("GITHUB_RUN_ID", None)

    already_ran = check_execution_status(repo, slot, token, current_run_id)

    github_output = os.environ.get("GITHUB_OUTPUT")
    if github_output:
        with open(github_output, "a") as f:
            f.write(f"should_run={'false' if already_ran else 'true'}\n")
    else:
        print(f"Result: should_run = {'false' if already_ran else 'true'}")
