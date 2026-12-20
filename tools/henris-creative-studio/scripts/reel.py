"""Maqueta vertical local y comprobación técnica. Requiere FFmpeg y FFprobe."""
import argparse
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path


def run(*args, cwd=None):
    return subprocess.run(args, cwd=cwd, check=True, stdout=subprocess.PIPE,
                          encoding="utf-8").stdout


def inspect(path):
    return json.loads(run("ffprobe", "-v", "error", "-show_streams",
                          "-show_format", "-of", "json", path))


def verify(path, expected=None):
    meta = inspect(path)
    video = next(s for s in meta["streams"] if s["codec_type"] == "video")
    seconds = float(video["duration"] if "duration" in video else meta["format"]["duration"])
    audio = [s["codec_name"] for s in meta["streams"] if s["codec_type"] == "audio"]
    print(json.dumps({**{k: video.get(k) for k in ("width", "height", "codec_name",
                      "pix_fmt", "avg_frame_rate", "nb_frames")}, "seconds": seconds,
                      "audio": audio}))
    run("ffmpeg", "-v", "error", "-xerror", "-i", path, "-map", "0:v:0",
        "-map", "0:a?", "-f", "null", "-")
    if (video["width"], video["height"]) != (1080, 1920):
        raise ValueError("El lienzo debe medir 1080 × 1920")
    if expected and (abs(seconds - expected) > 0.04 or video["codec_name"] != "h264"
                     or int(video["nb_frames"]) != expected * 30):
        raise ValueError("Duración, fotogramas o códec inesperados")
    print("Decodificación completa correcta. Falta control visual y de sonido.")


def render(a):
    source, out = a.foto.resolve(strict=True), a.salida.absolute()
    if out.exists() or out.is_symlink() or out.suffix.lower() != ".mp4":
        raise ValueError("Elegí un MP4 nuevo")
    if source.suffix.lower() not in (".jpg", ".jpeg", ".png"):
        raise ValueError("Usá una fotografía JPG o PNG")
    if not all(re.fullmatch("[0-9a-fA-F]{6}", c) for c in (a.fondo, a.tinta)):
        raise ValueError("Usá seis dígitos hexadecimales por color")
    frames = a.segundos * 30
    # El zoom máximo deja la obra entera dentro del área central.
    zoom = {"acercar": "1.00+0.08*u", "alejar": "1.08-0.08*u",
            "fijo": "1"}[a.movimiento].replace("u", f"(1-cos(PI*on/{frames-1}))/2")
    filters = [
        "scale=1664:1960:force_original_aspect_ratio=decrease:flags=lanczos",
        "setsar=1", "format=gbrp",
        f"pad=2160:3840:(ow-iw)/2:(oh-ih)/2:color=0x{a.fondo}",
        f"zoompan=z='{zoom}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={frames}:s=1080x1920:fps=30",
        "setsar=1"
    ]
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        folder = Path(tmp)
        for key, text, y, size, face, alpha in [
            ("titulo", a.titulo, 330, 58, a.serif, "1"),
            ("cierre", a.cierre, 1570, 42, a.sans, f"clip((t-{a.segundos*0.52})/0.45,0,1)")]:
            if not text:
                continue
            from PIL import ImageFont
            font = Path(face).resolve(strict=True)
            while size >= 34 and ImageFont.truetype(str(font), size).getlength(text) > 850:
                size -= 1
            if size < 34 or len(text.splitlines()) != 1:
                raise ValueError(f"Acortá el texto de {key}")
            shutil.copyfile(font, folder / f"{key}.ttf")
            (folder / f"{key}.txt").write_text(text, encoding="utf8")
            filters.append(f"drawtext=fontfile={key}.ttf:textfile={key}.txt:expansion=none:"
                           f"fontcolor=0x{a.tinta}:fontsize={size}:x=(w-tw)/2:y={y}-th/2:alpha='{alpha}'")
        draft = folder / "draft.mp4"
        run("ffmpeg", "-v", "error", "-nostdin", "-n", "-f", "image2", "-pattern_type",
            "none", "-i", source, "-vf", ",".join(filters), "-frames:v", str(frames),
            "-map_metadata", "-1", "-an", "-c:v", "libx264", "-crf", "16", "-preset",
            "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", draft, cwd=tmp)
        verify(draft, a.segundos)
        with draft.open("rb") as src, out.open("xb") as dest:
            shutil.copyfileobj(src, dest)
        print(out)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="mode", required=True)
    check = sub.add_parser("verificar")
    check.add_argument("video", type=Path)
    make = sub.add_parser("crear")
    make.add_argument("foto", type=Path)
    make.add_argument("salida", type=Path)
    make.add_argument("--segundos", type=int, default=8, choices=range(4, 31))
    make.add_argument("--movimiento", choices=["acercar", "alejar", "fijo"], default="alejar")
    make.add_argument("--titulo", default="")
    make.add_argument("--cierre", default="")
    make.add_argument("--serif", default="C:/Windows/Fonts/georgia.ttf")
    make.add_argument("--sans", default="C:/Windows/Fonts/arial.ttf")
    make.add_argument("--fondo", default="F4F1E9")
    make.add_argument("--tinta", default="252822")
    args = p.parse_args()
    try:
        if args.mode == "crear":
            render(args)
        else:
            verify(args.video.resolve(strict=True))
    except (ValueError, OSError, KeyError, StopIteration, subprocess.CalledProcessError, ImportError) as e:
        p.exit(1, f"No se completó el proceso. {e or 'Falta una pista de video'}\n")
