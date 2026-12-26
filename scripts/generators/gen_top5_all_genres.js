const fs = require("fs");
const path = require("path");
const outDir = path.join(__dirname, "..", "..", "subcategory_skills");

// Remove the 20 previous romance-only files generated in the prior step
const oldFiles = [
  "ranking_cutest_romance_anime.md",
  "ranking_sweetest_confession_scenes.md",
  "ranking_wholesome_slice_of_life.md",
  "ranking_best_romcom_anime.md",
  "ranking_saddest_romance_endings.md",
  "ranking_softest_couple_moments.md",
  "ranking_enemies_to_lovers_anime.md",
  "ranking_childhood_friends_romance.md",
  "ranking_high_school_romance_peaks.md",
  "ranking_slow_burn_romance_anime.md",
  "ranking_first_kiss_anime_scenes.md",
  "ranking_wholesome_comfort_anime.md",
  "ranking_underrated_romance_gems.md",
  "ranking_heartwarming_family_anime.md",
  "ranking_shy_blushing_moments.md",
  "ranking_rainy_day_romance_scenes.md",
  "ranking_festival_fireworks_scenes.md",
  "ranking_best_anime_couples_ever.md",
  "ranking_happy_tears_anime.md",
  "ranking_cozy_winter_romance_anime.md",
];
for (const f of oldFiles) {
  const p = path.join(outDir, f);
  if (fs.existsSync(p)) fs.unlinkSync(p);
}

const cats = [
  ["top5_romance_love_story", "Top 5 Love Story Anime", "romance", "TOP 5 LOVE STORY ANIME 💕", "WHICH ONE MADE YOU CRY?", "#FF6B9D", "Your Lie in April, You and I Are Polar Opposites, The Ramparts of Ice, Horimiya, Kimi ni Todoke"],
  ["top5_shonen_action_hype", "Top 5 Shonen Action Anime", "shonen_action", "TOP 5 SHONEN ANIME 🔥", "WHICH ONE GAVE YOU CHILLS?", "#FF4D00", "Jujutsu Kaisen, Demon Slayer, Attack on Titan, Solo Leveling, My Hero Academia"],
  ["top5_dark_fantasy_seinen", "Top 5 Dark Fantasy Seinen Anime", "dark_fantasy_seinen", "TOP 5 DARK SEINEN ANIME ⚔️", "WHICH ONE BROKE YOU FIRST?", "#E63946", "Berserk, Vinland Saga, Monster, Chainsaw Man, Tokyo Ghoul"],
  ["top5_isekai_power_fantasy", "Top 5 Isekai Anime", "isekai", "TOP 5 ISEKAI ANIME 🌌", "WHICH WORLD WOULD YOU PICK?", "#8338EC", "Re:Zero, Mushoku Tensei, That Time I Got Reincarnated as a Slime, Konosuba, Overlord"],
  ["top5_slice_of_life_comfort", "Top 5 Comfort Slice Of Life Anime", "slice_of_life", "TOP 5 COMFORT ANIME ☕", "WHICH ONE HEALED YOUR SOUL?", "#06D6A0", "Yuru Camp, Barakamon, Non Non Biyori, Natsume Yuujinchou, Flying Witch"],
  ["top5_comedy_laugh_out_loud", "Top 5 Funniest Comedy Anime", "comedy", "TOP 5 COMEDY ANIME 😂", "WHICH ONE MADE YOU DIE LAUGHING?", "#FFD166", "Gintama, Saiki K., Konosuba, Grand Blue, Daily Lives of High School Boys"],
  ["top5_psychological_mind_games", "Top 5 Psychological Thriller Anime", "psychological", "TOP 5 MIND GAME ANIME 🧠", "WHO OUTSMARTED EVERYONE?", "#4CC9F0", "Death Note, Code Geass, Classroom of the Elite, Tomodachi Game, Kaiji"],
  ["top5_mystery_detective_twists", "Top 5 Mystery Detective Anime", "mystery", "TOP 5 MYSTERY ANIME 🔍", "DID YOU GUESS THE ENDING?", "#7B8CDE", "Erased, Hyouka, Odd Taxi, Summertime Rendering, The Apothecary Diaries"],
  ["top5_horror_nightmare_fuel", "Top 5 Horror Anime", "horror", "TOP 5 HORROR ANIME 🩸", "COULD YOU WATCH THIS ALONE?", "#C1121F", "Another, Parasyte, Shiki, Dark Gathering, Higurashi"],
  ["top5_sports_comeback_hype", "Top 5 Sports Anime", "sports", "TOP 5 SPORTS ANIME 🏆", "WHICH MATCH WAS PURE PEAK?", "#FF9F1C", "Haikyuu!!, Blue Lock, Kuroko's Basketball, Hajime no Ippo, Slam Dunk"],
  ["top5_mecha_sci_fi_epics", "Top 5 Mecha & Sci-Fi Anime", "mecha_scifi", "TOP 5 SCI-FI & MECHA 🚀", "WHICH ONE HIT THE HARDEST?", "#00C9FF", "Steins;Gate, 86 Eighty-Six, Tengen Toppa Gurren Lagann, Neon Genesis Evangelion, Code Geass"],
  ["top5_music_idol_performances", "Top 5 Music Anime", "music", "TOP 5 MUSIC ANIME 🎧", "WHICH PERFORMANCE GAVE CHILLS?", "#F72585", "Bocchi the Rock!, Your Lie in April, Beck, K-On!, Oshi no Ko"],
  ["top5_historical_samurai_epics", "Top 5 Historical & Samurai Anime", "historical_samurai", "TOP 5 SAMURAI ANIME 🗡️", "WHICH DUEL WAS THE COLDEST?", "#E09F3E", "Samurai Champloo, Rurouni Kenshin, Kingdom, Golden Kamuy, Dororo"],
  ["top5_magic_fantasy_worlds", "Top 5 High Fantasy Magic Anime", "high_fantasy", "TOP 5 FANTASY ANIME ✨", "WHICH WORLD FEELS MOST REAL?", "#C77DFF", "Frieren: Beyond Journey's End, Fullmetal Alchemist: Brotherhood, Made in Abyss, Delicious in Dungeon, Black Clover"],
  ["top5_sad_drama_tearjerkers", "Top 5 Tearjerker Drama Anime", "drama_sad", "TOP 5 SADDEST ANIME 💔", "WHICH ONE RUINED YOU?", "#90E0EF", "Violet Evergarden, Clannad: After Story, Anohana, A Silent Voice, I Want to Eat Your Pancreas"],
  ["top5_adventure_journey_epics", "Top 5 Adventure Journey Anime", "adventure", "TOP 5 ADVENTURE ANIME 🧭", "WHICH JOURNEY HITS DIFFERENT?", "#2A9D8F", "One Piece, Hunter x Hunter, Frieren, Made in Abyss, Mushishi"],
  ["top5_romcom_chemistry_peaks", "Top 5 Rom-Com Anime", "romcom", "TOP 5 ROM-COM ANIME 💖", "WHICH COUPLE IS #1?", "#FF85A2", "Kaguya-sama: Love Is War, Wotakoi, Monthly Girls' Nozaki-kun, Toradora, The Dangers in My Heart"],
  ["top5_supernatural_demon_hunters", "Top 5 Supernatural Anime", "supernatural", "TOP 5 SUPERNATURAL ANIME 👁️", "WHICH POWER WOULD YOU STEAL?", "#9B5DE5", "Mob Psycho 100, Dandadan, Bungo Stray Dogs, Noragami, Bleach: TYBW"],
  ["top5_cyberpunk_dystopian_vibes", "Top 5 Cyberpunk & Dystopian Anime", "cyberpunk", "TOP 5 CYBERPUNK ANIME 🌆", "WHICH FUTURE SCARES YOU MOST?", "#00F5D4", "Cyberpunk: Edgerunners, Psycho-Pass, Akira, Ghost in the Shell, Ergo Proxy"],
  ["top5_school_life_youth_anime", "Top 5 School Life Anime", "school_life", "TOP 5 SCHOOL LIFE ANIME 🎒", "WHICH ONE DO YOU MISS MOST?", "#FFBE0B", "Hyouka, Skip and Loafer, Oregairu, A Silent Voice, Classroom of the Elite"],
];

for (const [cid, cname, genre, line1, line2, accent, shows] of cats) {
  const md = `---
sub_category_id: ${cid}
sub_category_name: "${cname}"
genre: ${genre}
niche: top5_all_genre_teaser_ranking
category_type: amv_edit_ranking
target_format: RankingShort
channel_brand: "@animefandom0_0"
accent_color: "${accent}"
reference_short: "https://youtube.com/shorts/ajXGqSwkF0E"
compositor: src/remotion/formats/RankingShort.tsx
frame_rate: 60.0_cfr
resolution: 1080x1920
duration_target_sec: 55
revealed_ranks: [5, 4, 3]
blank_teaser_ranks: [2, 1]
no_voiceovers: true
credit_attribution: mandatory_two_tier
---

# Sub-Category Skill: \`${cid}\` ("${cname}")

> **DISSECTED 1 FPS BLUEPRINT (\`ajXGqSwkF0E\`):** Uses the proven **Part-1 teaser ranking** structure — displays **TOP 5** with a direct **comment-bait question CTA**, reveals **#5, #4, and #3** using **3 pre-edited kinetic-text AMVs (~17–21 s each)**, and leaves **#2 and #1 blank** to drive comments and Part 2 replays. **Zero voiceover, zero subtitles.**

---

## 1. Visual Layout & Typography Spec
* **Canvas:** \`1080x1920\` (9:16 vertical), \`60 fps\` CFR (source reference is \`2160x3840\` @ 60 fps).
* **Background:** Full-bleed **blur-clone** of the active foreground clip (heavy Gaussian blur, no dark scrim).
* **Top Pinned Header (~11–20% height):** White bold condensed sans with thick black stroke:
  * Line 1: \`"${line1}"\`
  * Line 2: \`"${line2}"\`
* **Upper-Left Countdown Ladder (~21–38% height):**
  * \`1.\` Yellow (\`#FFE600\`) — **left blank** (Part-2 teaser hook)
  * \`2.\` Grey/Silver (\`#9A9A9A\`) — **left blank** (Part-2 teaser hook)
  * \`3.\` Orange (\`#FF8C00\`) — revealed at \`0:38\`
  * \`4.\` White (\`#FFFFFF\`) — revealed at \`0:21\`
  * \`5.\` White (\`#FFFFFF\`) — visible from \`0:00\`
* **Main Video Band (~39–71% height):** Full-width (\`100%\`), crisp uncropped ~16:9 kinetic-text AMV clip.
* **Bottom Handle (~75% height):** \`@animefandom0_0\` centered below the clip on the blurred background + subtle cyan attribution \`CC: @creator\`.

---

## 2. 3-Clip Pacing Structure (~55 s Total)

| Timestamp | Duration | Rank | Edit Mechanics |
| :---: | :---: | :---: | :--- |
| **0:00–0:20** | ~21 s | **#5** | Fast-cut AMV hook (0.3–0.6 s cuts), kinetic text behind characters, brief card/title hold mid-clip. |
| **0:21–0:37** | ~17 s | **#4** | Hard switch + ladder reveal. Lyric-synced AMV with flash-cut bursts and ~1 s emotional holds. |
| **0:38–0:55** | ~17 s | **#3** | Horizontal 3-bar **slice/blinds reveal** transition into clip, emotional/hype climax, cliffhanger close with \`#2\` & \`#1\` blank. |

---

## 3. Suggested Anime Pool (${genre})
* ${shows}

---

## 4. Audio & Mastering Gate
* **No Voiceover / No Captions:** Carried 100% by lyric-synced or beat-synced AMV edit audio.
* **Reference Loudness Check:** Original reference measured \`-12.8 LUFS\`, \`+0.1 dBTP\` (clipped), \`19.9 LU\` LRA.
* **Safe Target:** Master to **\`-14.0 ± 1.0 LUFS\`**, True Peak **\`≤ -1.5 dBTP\`** to avoid distortion.
* **Credit Attribution:** Dual-tier (\`CC: @creator\` on-screen + timestamped YouTube description with Section 107 notice).
`;
  fs.writeFileSync(path.join(outDir, `${cid}.md`), md, "utf8");
}
console.log(`Replaced 20 romance-only files with ${cats.length} all-genre Top 5 teaser ranking skills.`);
