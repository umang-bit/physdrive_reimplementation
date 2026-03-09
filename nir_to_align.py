import cv2
import numpy as np
import argparse
import shutil
from pathlib import Path

# ---------------- ARGUMENTS ----------------
parser = argparse.ArgumentParser(
    description="Convert PhysDrive NIR IR.mp4 to aligned fake-RGB frames (FORCE overwrite)"
)
parser.add_argument(
    "--session_dir",
    required=True,
    type=str,
    help="Path to PhysDrive session directory (e.g. AFH1/AT)"
)
args = parser.parse_args()

# ---------------- PATHS ----------------
session_path = Path(args.session_dir)
video_path = session_path / "Video" / "IR.mp4"
align_dir = session_path / "Align"

# ---------------- CHECK VIDEO ----------------
if not video_path.exists():
    print(f"[SKIP] IR video not found: {video_path}")
    exit(0)

# ---------------- FORCE CLEAN ALIGN ----------------
if align_dir.exists():
    shutil.rmtree(align_dir)

align_dir.mkdir(parents=True, exist_ok=True)

# ---------------- READ VIDEO ----------------
cap = cv2.VideoCapture(str(video_path))
if not cap.isOpened():
    raise RuntimeError(f"Failed to open {video_path}")

frame_idx = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # IR may be single or 3-channel
    if frame.ndim == 2:
        nir = frame
    else:
        nir = frame[:, :, 0]

    # Fake RGB (PhysDrive paper behavior)
    nir_rgb = np.stack([nir, nir, nir], axis=-1)

    out_path = align_dir / f"{frame_idx:06d}.png"
    cv2.imwrite(str(out_path), nir_rgb)

    frame_idx += 1

cap.release()
print(f"[DONE] {session_path} → {frame_idx} frames")
