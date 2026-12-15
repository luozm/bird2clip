"""The front page's two hero loops: the before, then the after, in one tile. Each file is encoded
once, straight from the masters (the source and the finished clip), so nothing is re-compressed.

  python3 dev/hero.py video BEFORE.mp4 AFTER.mp4 OUT --crop 1080:1440:1380:420
  python3 dev/hero.py burst JPEG_FOLDER AFTER.mp4 OUT

video: BEFORE is the camera's video, cropped to the lock's window (--crop W:H:X:Y), shaking as shot.
burst: BEFORE is the camera's JPEGs of the burst (make.py's WORK/burst/jpg), played at 30 fps, the
whole 3:2 frame over a blurred fill. AFTER is the delivered clip, 3:4, made by make.py as it is now.

Writes OUT/hero_<kind>.mp4 for the guide (720x960, 30 fps: a 370 px tile on a 2x screen) and
OUT/hero_<kind>_en.webp, _zh.webp for the READMEs (shown 360 px wide). The burst loop is 720x960 at
30 fps (a sky costs little); the video loop 540x720 at 12 fps, since every frame of moss and leaves
is detail and 720x960 at q80 came to 23 MB. Every frame carries the ©; the README loops also say
which half is playing, as a README cannot run the guide's label script. Writes only into OUT.
Needs ffmpeg, cwebp and webpmux (brew install ffmpeg webp)."""
import argparse, json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

C = "© 2026 Zhimeng Luo"
FONT = {"en": "/System/Library/Fonts/SFNS.ttf", "zh": "/System/Library/Fonts/Hiragino Sans GB.ttc"}
# the guide's tile labels, word for word (assets/guide/index.html)
LABELS = {("video", "en"): ("Shaky video", "Steady clip"), ("video", "zh"): ("手持原片", "稳定后"),
          ("burst", "en"): ("RAW burst, as shot", "Smooth clip"), ("burst", "zh"): ("连拍原片", "成片")}
LOOP = {"burst": ("720:960", 30, 80), "video": ("540:720", 12, 75)}   # README loop: size, fps, WebP quality
W, H = 720, 960


def seconds(p: str) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", p],
                         capture_output=True, text=True, check=True).stdout
    return float(json.loads(out)["format"]["duration"])


def text(tmp: str, s: str, name: str) -> str:
    p = os.path.join(tmp, name + ".txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)
    return p


def build(a, tmp: str) -> None:
    size, fps, quality = LOOP[a.kind]
    size, fps, quality = a.size or size, a.fps or fps, a.quality or quality
    if a.kind == "burst":
        jpgs = sorted(f for f in os.listdir(a.before) if f.lower().endswith((".jpg", ".jpeg")))
        lst = os.path.join(tmp, "before.ffconcat")
        with open(lst, "w") as f:
            f.write("ffconcat version 1.0\n" + "".join(
                f"file '{os.path.join(os.path.abspath(a.before), j)}'\nduration {1 / 30:.6f}\n" for j in jpgs))
        before_in = ["-f", "concat", "-safe", "0", "-i", lst]
        split = len(jpgs) / 30
        before = (f"[0:v]fps=30,scale=-2:{H}:flags=lanczos,split[s0][s1];[s0]boxblur=24:2,crop={W}:{H},"
                  f"eq=brightness=0.04:saturation=0.8[bg];[s1]scale={W}:-2:flags=lanczos[fg];"
                  f"[bg][fg]overlay=0:(H-h)/2,setsar=1,format=yuv420p,setpts=PTS-STARTPTS[a]")
    else:
        before_in = ["-i", a.before]
        split = seconds(a.before)
        before = f"[0:v]crop={a.crop},scale={W}:{H}:flags=lanczos,fps=30,setsar=1,format=yuv420p,setpts=PTS-STARTPTS[a]"
    after = f"[1:v]scale={W}:{H}:flags=lanczos,fps=30,setsar=1,format=yuv420p,setpts=PTS-STARTPTS[b]"

    fs, m = round(H * .03), round(H * .02)
    mark = (f"drawtext=fontfile={FONT['en']}:textfile={text(tmp, C, 'c')}:fontsize={fs}:fontcolor=white@0.8:"
            f"shadowcolor=black@0.55:shadowx=1:shadowy=1:x=w-tw-{m}:y=h-th-{m}")
    graph = f"{before};{after};[a][b]concat=n=2:v=1[ab];[ab]{mark}"
    base = ["ffmpeg", "-v", "error", "-y", *before_in, "-i", a.after]

    mp4 = os.path.join(a.out, f"hero_{a.kind}.mp4")
    subprocess.run([*base, "-filter_complex", graph + "[v]", "-map", "[v]", "-an", "-c:v", "libx264", "-crf", str(a.crf),
                    "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                    "-metadata", f"copyright={C}", "-metadata", "artist=Zhimeng Luo", mp4], check=True)
    print(f"{mp4}: {os.path.getsize(mp4) / 1e6:.1f} MB; the before is {split:.2f} s (the guide's data-split)")

    lf, lm, lb = round(H * 23 / 480), round(H * 14 / 480), round(H * 8 / 480)
    for lang in ("en", "zh"):
        t0, t1 = LABELS[(a.kind, lang)]
        lab = ",".join(f"drawtext=fontfile='{FONT[lang]}':textfile={text(tmp, t, f'{lang}{i}')}:enable='{cond}':"
                       f"x={lm}:y={lm}:fontsize={lf}:fontcolor=white:box=1:boxcolor={col}:boxborderw={lb}"
                       for i, (t, cond, col) in enumerate([(t0, f"lt(t,{split:.4f})", "black@0.55"),
                                                           (t1, f"gte(t,{split:.4f})", "0x2f6b45@0.92")]))
        # Each frame drawn losslessly, encoded whole by cwebp, then put together by webpmux. An
        # animation encoder (ffmpeg's, or img2webp's) codes a frame against the one before, which
        # left a patchwork of 16 px blocks in a smooth sky; whole frames have none.
        frames = os.path.join(tmp, lang)
        os.makedirs(frames)
        subprocess.run([*base, "-filter_complex", f"{graph},{lab},fps={fps},scale={size}:flags=lanczos[v]", "-map", "[v]",
                        os.path.join(frames, "%04d.png")], check=True)
        pngs = sorted(os.path.join(frames, p) for p in os.listdir(frames))
        with ThreadPoolExecutor(os.cpu_count()) as ex:
            list(ex.map(lambda p: subprocess.run(["cwebp", "-quiet", "-preset", "photo", "-q", str(quality), "-m", "6",
                                                  "-sharp_yuv", p, "-o", p[:-4] + ".webp"], check=True), pngs))
        d = round(1000 / fps)
        webp = os.path.join(a.out, f"hero_{a.kind}_{lang}.webp")
        subprocess.run(["webpmux", *(x for p in pngs for x in ("-frame", p[:-4] + ".webp", f"+{d}+0+0+0-b")),
                        "-loop", "0", "-o", webp], check=True, capture_output=True)
        print(f"{webp}: {os.path.getsize(webp) / 1e6:.1f} MB, {size} at {fps:g} fps, q{quality:g}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", choices=["video", "burst"])
    ap.add_argument("before")
    ap.add_argument("after")
    ap.add_argument("out")
    ap.add_argument("--crop", help="video: the lock's window in the source, W:H:X:Y")
    ap.add_argument("--size", help="README loop size W:H (default 720:960 burst, 540:720 video)")
    ap.add_argument("--fps", type=float, help="README loop frame rate (default 30 burst, 12 video)")
    ap.add_argument("--quality", type=float, help="README loop WebP quality (default 80 burst, 75 video)")
    ap.add_argument("--crf", type=int, default=24, help="guide video, x264 CRF (default 24)")
    a = ap.parse_args()
    if a.kind == "video" and not a.crop:
        sys.exit("video needs --crop W:H:X:Y (the lock's window)")
    os.makedirs(a.out, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        build(a, tmp)


if __name__ == "__main__":
    main()
