#!/bin/bash
#SBATCH --job-name=physdrive_align_full
#SBATCH --output=physdrive_align_full.out
#SBATCH --error=physdrive_align_full.err
#SBATCH --partition=ihub
#SBATCH -A mobility_arfs
#SBATCH --nodelist=gnode106
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=40
#SBATCH --gres=gpu:4
#SBATCH --mem-per-cpu=2G
#SBATCH --time=72:00:00

echo "========================================"
echo "PhysDrive FULL NIR → Align (FORCE REBUILD)"
echo "Node: $(hostname)"
echo "Start: $(date)"
echo "========================================"

source /home2/umang.tiwari/rppg_env/bin/activate
cd /home2/umang.tiwari/repos/physdrive_reimplementation || exit 1

ROOT="/scratch/umang.tiwari/datasets/PhysDrive/PhysDrive(Publication)"

# ---- Progress monitor ----
(
  while true; do
    PNGS=$(find "$ROOT" -type f -path "*/Align/*.png" | wc -l)
    DIRS=$(find "$ROOT" -type d -name Align | wc -l)
    echo "[PROGRESS] Align dirs: $DIRS | PNGs: $PNGS | $(date)"
    sleep 10m
  done
) &
MONITOR_PID=$!

python nir_to_align_all.py
STATUS=$?

kill $MONITOR_PID

echo "Alignment finished with status $STATUS at $(date)"
echo "Holding node..."
sleep 48h
