from pathlib import Path
from multiprocessing import Pool, cpu_count
import subprocess

ROOT = Path("/scratch/umang.tiwari/datasets/PhysDrive/PhysDrive(Publication)")
CONDITIONS = ["AS","AT","BS","BT","CS","CT"]
WORKERS = 38   # for 30 CPU node

def run_align(session_dir: Path):
    video_dir = session_dir / "Video"
    if not video_dir.exists():
        return

    print(f"[RUN] {session_dir}")
    subprocess.run(
        ["python", "nir_to_align.py", "--session_dir", str(session_dir)],
        check=False
    )

def main():
    sessions = []

    for subj in sorted(ROOT.iterdir()):
        if not subj.is_dir():
            continue
        for cond in CONDITIONS:
            session = subj / cond
            if session.exists():
                sessions.append(session)

    print(f"[INFO] Total sessions to process: {len(sessions)}")

    with Pool(processes=min(WORKERS, cpu_count())) as pool:
        pool.map(run_align, sessions)

if __name__ == "__main__":
    main()
