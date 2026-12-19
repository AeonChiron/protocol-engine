"""Get a transcript the Lasso way, with [mm:ss] at the start of each paragraph so quotes.py can check positions.

    python -I _tools/fetch_transcript.py LINK OUT.md          (YouTube, TikTok, X... anything yt-dlp reads)
    python -I _tools/fetch_transcript.py AUDIO.mp3 OUT.md --url URL --title TITLE --date YYYY-MM-DD

Same rules as Seed's Lasso app (Lasso.cs, StartTranscript / ChooseLanguage / CaptionsToText):
read the video's details once (-J); pick ONE caption track: English by the creator > English automatic
(en-orig, then en) > the video's own language (creator, then -orig, then auto) > any -orig > any creator
track; never a machine translation; strip tags and the repeated lines of automatic captions; paragraphs of
about 450-900 characters ending at a sentence. Differences from Lasso, on purpose: the file is saved (packs
need it) and each paragraph keeps its start time. When a video has no captions, or the input is an audio
file, it falls back to speech-to-text (faster-whisper small.en on CPU), marked as such in the header.
Needs: yt-dlp on PATH for links; faster-whisper only for the fallback. Exit 1 on failure.
"""
import html, json, re, subprocess, sys, tempfile, time
from pathlib import Path


def best(keys, lang):
    if lang in keys:
        return lang
    for k in keys:
        lk = k.lower()
        if lk.startswith(lang + "-") or lk.startswith(lang + "_") or (lang == "en" and (lk == "eng" or lk.startswith(("eng-", "eng_")))):
            return k
    return None


def choose_language(video_lang, manual, auto):
    """Lasso's ChooseLanguage. Returns (code, is_auto) or (None, False)."""
    vl = re.split(r"[-_]", (video_lang or "").lower())[0]
    pick = best(manual, "en")
    if pick:
        return pick, False
    for k in ("en-orig", "en"):
        if k in auto:
            return k, True
    if vl:
        pick = best(manual, vl)
        if pick:
            return pick, False
        for k in (vl + "-orig", vl):
            if k in auto:
                return k, True
    for k in auto:
        if k.endswith("-orig"):
            return k, True
    for k in manual:
        if k != "live_chat":
            return k, False
    return None, False


def secs(t):
    p = t.replace(",", ".").split(":")
    p = [0.0] * (3 - len(p)) + [float(x) for x in p]
    return p[0] * 3600 + p[1] * 60 + p[2]


def cues(raw):
    """(start_seconds, line) pairs from a .vtt or .srt file, cleaned the way CaptionsToText cleans them."""
    out, start, skip, last = [], 0.0, False, None
    for line in raw.replace("\r", "").split("\n"):
        line = line.strip()
        if not line:
            skip = False
            continue
        if skip or line.startswith(("WEBVTT", "Kind:", "Language:")):
            continue
        if line.startswith("NOTE") or line in ("STYLE", "REGION"):
            skip = True
            continue
        if "-->" in line:
            start = secs(line.split("-->")[0].strip().split(" ")[0])
            continue
        if re.fullmatch(r"\d+", line):
            continue
        line = re.sub(r"<[^>]*>", "", line)
        line = html.unescape(line).replace("\u00a0", " ")
        line = re.sub(r"\s+", " ", line).strip()
        if not line or line == last:
            continue
        last = line
        out.append((start, line))
    return out


def paragraphs(pieces):
    """Lasso's paragraph rule (break after ~450 chars at a sentence end, or at 900), keeping each start time."""
    paras, cur, t0, run = [], [], None, 0
    for t, text in pieces:
        if t0 is None:
            t0 = t
        cur.append(text)
        run += len(text) + 1
        if (run > 450 and text.rstrip()[-1:] in ".?!") or run > 900:
            paras.append((t0, " ".join(cur)))
            cur, t0, run = [], None, 0
    if cur:
        paras.append((t0, " ".join(cur)))
    return paras


def stamp(t):
    t = int(t)
    return f"[{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}]" if t >= 3600 else f"[{t // 60:02d}:{t % 60:02d}]"


def whisper(audio):
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    # decode with ffmpeg ourselves: some PyAV versions break faster-whisper's own loader (seen 2026-12-19)
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    segs, info = m.transcribe(np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0, language="en", vad_filter=True, beam_size=1)
    return [(s.start, s.text.strip()) for s in segs], info.duration


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 1
    src, out = argv[1], Path(argv[2])
    opt = dict(zip(argv[3::2], argv[4::2]))
    meta = {"url": opt.get("--url", src), "title": opt.get("--title", ""), "date": opt.get("--date", ""), "duration": None}
    tmp = Path(tempfile.mkdtemp())
    if Path(src).is_file():
        pieces, meta["duration"] = whisper(src)
        method = "speech-to-text: faster-whisper small.en (check names and numbers against the audio)"
    else:
        info_file = tmp / "info.json"
        with open(info_file, "w") as f:
            r = subprocess.run(["yt-dlp", "--no-playlist", "--skip-download", "--no-write-comments", "-J", src], stdout=f, stderr=subprocess.PIPE, text=True)
        if r.returncode:
            print("fail: could not read the video:", r.stderr.strip()[-300:])
            return 1
        info = json.loads(info_file.read_text())
        meta.update(url=info.get("webpage_url", src), title=info.get("title", ""), duration=info.get("duration"),
                    date=info.get("upload_date", "") and f"{info['upload_date'][:4]}-{info['upload_date'][4:6]}-{info['upload_date'][6:]}",
                    channel=info.get("channel") or info.get("uploader", ""))
        manual = [k for k in (info.get("subtitles") or {})]
        auto = [k for k in (info.get("automatic_captions") or {})]
        lang, is_auto = choose_language(info.get("language"), manual, auto)
        if lang:
            subprocess.run(["yt-dlp", "--load-info-json", str(info_file), "--skip-download",
                            "--write-auto-subs" if is_auto else "--write-subs", "--sub-langs", lang,
                            "--sub-format", "vtt/srt/best", "-o", str(tmp / "cap.%(ext)s")], capture_output=True, text=True)
            files = [p for p in tmp.iterdir() if p.suffix in (".vtt", ".srt")]
            if not files:
                print("fail: the caption track was chosen but not saved")
                return 1
            pieces = cues(files[0].read_text(encoding="utf-8", errors="ignore"))
            method = f"captions: {lang} ({'automatic' if is_auto else 'by the creator'}), chosen the Lasso way"
        else:
            r = subprocess.run(["yt-dlp", "--load-info-json", str(info_file), "-x", "--audio-format", "mp3", "-o", str(tmp / "audio.%(ext)s")], capture_output=True, text=True)
            audio = next(tmp.glob("audio.*"), None)
            if r.returncode or not audio:
                print("fail: no captions and the audio could not be downloaded")
                return 1
            pieces, _ = whisper(audio)
            method = "speech-to-text: faster-whisper small.en (no captions on the video; check names and numbers)"
    paras = paragraphs(pieces)
    dur = meta["duration"]
    head = [f"# {meta['title'] or out.stem}", "",
            f"Source: {meta['url']}", f"Channel: {meta.get('channel', '')}".rstrip(": "),
            f"Published: {meta['date'] or 'unknown'}", f"Length: {stamp(dur) if dur else 'unknown'}",
            f"Transcript: {method}", f"Fetched: {time.strftime('%Y-%m-%d')}",
            "Speakers: not attributed; the pack's qa/ step attributes turns.", ""]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(h for h in head if h != "Channel") + "\n" + "\n\n".join(f"{stamp(t)} {p}" for t, p in paras) + "\n", encoding="utf-8")
    print(f"saved {out}: {len(paras)} paragraphs; {method}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
