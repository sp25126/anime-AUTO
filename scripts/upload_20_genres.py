import os
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "output" / "top5_all_genres"
RESULTS_FILE = OUT_DIR / "uploaded_results.json"
TOKEN_FILE = ROOT / "config" / "youtube_token.json"
CREDITS_FILE = OUT_DIR / "credits.txt"

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube",
]

# Unique, scroll-stopping YouTube Shorts titles matching each video's on-screen hook
META = [
    ("top5_romance_love_story", "Romance Anime That Destroyed My Heart 💔 #romanceanime #shorts", ["romance", "anime", "yourlieinapril", "horimiya", "shorts"]),
    ("top5_shonen_action_hype", "Fights That Literally Broke The Internet! 🔥⚔️ #shonen #shorts", ["shonen", "anime", "jujutsukaisen", "demonslayer", "shorts"]),
    ("top5_dark_fantasy_seinen", "Seinen So Dark There Are NO Happy Endings 🖤 #seinen #shorts", ["seinen", "darkanime", "vinlandsaga", "chainsawman", "shorts"]),
    ("top5_isekai_power_fantasy", "Only 1% Skipped These Isekai Masterpieces 🌌 #isekai #shorts", ["isekai", "anime", "rezero", "overlord", "shorts"]),
    ("top5_slice_of_life_comfort", "Anime That Feels Like a Warm Hug at 2AM ☕✨ #comfortanime #shorts", ["sliceoflife", "comfortanime", "violetevergarden", "yurucamp", "shorts"]),
    ("top5_comedy_laugh_out_loud", "Don't Watch These With a Straight Face 😂 #animecomedy #shorts", ["comedy", "anime", "konosuba", "saikik", "grandblue", "shorts"]),
    ("top5_psychological_mind_games", "200 IQ Characters Who Played God 🧠♟️ #psychologicalanime #shorts", ["psychological", "deathnote", "ayanokoji", "tomodachigame", "shorts"]),
    ("top5_mystery_detective_twists", "Plot Twists Nobody Saw Coming! 🔍 #mysteryanime #shorts", ["mystery", "anime", "erased", "apothecarydiaries", "hyouka", "shorts"]),
    ("top5_horror_nightmare_fuel", "Watch These At 3AM... If You Dare 🩸 #horroranime #shorts", ["horror", "anime", "parasyte", "another", "shiki", "shorts"]),
    ("top5_sports_comeback_hype", "Sports Anime More Hype Than Real Finals! 🏆🔥 #sportsanime #shorts", ["sports", "haikyuu", "bluelock", "kurokonobasket", "shorts"]),
    ("top5_mecha_sci_fi_epics", "Sci-Fi Anime Way Ahead of Their Time 🚀 #scifianime #shorts", ["scifi", "mecha", "steinsgate", "gurrenlagann", "86", "shorts"]),
    ("top5_music_idol_performances", "Anime Performances That Give Instant Chills 🎧✨ #musicanime #shorts", ["music", "anime", "bocchitherock", "oshinoko", "kon", "shorts"]),
    ("top5_historical_samurai_epics", "Coldest Swordsmen In Anime History 🗡️ #samuraianime #shorts", ["samurai", "anime", "samuraichamploo", "dororo", "rurounikenshin", "shorts"]),
    ("top5_magic_fantasy_worlds", "Fantasy Worlds You'd Never Want To Leave ✨ #fantasyanime #shorts", ["fantasy", "anime", "frieren", "fmab", "blackclover", "shorts"]),
    ("top5_sad_drama_tearjerkers", "Don't Blame Me When You Cry 😭💔 #sadanime #shorts", ["sadanime", "asilentvoice", "clannad", "anohana", "shorts"]),
    ("top5_adventure_journey_epics", "Anime Journeys That Change You Forever 🧭 #adventureanime #shorts", ["adventure", "onepiece", "hunterxhunter", "madeinabyss", "shorts"]),
    ("top5_romcom_chemistry_peaks", "Just Date Already! Peak Rom-Com Energy 💖 #romcom #shorts", ["romcom", "kaguyasama", "toradora", "anime", "shorts"]),
    ("top5_supernatural_demon_hunters", "When The Animation Budget Hits Infinity ⚡ #sakuga #shorts", ["supernatural", "dandadan", "mobpsycho100", "bleach", "shorts"]),
    ("top5_cyberpunk_dystopian_vibes", "Dystopian Anime That Hit Too Close To Home 🌆 #cyberpunk #shorts", ["cyberpunk", "edgerunners", "akira", "psychopass", "shorts"]),
    ("top5_school_life_youth_anime", "School Anime That Make You Miss Being Young 🎒 #schoolanime #shorts", ["schoollife", "oregairu", "hyouka", "skipandloafer", "shorts"]),
]


def get_service():
    creds = Credentials.from_authorized_user_file(str(TOKEN_FILE))
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=creds)


def parse_credits():
    sections = {}
    if not CREDITS_FILE.exists():
        return sections
    cur = None
    for line in CREDITS_FILE.read_text(encoding="utf-8", errors="ignore").splitlines():
        if line.startswith("## "):
            cur = line.split()[1].strip()
            sections[cur] = []
        elif cur and line.strip().startswith("Rank "):
            sections[cur].append(line.strip())
    return sections


def build_schedule():
    """
    Yesterday's last scheduled Short was 2026-12-26T07:00:00Z (12:30 IST).
    Start right after: 2026-12-26T15:00:00Z (20:30 IST), then 2/day (07:00Z & 15:00Z).
    """
    slots = []
    dt = datetime(2026, 12, 26, 15, 0, 0, tzinfo=timezone.utc)
    for _ in range(len(META)):
        slots.append(dt.strftime("%Y-%m-%dT%H:%M:%SZ"))
        if dt.hour == 15:
            dt = dt.replace(hour=7) + timedelta(days=1)
        else:
            dt = dt.replace(hour=15)
    return slots


def main():
    yt = get_service()
    credits_map = parse_credits()
    slots = build_schedule()

    results = {}
    if RESULTS_FILE.exists():
        results = json.loads(RESULTS_FILE.read_text(encoding="utf-8"))

    uploaded_now = 0
    for idx, (gid, title, tags) in enumerate(META):
        if gid in results and results[gid].get("video_id"):
            print(f"[SKIP {idx+1}/20] {gid} already uploaded -> {results[gid]['url']}")
            continue

        video_path = OUT_DIR / f"{gid}.mp4"
        if not video_path.exists():
            print(f"[MISS {idx+1}/20] {video_path.name} not found")
            continue

        publish_at = slots[idx]
        credit_lines = "\n".join(credits_map.get(gid, []))
        desc = (
            f"{title}\n\n"
            f"Ranks #2 and #1 stay hidden until Part 2 — drop your guesses in the comments! 👇\n\n"
            f"🎬 Featured Edit Credits:\n{credit_lines}\n\n"
            f"⚖️ Fair Use Notice: All clips belong to their respective anime studios and editors. "
            f"Transformed into a curated ranking showcase under Section 107 Fair Use.\n\n"
            f"#anime #animeshorts #top5anime #animeedits #shorts"
        )

        body = {
            "snippet": {
                "title": title[:100],
                "description": desc,
                "tags": tags,
                "categoryId": "24",
            },
            "status": {
                "privacyStatus": "private",
                "publishAt": publish_at,
                "selfDeclaredMadeForKids": False,
            },
        }

        print(f"[{idx+1}/20] Uploading {video_path.name} -> {publish_at} | {title}")
        try:
            media = MediaFileUpload(str(video_path), chunksize=4 * 1024 * 1024, resumable=True, mimetype="video/mp4")
            req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
            resp = None
            while resp is None:
                _, resp = req.next_chunk()
            vid = resp["id"]
            url = f"https://www.youtube.com/shorts/{vid}"
            print(f"  ✓ SCHEDULED: {url} ({publish_at})")
            results[gid] = {"video_id": vid, "url": url, "title": title, "publishAt": publish_at}
            RESULTS_FILE.write_text(json.dumps(results, indent=2), encoding="utf-8")
            uploaded_now += 1
        except HttpError as e:
            msg = str(e)
            print(f"  ✗ HTTP ERROR: {msg[:250]}")
            if "uploadLimitExceeded" in msg or "quotaExceeded" in msg:
                print(f"\n[STOP] Hit YouTube daily limit after {uploaded_now} new uploads ({len(results)}/20 total). Re-run after reset to finish the rest.")
                break
        except Exception as e:
            print(f"  ✗ ERROR: {e}")

    print(f"\n=== SUMMARY: {len(results)}/20 scheduled | {uploaded_now} uploaded this run -> {RESULTS_FILE} ===")


if __name__ == "__main__":
    main()
