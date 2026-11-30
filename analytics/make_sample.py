import csv, random, datetime as dt
random.seed(7)
diff = lambda l: "easy" if l <= 5 else ("medium" if l <= 13 else "hard")
start, rows = dt.date(2026, 10, 26), []
for p in range(1, 26):
    lang, skill, maxlvl = random.choice(["en", "de"]), random.uniform(.5, .95), 0
    for d in range(random.randint(0, 12), 35):
        if random.random() > random.uniform(.25, .6): continue
        t = dt.datetime.combine(start + dt.timedelta(days=d), dt.time(random.randint(7, 22), random.randint(0, 59)))
        for _ in range(random.randint(1, 6)):
            lvl = min(18, random.randint(1, maxlvl + 1)); df = diff(lvl)
            done = random.random() < max(.15, skill - {"easy": 0, "medium": .15, "hard": .3}[df])
            hints = random.randint(0, 3)
            dur = max(15, int(random.gauss({"easy": 60, "medium": 110, "hard": 170}[df], 25)))
            score = max(10, 100 - hints * 12 - random.randint(0, 15)) if done else 0
            if done and lvl == maxlvl + 1: maxlvl = lvl
            rows.append([t.strftime("%Y-%m-%d %H:%M:%S"), f"player_{p:02d}", lang, lvl, df, done, score, dur, hints])
            t += dt.timedelta(seconds=dur + random.randint(5, 40))
rows.sort()
with open("wordweave_progress_SAMPLE.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["timestamp", "player_id", "language", "level_id", "difficulty", "completed", "score", "duration_seconds", "hints_used"])
    w.writerows(rows)