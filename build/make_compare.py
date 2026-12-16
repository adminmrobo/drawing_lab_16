# -*- coding: utf-8 -*-
"""10부(옛 9부) 도구 비교 꾸러미 — 같은 요청 5장을 로컬 Qwen·GPT API·제미나이 API·Genspark 네 곳에 똑같이 넣는다.
python3 build/make_compare.py <qwen_local.py> <gpt pack_jobs.py>"""
import json, os, sys, zipfile, subprocess, shutil, io, re
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QL, GP = sys.argv[1], sys.argv[2]
KEYS = ["g34", "m1_1a", "m2_1b", "m5_2a", "cover_01"]   # 갤러리 편집 · 셀 A · 한 가지 바꾼 B · 여러 명 · 픽셀 표지
SIZE = {"2:3": "1024x1536", "16:9": "1536x1024", "1:1": "1024x1024"}
# 1) 로컬 3회차와 같은 문장을 공통 요청으로 쓴다(로컬 꾸러미를 만들어 그 jobs에서 꺼냄)
tmp = os.path.join(ROOT, "build", "cmp_tmp"); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
env = dict(os.environ, REDO="g34,m1_1a,m2_1b")
subprocess.run([sys.executable, os.path.join(ROOT, "build", "make_local.py"), QL], env=env, check=True, stdout=subprocess.DEVNULL)
zl = [f for f in os.listdir(os.path.join(ROOT, "docs")) if "로컬다시_3장" in f][0]
with zipfile.ZipFile(os.path.join(ROOT, "docs", zl)) as z:
    local = {j["key"]: j for j in map(json.loads, z.read("qwen_jobs/jobs.jsonl").decode().splitlines())}
    for n in z.namelist():
        if n.startswith("qwen_jobs/refs/") and not n.endswith("/"):
            open(os.path.join(tmp, os.path.basename(n)), "wb").write(z.read(n))
os.remove(os.path.join(ROOT, "docs", zl))
gem = {j["key"]: j for j in map(json.loads, open(os.path.join(ROOT, "build", "gemini", "jobs.jsonl"), encoding="utf-8"))}
from qwen_local import LOCAL_MARK  # noqa: E402
def strip_local(p):   # 로컬 전용 줄(글자 막기)은 로컬 꾸러미에서만 붙는다
    return "\n".join(l for l in p.split("\n") if not l.startswith(LOCAL_MARK))
common = []
for k in KEYS:
    if k in local:
        j = local[k]; refs = [os.path.basename(r) for r in j["refs"]]; size = j["size"]; prompt = strip_local(j["prompt"])
    else:
        j = gem[k]; refs = [os.path.basename(r) for r in j["refs"]]; size = SIZE[j["aspect"]]; prompt = j["prompt"]
        for r in j["refs"]:
            src = os.path.join(ROOT, "build", "gemini", r) if r.startswith("src/") else os.path.join(ROOT, "assets", "refs", os.path.basename(r))
            im = Image.open(src); im.thumbnail((1024, 1024)); im.convert("RGB").save(os.path.join(tmp, os.path.basename(r))) if r.endswith(".jpg") else im.save(os.path.join(tmp, os.path.basename(r)))
    common.append(dict(key=k, size=size, refs=refs, prompt=prompt, keep=k.startswith("g")))
json.dump(common, open(os.path.join(ROOT, "build", "compare_jobs.json"), "w"), ensure_ascii=False, indent=1)
D = os.path.join(ROOT, "docs"); T = "drawing_lab_16_9부_도구비교"
def addrefs(z, pre, refs):
    for r in sorted(set(refs)): z.write(os.path.join(tmp, r), pre + r)
allrefs = [r for c in common for r in c["refs"]]
# 2) 로컬 Qwen-Image-2.1
sys.path.insert(0, os.path.dirname(QL))
from qwen_local import TEXT_FREE  # noqa: E402
with zipfile.ZipFile(os.path.join(D, f"{T}_로컬_5장.zip"), "w", zipfile.ZIP_DEFLATED) as z:
    jobs = []
    for c in common:
        first, _, rest = c["prompt"].partition("\n")
        o = dict(key=c["key"], size=c["size"], refs=["refs/" + r for r in c["refs"]], prompt=first + "\n" + LOCAL_MARK + " " + TEXT_FREE + "\n" + rest, engine="qwen-local")
        if c["keep"]: o["keep_ref_size"] = True
        jobs.append(o)
    z.writestr("qwen_jobs/jobs.jsonl", "".join(json.dumps(j, ensure_ascii=False) + "\n" for j in jobs)); z.write(QL, "qwen_jobs/qwen_local.py"); addrefs(z, "qwen_jobs/refs/", allrefs)
    z.writestr("qwen_jobs/README.txt", "9부 도구 비교 — 로컬 Qwen-Image-2.1 (5장)\n창 1: conda activate D:\\users\\mrobo\\comfyui21 → cd /d I:\\AI\\ComfyUI_21 → python main.py --listen 127.0.0.1 --port 8189\n창 2: conda activate D:\\users\\mrobo\\comfyui21 → cd /d <푼 폴더>\\qwen_jobs → python qwen_local.py --variants 1 --upscale 0 --seed 1234\n결과 out_21 폴더를 zip으로 보내 주세요. 네 도구 모두 후보 1장씩만 만듭니다(비교를 같게).\n")
# 3) GPT API
g = os.path.join(tmp, "gpt"); os.makedirs(g)
for r in set(allrefs): shutil.copy(os.path.join(tmp, r), os.path.join(g, r))
open(os.path.join(g, "jobs.jsonl"), "w").write("".join(json.dumps(dict(key=c["key"], size=c["size"], refs=["refs/" + r for r in c["refs"]], prompt=c["prompt"], page="10_tools.html", part="9부 도구 비교", alt=c["key"]), ensure_ascii=False) + "\n" for c in common))
subprocess.run([sys.executable, GP, os.path.join(g, "jobs.jsonl"), g, os.path.join(D, f"{T}_GPT_5장.zip"), "--title", "drawing_lab_16 9부 도구 비교 — GPT 이미지 API 5장"], check=True)
# 4) 제미나이 API (gemini-3-pro-image)
with zipfile.ZipFile(os.path.join(D, f"{T}_제미나이_5장.zip"), "w", zipfile.ZIP_DEFLATED) as z:
    asp = {v: k for k, v in SIZE.items()}
    z.writestr("gemini_jobs/jobs.jsonl", "".join(json.dumps(dict(key=c["key"], aspect=asp[c["size"]], refs=["refs/" + r for r in c["refs"]], prompt=c["prompt"]), ensure_ascii=False) + "\n" for c in common))
    z.write(os.path.join(ROOT, "build", "gemini", "gemini_images.py"), "gemini_jobs/gemini_images.py"); addrefs(z, "gemini_jobs/refs/", allrefs)
    z.writestr("gemini_jobs/README.txt", "9부 도구 비교 — 제미나이 이미지 API (gemini-3-pro-image, 5장)\nconda activate gemini → set GEMINI_API_KEY=키값 → cd /d <푼 폴더>\\gemini_jobs → python gemini_images.py\n결과 out 폴더와 log.csv를 zip으로 보내 주세요.\n")
# 5) Genspark (대화 하나에 요청문 파일 하나)
md = ["# 9부 도구 비교 — Genspark 요청문 (5장)", "", "Genspark에서 **그림마다 새 대화**를 열고, 적힌 참고 그림을 순서대로 첨부한 뒤 프롬프트를 그대로 붙여 넣으세요. 결과는 키 이름(예: g34.png)으로 저장해 zip으로 보내 주세요.", ""]
for c in common:
    md += [f"## {c['key']}.png", f"- 크기: {c['size']}", f"- 첨부(순서대로): {', '.join(c['refs'])}", "", "```", c["prompt"], "```", ""]
with zipfile.ZipFile(os.path.join(D, f"{T}_Genspark_5장.zip"), "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("genspark/요청문.md", "\n".join(md)); addrefs(z, "genspark/refs/", allrefs)
shutil.rmtree(tmp)
print("ok", [c["key"] for c in common])
