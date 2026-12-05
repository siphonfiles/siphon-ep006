"""LongCat 720p jobs for the two Thomas lines of the ep. 006 Short (canonical grey sweater reference).
Usage: python3 shorts/ep006/make_clip_inputs.py <voice_dir>"""
import json, os, sys
import numpy as np
from scipy.io import wavfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "sound"))
from teaser_mix import load_voice  # noqa: E402
from sting_design import SR  # noqa: E402
LEAD, LEN = 0.3, 5.0
PROMPT = ("A British man in his early forties with short dark brown hair and light stubble, wearing a charcoal-grey "
          "crew-neck sweater, sits at a wooden desk in a dim investigation office and speaks calmly and clearly to "
          "the camera. His hands rest still and relaxed on the folder on the desk. Subtle natural head movements, "
          "steady eye contact, occasional natural blinks. Static locked-off camera, soft frontal light, realistic skin texture.")
lines = {x["id"]: x["text"] for x in json.load(open(os.path.join(ROOT, "shorts", "ep006", "short_lines.json")))}
out = os.path.join(ROOT, "shorts", "ep006", "clips_in"); os.makedirs(out, exist_ok=True)
names = []
for i in ["s1", "s2"]:
    a = np.concatenate([np.zeros(int(LEAD * SR)), load_voice(os.path.join(sys.argv[1], i + ".wav"))])
    assert len(a) <= LEN * SR, i
    a = np.concatenate([a, np.zeros(int(LEN * SR) - len(a))]) * 0.89
    n = f"thomas_short6_{i}"; wav = os.path.join(out, n + ".wav")
    wavfile.write(wav, SR, (a * 32767).astype(np.int16))
    job = dict(name=n + "_720p", image="presenter/reference/thomas_ref_v1_centered_1920x1080.png",
               audio=os.path.relpath(wav, ROOT), line=lines[i], prompt=PROMPT, resolution="720p", seed=42,
               vocal_mode="Clean speech (fast)", acceleration="DBCache faster", note="ep. 006 Short; 720p only (rule 18d)")
    json.dump(job, open(os.path.join(out, n + ".json"), "w"), indent=1); names.append(os.path.relpath(os.path.join(out, n + ".json"), ROOT))
print(",".join(names))
