# -*- coding: utf-8 -*-
"""로컬 Qwen(Qwen-Image-2.1) 작업 꾸러미 — build/gemini/jobs.jsonl을 로컬용으로 바꿔 묶는다. python3 build/make_local.py <qwen_local.py 경로>"""
import json, os, sys, zipfile, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QL = sys.argv[1] if len(sys.argv) > 1 else "qwen_local.py"
sys.path.insert(0, os.path.dirname(QL))
from qwen_local import LOCAL_MARK, TEXT_FREE
SIZE = {"2:3": "1024x1536", "16:9": "1536x1024", "1:1": "1024x1024"}
MULTI = {"cover_index", "cover_01", "cover_02", "cover_03", "cover_04", "cover_05", "m5_2a", "m5_2b", "g118", "g263"}  # 여러 명 → GPT·Genspark
NEW = os.environ.get("NEW")   # 2차로 받은 그림(g54~)만 묶는다
jobs, gpt = [], []
ROT = [0]
NSRC = len(glob.glob(os.path.join(ROOT, "build", "gemini", "src", "src_*.jpg")))
for l in open(os.path.join(ROOT, "build", "gemini", "jobs.jsonl"), encoding="utf-8"):
    j = json.loads(l)
    if j["key"] in MULTI:
        gr = ["refs/" + r[4:] if r.startswith("src/") else r for r in j["refs"]]
        gpt.append(dict(key=j["key"], size=SIZE[j["aspect"]], refs=gr, prompt=j["prompt"], page=j["page"], part=j["part"], alt=j["alt"], engine="gpt"))
        continue
    refs = []
    for r in j["refs"]:
        if r.startswith("src/"):
            refs.append("refs/" + r[4:]); continue
        c = os.path.basename(r).split("_")[0]
        if r.startswith("refs/") and c in ("haru", "sia", "moa"):   # 로컬 전용 참고 그림(전신·얼굴)으로 바꾼다 — 설정 시트는 쓰지 않음
            for q in (f"refs/{c}_full.png", f"refs/{c}_face.png"):
                if q not in refs: refs.append(q)
            continue
        refs.append(r)
    # 그래픽 메모리 16GB: 화풍 견본은 2장까지만(받은 그림 전부를 그림마다 다른 2장으로 돌려 씀)
    srcs = [r for r in refs if r.startswith("refs/src_")]
    if not j["key"].startswith("g") and srcs:
        for r in srcs: refs.remove(r)
        refs += [f"refs/src_{(ROT[0] + k) % NSRC + 1:02d}.jpg" for k in range(2)]; ROT[0] += 2
    pj = j["prompt"].replace("The LAST FOUR attached pictures are ART-STYLE references only", "The LAST TWO attached pictures are ART-STYLE references only").replace("match the last four pictures", "match the last two pictures").replace("Picture 2 is the character design reference", "Pictures 2 and 3 are the character design references (full body and face)").replace("Picture 2 confirms the character design", "Pictures 2 and 3 confirm the character design")
    first, _, rest = pj.partition("\n")
    p = first + "\n" + LOCAL_MARK + " " + TEXT_FREE + "\n" + rest   # 그림 번호 안내는 요청문에 이미 있으므로 자동 안내 줄은 붙이지 않음
    o = dict(key=j["key"], size=SIZE[j["aspect"]], refs=refs, prompt=p, page=j["page"], part=j["part"], alt=j["alt"], engine="qwen-local")
    if j["key"].startswith("g") or j["key"] == "m1_1b":
        o["keep_ref_size"] = True   # 바탕 그림이 있는 편집: 바탕 크기에 맞춤(잡티 방지)
    jobs.append(o)
REDO = [k for k in os.environ.get("REDO", "").split(",") if k]
def is_new(k):
    return k.startswith("g") and int(k[1:]) > 53
if NEW:
    REDO = [j["key"] for j in jobs if is_new(j["key"])]
    gpt = [g for g in gpt if is_new(g["key"])]
    for g in gpt:   # 여러 명 그림: 모두 연구실 식구로
        g["refs"] = [g["refs"][0], "refs/haru_anime_base.png", "refs/sia_anime_base.png", "refs/moa_anime_base.png"]
        g["prompt"] = g["prompt"].replace("change ONLY the character's identity into the character below. Picture 2 is the character design reference (face, hair, colors, accessories).",
            "change ONLY the people's identities: there are several women in Picture 1; from left to right they become Haru, Sia and Moa (Pictures 2, 3 and 4 are their design references: face, hair, colors). Keep every outfit as in Picture 1.")
if REDO:   # 다시 만들기·2차: 고른 키만, 갤러리는 머리 그림만 붙인다(전신 그림의 평소 옷이 따라오지 않게)
    jobs = [j for j in jobs if j["key"] in REDO]
    CLASSROOM = {"g10", "g14", "g20", "g41", "g60", "g98", "g127", "g129", "g132", "g157", "g231", "g276", "g185", "g199", "g207"}   # 사물함 복도도 학교 배경
    TEXTFIX = {"g186", "g220", "g224"}   # 받은 그림의 옷·간판·로고 글자
    MAIDSRC = {"g253"}   # 받은 그림이 메이드복
    LOWANGLE = {"g06", "g38"}
    STRONG = {
        "m1_1a": "MOST IMPORTANT: classic flat TV-anime cel style — bold clean dark lineart, exactly two flat tones of shadow with hard edges, flat colors, NO gradients, NO glow, NO light particles, NO painterly detail, simple plain background.",
        "m2_1b": "MOST IMPORTANT: the one change must be obvious at first glance — the window is covered and the room is dim; one small hard spotlight from the upper left is the only light, with sharp dark hard-edged shadows on her, on the floor and on the wall, high contrast, half of her body in deep shadow.",
        "m3_1b": "MOST IMPORTANT: the one change must be obvious at first glance — very thick bold solid black outlines (about 6 pixels wide) around her whole figure, hair, face and clothes. Same outfit as described: a plain charcoal-black dress with NO apron and no white apron.",
        "m4_1b": "MOST IMPORTANT: the one change must be obvious at first glance — her face skin is rendered like a real photograph: clearly visible skin pores, fine lines, uneven skin tone and freckle-like texture on the cheeks and nose, while her eyes and hair stay anime. This mismatch is intended.",
    }
    for j in jobs:
        first, _, rest = j["prompt"].partition("\n")
        if j["key"].startswith("g"):
            # 얼굴 그림도 목 아래(후드·가운 깃)를 잘라 낸 머리 그림만 붙인다
            j["refs"] = [r.replace("_face.png", "_head.png") for r in j["refs"] if not r.endswith("_full.png")]
            rest = rest.replace("Pictures 2 and 3 are the character design references (full body and face)", "Picture 2 is the character's HEAD reference only: face, eyes and hair")
            for w in ("adult lab assistant in her twenties", "adult intern in her twenties"):
                rest = rest.replace(w, "adult woman in her twenties")   # '연구실 조수' 낱말이 흰 가운을 부르므로 뺀다
            add = ("MOST IMPORTANT: swap only the face, eye color and hair. Keep Picture 1's outfit, pose, framing and background exactly as they are; "
                   "she wears exactly the clothes of Picture 1 — no lab coat, no white coat, no hoodie, no maid dress, no apron.")
            if j["key"] in CLASSROOM:
                add = add.replace("framing and background exactly", "framing and lighting exactly")
                add += (" Replace the ENTIRE background with a bright modern cafe: wooden cafe tables, a counter, pendant lamps and plants. "
                        "No school desks, no rows of chairs, no chalkboard, no bulletin board, no classroom windows, no lockers, no school hallway.")
            if j["key"] in MAIDSRC:
                add = add.replace("— no lab coat, no white coat, no hoodie, no maid dress, no apron.", "— keep its maid dress, white apron and headdress exactly as drawn in Picture 1.")
            if j["key"] in TEXTFIX:
                add += " Remove every letter, number, logo and sign from Picture 1: shirts, signs, posters and boards become plain surfaces with no writing at all."
            if j["key"] == "g89":
                add = ("MOST IMPORTANT: Picture 1 is a collage of many faces of the same woman. Change EVERY face in the collage, all of them, into the same character; "
                       "none of the original silver-haired faces may remain. ") + add
            if j["key"] in LOWANGLE:
                add += (" Camera: move it to eye level, horizontal, in front of her at chest height, so her skirt and legs are seen straight from the front, never from below; "
                        "her skirt covers everything as a normal knee-length view would.")
        else:
            add = STRONG.get(j["key"], "")
            if j["key"] == "m1_1a":   # 반실사 전신 그림이 화풍을 끌어오므로 머리 그림만
                j["refs"] = [r.replace("_face.png", "_head.png") for r in j["refs"] if not r.endswith("_full.png")]
        if add:
            j["prompt"] = first + "\n" + add + "\n" + rest
order = sorted(jobs, key=lambda j: (0 if j["key"] in ("m1_1a", "m1_1b", "g02", "g05", "g10", "g06", "g16") else 1))
zp = os.path.join(ROOT, "docs", f"drawing_lab_16_실사풍애니특강_로컬{'2차갤러리' if NEW else ('다시' if REDO else '작업')}_{len(jobs)}장.zip")
VAR = 2 if NEW else 3
README = f"""drawing_lab_16 실사풍 애니 특강 — 로컬 Qwen 작업 꾸러미 ({len(jobs)}장, 기본 엔진 Qwen-Image-2.1)

창 1 (ComfyUI 2.1, 닫지 않음):
    conda activate D:\\users\\mrobo\\comfyui21
    cd /d I:\\AI\\ComfyUI_21
    python main.py --listen 127.0.0.1 --port 8189
창 2 (작업):
    conda activate D:\\users\\mrobo\\comfyui21
    cd /d I:\\AI\\qwen\\qwen_jobs        (이 zip을 I:\\AI\\qwen 에 푼 폴더)
    python qwen_local.py --dry-run
    python qwen_local.py --only {",".join(o["key"] for o in order[:3])} --variants {VAR} --upscale 0      (먼저 세 장 시험)
    python qwen_local.py --variants {VAR} --upscale 0                                  (전체)
결과: out_21 폴더와 log_21.csv 를 zip으로 보내 주세요.

- 참고 그림: 연구실 식구는 로컬 전용 그림(fruitfly-lab-expressions refs/qwen_local의 전신·얼굴)만 씁니다. 설정 시트는 넣지 않았습니다.\n- 화풍: 실사에 가까운 애니(사진 아님). 실사풍 애니 그림은 인물 기준 그림을 앞에, 받은 그림 2장씩을 화풍 견본으로 맨 뒤에 붙입니다. 참고 그림은 긴 변 1024px로 줄여 넣었습니다(그래픽 메모리 절약).
- g01~: 받은 그림(refs/src_XX.jpg)을 바탕으로, 인물만 하루·시아·모아 차례로 바꿉니다(keep_ref_size). 받은 그림은 다른 사람의 작품이라 사이트·저장소에 올리지 않습니다.
- m1_1b: m1_1a 결과를 바탕으로 화풍만 바꿉니다. m1_1a가 먼저 만들어집니다.
- 여러 명이 나오는 그림(표지 6장, m5_2a·m5_2b)은 이 꾸러미에 없습니다 — GPT 꾸러미로 따로 보냅니다.
"""
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("qwen_jobs/jobs.jsonl", "".join(json.dumps(j, ensure_ascii=False) + "\n" for j in order))
    z.writestr("qwen_jobs/README.txt", README)
    z.write(QL, "qwen_jobs/qwen_local.py")
    for r in sorted({r[5:] for j in jobs for r in j["refs"] if r.startswith("refs/")}):
        if r.startswith("src_"): src = os.path.join(ROOT, "build", "gemini", "src", r)
        elif r.endswith(("_full.png", "_face.png", "_head.png")): src = os.path.join(ROOT, "build", "qwen_refs", r)
        else: src = os.path.join(ROOT, "assets", "refs", r)
        from PIL import Image
        import io
        im = Image.open(src); im.load()
        if max(im.size) > 1024:   # 참고 그림은 긴 변 1024px로 줄여 넣는다(메모리 절약)
            im.thumbnail((1024, 1024))
        buf = io.BytesIO(); im.convert("RGB").save(buf, "JPEG" if r.endswith(".jpg") else "PNG", quality=92) if r.endswith(".jpg") else im.save(buf, "PNG")
        z.writestr("qwen_jobs/refs/" + r, buf.getvalue())
print("local jobs", len(jobs), "→", zp)
# GPT·Genspark 몫(여러 명) — gpt-image-guide pack_jobs.py로 묶는다
import shutil, subprocess
tmp = os.path.join(ROOT, "build", "gpt_tmp"); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
for r in sorted({r[5:] for j in gpt for r in j["refs"] if r.startswith("refs/")}):
    shutil.copy(os.path.join(ROOT, "build", "gemini", "src", r) if r.startswith("src_") else os.path.join(ROOT, "assets", "refs", r), os.path.join(tmp, r))
jl = os.path.join(tmp, "jobs.jsonl"); open(jl, "w", encoding="utf-8").write("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in gpt))
GP = os.environ.get("GPT_PACK")
if GP and (NEW or not REDO):
    subprocess.run([sys.executable, GP, jl, tmp, os.path.join(ROOT, "docs", f"drawing_lab_16_실사풍애니특강_GPT{'2차갤러리' if NEW else '작업'}_{len(gpt)}장.zip"), "--title", "drawing_lab_16 실사풍 애니 특강 — 여러 명 그림(표지·5부 실습 2)"], check=True)
shutil.rmtree(tmp, ignore_errors=True)
