
import threading
from pathlib import Path
from typing import Optional, List

from fastapi import FastAPI, Form, Request, Body
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from config import (
    DEVICES,
    IMAGE_SIZES,
    CONFIDENCE_VALUES,
    MODELS_DIR,
    VIDEOS_DIR,
)

from utils import (
    get_models,
    get_videos,
)

import benchmark as benchmark_module
from benchmark import run_benchmark
from web.status import STATUS
from history import get_history, delete_runs


BASE_DIR = Path(__file__).parent

app = FastAPI(title="One Click AI Benchmark Platform")

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static",
)

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


def start_benchmark(
    device,
    model,
    video,
    image_size,
    confidence,
    preview,
):

    try:

        run_benchmark(
            device_name=device,
            benchmark_name="web",
            model_path=Path(model),
            video_path=Path(video),
            imgsz=image_size,
            confidence=confidence,
            preview=preview,
        )

    finally:

        print()
        print("=" * 60)
        print("Benchmark finished.")
        print(f"Run ID: {STATUS['run_id']}")
        print("=" * 60)


@app.get("/")
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "title": "One Click AI Benchmark Platform",
            "devices": DEVICES,
            "models": get_models(MODELS_DIR),
            "videos": get_videos(VIDEOS_DIR),
            "image_sizes": IMAGE_SIZES,
            "confidence_values": CONFIDENCE_VALUES,
            "status": STATUS,
        },
    )


@app.post("/benchmark")
async def benchmark(
    device: str = Form(...),
    model: str = Form(...),
    video: str = Form(...),
    image_size: int = Form(...),
    confidence: float = Form(...),
    preview: Optional[str] = Form(None),
):

    if STATUS["running"]:
        return RedirectResponse("/", status_code=303)

    threading.Thread(
        target=start_benchmark,
        args=(
            device,
            model,
            video,
            image_size,
            confidence,
            preview is not None,
        ),
        daemon=True,
    ).start()

    return RedirectResponse("/", status_code=303)


@app.get("/status")
async def status():

    return JSONResponse(STATUS)

@app.get("/history")
async def history():

    return JSONResponse(get_history())

@app.post("/history/delete")
async def history_delete(run_ids: List[str] = Body(...)):

    delete_runs(run_ids)

    return JSONResponse({"success": True})


@app.post("/stop")
async def stop():

    STATUS["running"] = False

    return JSONResponse({"success": True})


@app.post("/reset")
async def reset():

    STATUS.update({
        "running": False,
        "run_id": None,
        "device": None,
        "benchmark": None,
        "model": None,
        "video": None,
	"image_size": None,
	"preview": None,
	"selected_model": None,
	"selected_video": None,
	"selected_image_size": None,
	"selected_confidence": None,
	"selected_preview": None,
        "start_time": None,
	"start_time_iso": None,
	"end_time": None,
	"end_time_iso": None,
        "duration": None,

        "frame": 0,
        "fps": 0,
        "inference": 0,
        "cpu": 0,
        "ram": 0,
        "temp": 0,
        "detections": 0,
        "persons": 0,
        "confidence": None,

        "frames": 0,
        "avg_fps": 0,
        "avg_inf": 0,
        "avg_cpu": 0,
        "avg_ram": 0,
        "avg_temp": 0,
        "avg_conf": 0,
    })

    return JSONResponse({"success": True})
