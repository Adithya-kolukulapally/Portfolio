import os

dest_dir = r"c:\Users\WELCOME\OneDrive\portfolio\images"

mapping = {
    "media__1782216542858.png": "mvp_workshop.png",
    "media__1782216551137.jpg": "ai_jobs_masterclass.jpg",
    "media__1782216558407.jpg": "autonomous_vehicles_masterclass.jpg",
    "media__1782216565682.jpg": "loops_contest.jpg",
    "media__1782216577858.jpg": "gen_ai_workshop.jpg"
}

for old, new in mapping.items():
    old_path = os.path.join(dest_dir, old)
    new_path = os.path.join(dest_dir, new)
    if os.path.exists(old_path):
        os.rename(old_path, new_path)
        print(f"Renamed {old} to {new}")
    else:
        print(f"File not found: {old_path}")

print("Done renaming.")
