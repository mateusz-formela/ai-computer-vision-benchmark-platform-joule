import argparse
from pathlib import Path

from benchmark import run_benchmark


parser = argparse.ArgumentParser()

parser.add_argument("--device", required=True)
parser.add_argument("--model", required=True)
parser.add_argument("--video", required=True)
parser.add_argument("--imgsz", type=int, required=True)
parser.add_argument("--confidence", type=float, required=True)
parser.add_argument("--preview", action="store_true")

args = parser.parse_args()

run_benchmark(
    device_name=args.device,
    benchmark_name="web",
    model_path=Path(args.model),
    video_path=Path(args.video),
    imgsz=args.imgsz,
    confidence=args.confidence,
    preview=args.preview,
)
