import os
import sys
import json
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
CACHE_DIR = ROOT / "input" / "top5_cache"
OVERLAY_DIR = ROOT / "input" / "top5_overlays"
OUT_DIR = ROOT / "output" / "top5_all_genres"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
OVERLAY_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

FONT_BOLD = r"C:\Windows\Fonts\impact.ttf"
FONT_SUB = r"C:\Windows\Fonts\arialbd.ttf"

# 20 genres matching our subcategory_skills/top5_*.md files
# Format: (id, line1, line2, accent_hex, [(rank, anime_title, yt_query), ...])
GENRES = [
    ("top5_romance_love_story", "ROMANCE ANIME THAT", "DESTROYED MY HEART", "#FF6B9D", [
        (5, "You and I Are Polar Opposites", "you and i are polar opposites anime edit amv"),
        (4, "Your Lie in April", "your lie in april edit amv 4k"),
        (3, "Horimiya", "horimiya romance edit amv"),
    ]),
    ("top5_shonen_action_hype", "FIGHTS THAT LITERALLY", "BROKE THE INTERNET", "#FF4D00", [
        (5, "My Hero Academia", "my hero academia hype edit amv"),
        (4, "Demon Slayer", "demon slayer fight edit amv 4k"),
        (3, "Jujutsu Kaisen", "jujutsu kaisen gojo sukuna edit amv"),
    ]),
    ("top5_dark_fantasy_seinen", "SEINEN SO DARK", "NO HAPPY ENDINGS", "#E63946", [
        (5, "Tokyo Ghoul", "tokyo ghoul kaneki edit amv"),
        (4, "Chainsaw Man", "chainsaw man edit amv 4k"),
        (3, "Vinland Saga", "vinland saga thorfinn edit amv"),
    ]),
    ("top5_isekai_power_fantasy", "ONLY 1% SKIPPED", "THESE ISEKAI PEAKS", "#8338EC", [
        (5, "Overlord", "overlord ainz edit amv"),
        (4, "Mushoku Tensei", "mushoku tensei rudeus edit amv"),
        (3, "Re:Zero", "re zero subaru edit amv"),
    ]),
    ("top5_slice_of_life_comfort", "ANIME THAT FEELS LIKE", "A WARM HUG AT 2AM", "#06D6A0", [
        (5, "Barakamon", "barakamon wholesome edit amv"),
        (4, "Yuru Camp", "yuru camp cozy edit amv"),
        (3, "Violet Evergarden", "violet evergarden aesthetic edit amv"),
    ]),
    ("top5_comedy_laugh_out_loud", "DON'T WATCH THESE", "WITH A STRAIGHT FACE", "#FFD166", [
        (5, "Grand Blue", "grand blue funny moments edit"),
        (4, "Konosuba", "konosuba funny edit amv"),
        (3, "Saiki K.", "saiki k funny edit amv"),
    ]),
    ("top5_psychological_mind_games", "200 IQ CHARACTERS", "WHO PLAYED GOD", "#4CC9F0", [
        (5, "Tomodachi Game", "tomodachi game yuuichi edit amv"),
        (4, "Classroom of the Elite", "ayanokoji edit amv 4k"),
        (3, "Death Note", "death note light yagami edit amv"),
    ]),
    ("top5_mystery_detective_twists", "PLOT TWISTS NOBODY", "SAW COMING", "#7B8CDE", [
        (5, "Hyouka", "hyouka oreki aesthetic edit amv"),
        (4, "The Apothecary Diaries", "apothecary diaries maomao edit amv"),
        (3, "Erased", "erased anime edit amv"),
    ]),
    ("top5_horror_nightmare_fuel", "WATCH AT 3AM...", "IF YOU DARE", "#C1121F", [
        (5, "Shiki", "shiki horror anime edit amv"),
        (4, "Another", "another anime mei misaki edit"),
        (3, "Parasyte", "parasyte shinichi edit amv"),
    ]),
    ("top5_sports_comeback_hype", "SPORTS ANIME MORE HYPE", "THAN REAL FINALS", "#FF9F1C", [
        (5, "Kuroko's Basketball", "kuroko no basket edit amv"),
        (4, "Blue Lock", "blue lock isagi edit amv 4k"),
        (3, "Haikyuu!!", "haikyuu hinata edit amv 4k"),
    ]),
    ("top5_mecha_sci_fi_epics", "SCI-FI ANIME AHEAD", "OF THEIR TIME", "#00C9FF", [
        (5, "Gurren Lagann", "gurren lagann hype edit amv"),
        (4, "86 Eighty-Six", "eighty six 86 edit"),
        (3, "Steins;Gate", "steins gate okabe edit amv"),
    ]),
    ("top5_music_idol_performances", "SCENES THAT GIVE", "INSTANT CHILLS", "#F72585", [
        (5, "K-On!", "k-on anime edit amv"),
        (4, "Oshi no Ko", "oshi no ko ai hoshino edit amv"),
        (3, "Bocchi the Rock!", "bocchi the rock guitar edit amv"),
    ]),
    ("top5_historical_samurai_epics", "COLDEST SWORDMEN", "IN ANIME HISTORY", "#E09F3E", [
        (5, "Dororo", "dororo hyakkimaru edit amv"),
        (4, "Rurouni Kenshin", "rurouni kenshin fight edit amv"),
        (3, "Samurai Champloo", "samurai champloo mugen edit amv"),
    ]),
    ("top5_magic_fantasy_worlds", "WORLDS YOU'D NEVER", "WANT TO LEAVE", "#C77DFF", [
        (5, "Black Clover", "black clover asta edit amv"),
        (4, "Fullmetal Alchemist", "fullmetal alchemist brotherhood edit amv"),
        (3, "Frieren", "frieren beyond journeys end edit amv 4k"),
    ]),
    ("top5_sad_drama_tearjerkers", "DON'T BLAME ME", "WHEN YOU CRY", "#90E0EF", [
        (5, "Anohana", "anohana sad edit amv"),
        (4, "A Silent Voice", "a silent voice edit amv 4k"),
        (3, "Clannad: After Story", "clannad after story sad edit amv"),
    ]),
    ("top5_adventure_journey_epics", "JOURNEYS THAT CHANGE", "YOU FOREVER", "#2A9D8F", [
        (5, "Made in Abyss", "made in abyss scenic edit amv"),
        (4, "Hunter x Hunter", "hunter x hunter killua gon edit amv"),
        (3, "One Piece", "one piece luffy edit amv 4k"),
    ]),
    ("top5_romcom_chemistry_peaks", "JUST DATE ALREADY!", "PEAK ROM-COM ENERGY", "#FF85A2", [
        (5, "The Dangers in My Heart", "dangers in my heart edit amv"),
        (4, "Toradora", "toradora anime edit"),
        (3, "Kaguya-sama: Love Is War", "kaguya sama love is war edit amv"),
    ]),
    ("top5_supernatural_demon_hunters", "WHEN THE BUDGET", "HITS INFINITY", "#9B5DE5", [
        (5, "Dandadan", "dandadan okarun momo edit amv"),
        (4, "Mob Psycho 100", "mob psycho 100 edit amv 4k"),
        (3, "Bleach: TYBW", "bleach tybw edit amv 4k"),
    ]),
    ("top5_cyberpunk_dystopian_vibes", "DYSTOPIAS THAT HIT", "TOO CLOSE TO HOME", "#00F5D4", [
        (5, "Psycho-Pass", "psycho pass anime edit amv"),
        (4, "Akira", "akira anime motorcycle edit"),
        (3, "Cyberpunk: Edgerunners", "cyberpunk edgerunners david lucy edit amv"),
    ]),
    ("top5_school_life_youth_anime", "ANIME THAT MAKE YOU", "MISS BEING YOUNG", "#FFBE0B", [
        (5, "Skip and Loafer", "skip and loafer edit amv"),
        (4, "Oregairu", "oregairu hachiman edit amv"),
        (3, "Hyouka", "hyouka school life edit amv"),
    ]),
]

CLIP_DURATION = 18  # 3 clips x 18s = 54s (~55s matching ajXGqSwkF0E)


def draw_stroked_text(draw, xy, text, font, fill, stroke_fill=(0, 0, 0, 255), stroke_width=6, anchor="lt"):
    draw.text(xy, text, font=font, fill=fill, stroke_width=stroke_width, stroke_fill=stroke_fill, anchor=anchor)


def make_overlay(genre_id, line1, line2, accent, revealed_list, creator_handle):
    """
    Create 1080x1920 RGBA transparent PNG matching the exact ajXGqSwkF0E 1fps dissection:
    - Top header centered (~11-20% height -> y=220, y=300)
    - Upper-left countdown ladder (~21-38% height -> y=405..680)
      1. Yellow (#FFE600) - blank
      2. Silver (#9A9A9A) - blank
      3. Orange (#FF8C00) - revealed in stage 3
      4. White (#FFFFFF)  - revealed in stage 2
      5. White (#FFFFFF)  - revealed in stage 1
    - Bottom handle @animefandom0_0 centered at y=1425 (~74%)
    - Subtle cyan CC credit at y=1475
    """
    img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    f_header = ImageFont.truetype(FONT_BOLD, 68)
    f_header2 = ImageFont.truetype(FONT_BOLD, 56)
    f_num = ImageFont.truetype(FONT_BOLD, 48)
    f_title = ImageFont.truetype(FONT_SUB, 38)
    f_handle = ImageFont.truetype(FONT_SUB, 32)
    f_cc = ImageFont.truetype(FONT_SUB, 24)

    # Top centered header
    draw_stroked_text(draw, (540, 215), line1, f_header, (255, 255, 255, 255), stroke_width=7, anchor="mm")
    draw_stroked_text(draw, (540, 295), line2, f_header2, accent, stroke_width=6, anchor="mm")

    # Left countdown ladder
    rank_colors = {
        1: "#FFE600",
        2: "#9A9A9A",
        3: "#FF8C00",
        4: "#FFFFFF",
        5: "#FFFFFF",
    }
    revealed_map = {r: t for r, t in revealed_list}
    y_start = 405
    step = 62
    for idx, r in enumerate([1, 2, 3, 4, 5]):
        y = y_start + idx * step
        draw_stroked_text(draw, (115, y), f"{r}.", f_num, rank_colors[r], stroke_width=5, anchor="lm")
        if r in revealed_map:
            title = revealed_map[r]
            draw_stroked_text(draw, (175, y), title, f_title, (255, 255, 255, 255), stroke_width=4, anchor="lm")

    # Bottom handle below the 16:9 clip band (which sits at y=740..1348)
    draw_stroked_text(draw, (540, 1415), "@animefandom0_0", f_handle, (255, 255, 255, 255), stroke_width=4, anchor="mm")
    if creator_handle:
        draw_stroked_text(draw, (540, 1465), f"CC: {creator_handle}", f_cc, "#00F0FF", stroke_width=3, anchor="mm")

    out_path = OVERLAY_DIR / f"{genre_id}_stage{len(revealed_list)}.png"
    img.save(out_path)
    return out_path


def download_clip(cache_key, query):
    """Download a single short AMV/edit via yt-dlp into CACHE_DIR and return (path, creator, url)."""
    meta_path = CACHE_DIR / f"{cache_key}.json"
    mp4_path = CACHE_DIR / f"{cache_key}.mp4"
    if mp4_path.exists() and mp4_path.stat().st_size > 150_000 and meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        return mp4_path, meta.get("creator", "@editor"), meta.get("url", "")

    cmd = [
        "yt-dlp",
        "--no-playlist",
        "--match-filter", "duration >= 20 & duration <= 180",
        "-f", "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]/best[ext=mp4]/best",
        "--merge-output-format", "mp4",
        "--print-json",
        "--no-simulate",
        "-o", str(mp4_path),
        f"ytsearch3:{query}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    if not mp4_path.exists() or mp4_path.stat().st_size < 100_000:
        # fallback looser query
        cmd2 = [
            "yt-dlp",
            "--no-playlist",
            "--max-downloads", "1",
            "-f", "best[height<=720][ext=mp4]/best[ext=mp4]/best",
            "-o", str(mp4_path),
            "--print-json",
            "--no-simulate",
            f"ytsearch1:{query}",
        ]
        res = subprocess.run(cmd2, capture_output=True, text=True, encoding="utf-8", errors="ignore")

    creator = "@editor"
    url = ""
    for line in res.stdout.splitlines():
        if line.strip().startswith("{"):
            try:
                info = json.loads(line)
                uploader = info.get("uploader") or info.get("channel") or "editor"
                clean = "".join(ch for ch in uploader if 32 <= ord(ch) < 127).strip().replace(" ", "_")
                creator = "@" + (clean[:22] or "editor")
                url = info.get("webpage_url") or ""
                break
            except Exception:
                pass
    meta_path.write_text(json.dumps({"creator": creator, "url": url, "query": query}), encoding="utf-8")
    return mp4_path, creator, url


def probe_duration(path):
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True
    )
    try:
        return float(res.stdout.strip())
    except Exception:
        return 0.0


def render_segment(src_mp4, overlay_png, seg_out, start_sec=2.0, dur=CLIP_DURATION):
    """
    Build a 1080x1920 30fps segment with:
    - blur-clone 9:16 background
    - full-width 1080x608 centered foreground clip at y=740
    - crisp transparent header/ladder PNG overlay
    - 0.3s fade-in for smooth transitions
    """
    vf = (
        "[0:v]split=2[bg][fg];"
        "[bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=32[bgb];"
        "[fg]scale=1080:608:force_original_aspect_ratio=increase,crop=1080:608[fgc];"
        "[bgb][fgc]overlay=0:740[comp];"
        "[comp][1:v]overlay=0:0,fade=t=in:st=0:d=0.3,fps=30,format=yuv420p[vout]"
    )
    cmd = [
        "ffmpeg", "-y",
        "-ss", f"{start_sec:.2f}",
        "-t", f"{dur:.2f}",
        "-i", str(src_mp4),
        "-i", str(overlay_png),
        "-filter_complex", vf,
        "-map", "[vout]",
        "-map", "0:a?",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
        "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
        str(seg_out),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        # retry with silent audio if source has no audio track
        cmd_noa = [
            "ffmpeg", "-y",
            "-ss", f"{start_sec:.2f}",
            "-t", f"{dur:.2f}",
            "-i", str(src_mp4),
            "-i", str(overlay_png),
            "-f", "lavfi", "-t", f"{dur:.2f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
            "-filter_complex", vf,
            "-map", "[vout]",
            "-map", "2:a",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
            "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
            "-shortest",
            str(seg_out),
        ]
        subprocess.run(cmd_noa, capture_output=True, check=True)


def build_genre(genre_tuple, credits_log):
    gid, line1, line2, accent, items = genre_tuple
    final_out = OUT_DIR / f"{gid}.mp4"
    if final_out.exists() and final_out.stat().st_size > 1_000_000:
        print(f"[SKIP] {gid} already built ({final_out.stat().st_size // 1024} KB)")
        return True

    print(f"\n=== BUILDING: {gid} ({line1}) ===")
    seg_paths = []
    revealed = []
    genre_credits = []

    for idx, (rank, anime_title, query) in enumerate(items):
        cache_key = f"{gid}_r{rank}"
        print(f"  [DL] Rank {rank} ({anime_title}) ...")
        mp4, creator, url = download_clip(cache_key, query)
        if not mp4.exists() or mp4.stat().st_size < 100_000:
            print(f"  [ERR] Failed to download {cache_key}")
            return False

        dur = probe_duration(mp4)
        start_sec = 2.0 if dur > CLIP_DURATION + 4 else 0.0
        use_dur = min(CLIP_DURATION, max(5.0, dur - start_sec))

        revealed.append((rank, anime_title))
        overlay_png = make_overlay(gid, line1, line2, accent, list(revealed), creator)

        seg_out = CACHE_DIR / f"{cache_key}_seg.mp4"
        print(f"  [RENDER] seg {idx+1}/3 ({use_dur:.1f}s) ...")
        render_segment(mp4, overlay_png, seg_out, start_sec=start_sec, dur=use_dur)
        seg_paths.append(seg_out)
        genre_credits.append(f"  Rank {rank} ({anime_title}): {creator} | {url}")

    concat_list = CACHE_DIR / f"{gid}_concat.txt"
    concat_list.write_text("\n".join(f"file '{p.as_posix()}'" for p in seg_paths), encoding="utf-8")

    # Concat + safe EBU R128 mastering (-14 LUFS, TP <= -1.5 dBTP)
    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-c:v", "copy",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart",
        str(final_out),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not final_out.exists():
        print(f"  [ERR] Final mux failed for {gid}: {r.stderr[-300:]}")
        return False

    size_mb = final_out.stat().st_size / (1024 * 1024)
    print(f"[DONE] {final_out.name} ({size_mb:.2f} MB)")
    credits_log.append(f"## {gid} — {line1} / {line2}\n" + "\n".join(genre_credits) + "\n")
    return True


def main():
    only = sys.argv[1:] if len(sys.argv) > 1 else None
    targets = [g for g in GENRES if not only or g[0] in only]
    credits_log = []
    ok = 0
    for g in targets:
        try:
            if build_genre(g, credits_log):
                ok += 1
        except Exception as e:
            print(f"[FAIL] {g[0]}: {e}")

    credits_file = OUT_DIR / "credits.txt"
    if credits_log:
        with open(credits_file, "a", encoding="utf-8") as f:
            f.write("\n".join(credits_log) + "\n")
    print(f"\n=== COMPLETE: {ok}/{len(targets)} videos rendered to {OUT_DIR} ===")


if __name__ == "__main__":
    main()
