import os


PLAN = """Seven-Day Desk-Break Plan: 5 min daily, no equipment, desk moves for office workers.
Day 1 (mid-morning): neck left/right 5s x2; shoulder rolls x8; squeeze shoulders 5s x5; breathe 4s in, 6s out x3.
Day 2 (after lunch): eyes: 20-20-20—look far 20s; blink x10; sit tall, feet flat 30s; breathe 4s in, 6s out x3.
Day 3 (mid-afternoon): back: reach arms overhead 10s x2; round chest x8; sit tall, feet flat 30s; breathe 4s in, 6s out x3.
Day 4 (mid-morning): wrists: open/close fists x10; bend wrists up/down 5s x2; spread fingers 5s x5; rest eyes 20s.
Day 5 (after lunch): legs/hips: march seated x20; straighten knees 3s x5; ankle circles x8 each way; stand/sit x5.
Day 6 (before lunch): breathing reset: sit tall, feet flat 30s; inhale 4s/exhale 6s x5; unclench jaw, look far 20s.
Day 7 (before bed): full reset: shoulder rolls back x8; reach arms overhead 10s x2; look far 20s; sit tall, breathe 4s in, 6s out x4.
Safety: no forced stretches; stop for pain, dizziness or numbness."""

assert 1 <= len(PLAN) <= 1000
assert PLAN.strip()

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as output:
    output.write(PLAN)
