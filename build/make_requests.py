# -*- coding: utf-8 -*-
"""제미나이 작업 꾸러미(build/gemini/jobs.jsonl + docs/*.zip) 생성 — 16 실사에 가까운 애니 특강. python3 build/make_requests.py
페이지의 A·B 프롬프트도 여기서 가져간다(이 파일이 원본). PROMPTS[키] = (파일 이름, 페이지, 쓰는 곳, 그림 설명, 프롬프트, 화풍)
화풍: 실사에 가까운 애니(사진이 아님). 수위: 프로젝트 공통 수위 기준."""
import os, csv, sys, shutil, zipfile, json
sys.path.insert(0, os.path.dirname(__file__))
from content import BASELINE, NOPHOTO, RICHWORDS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "docs", "image_requests")
TITLE = "drawing_lab_16_실사풍애니특강"

PIX = "Art style (required, always): 16-bit RPG style pixel art with clearly visible square pixels, limited palette, bold dark outline, 2–3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look.\nMatch the characters' proportions and colors of the attached reference images exactly, drawn in this same pixel-art style.\nBright daytime photo-studio mood inside the laboratory, soft natural sunlight through large windows, clean white walls, light lavender, mint and pink accents."
ANI = "Art style: high-quality anime illustration, clean confident lineart, two-tone cel shading, flat colors, natural adult proportions.\nMatch the attached reference images exactly (face shape, hair, colors, accessories)."
SEMI = "Art style: semi-realistic illustration, soft painterly shading, thin lines, realistic skin tones, natural adult proportions.\nMatch the attached reference images (hair, colors, accessories)."
RICH = "Art style: " + RICHWORDS + ".\n" + NOPHOTO + "\nMatch the attached reference images (face shape, hair, colors, accessories)."
PHOTO = "Photorealistic photograph of a real person, realistic skin texture with pores, no lineart."
REND = "Art style: glossy 3D CG game-character render, smooth subsurface-free plastic-like skin, perfect clean surfaces."
END = "\n".join(BASELINE)
ENDP = END
ENDC = "No text, no letters, no numbers, no logos, no weapons, no real brands, everyone an adult with an adult face, broadcast-safe (no nudity, no lingerie)."
SAFE = "Composition: every face and hand inside the central safe area (12% margin left and right, 10% top, 18% bottom); bottom-left corner plain and bright."
CH = {
 "haru": "Haru (adult lab assistant in her twenties, long straight pink hair with navy streaks and EXACTLY ONE thick navy streak down the CENTER of the bangs, EXACTLY TWO round hair buns on top, one small ahoge, bright BLUE eyes (not brown, not purple))",
 "sia": "Sia (adult intern in her twenties, long straight jet-black hair, no headdress, gray eyes, small silver earrings)",
 "moa": "Moa (adult intern in her twenties, long ash-beige wavy hair, EXACTLY ONE white frilled headband and ONE white ribbon over her LEFT ear (viewer's right side), amber eyes)",
 "doctor": "the Professor (adult male scientist in his thirties, dark charcoal spiky hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses, clean-shaven with no mustache, an adult man about 40)",
 "fly": "the Fruit Fly researcher (tiny cartoon fruit fly, large red compound eyes, retro dark blue helmet with a yellow-white stripe, tiny white lab coat, translucent wings)",
 "bot": "AbaBot (boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes, short antenna topped with a red-brown abacus bead, small tank treads)",
}
OUT = {"haru": "lavender hoodie with white drawstrings over a white t-shirt, light blue straight jeans, white sneakers",
       "sia": "charcoal-black long-sleeved knee-length dress with a large gray bow at the collar, black ankle boots",
       "moa": "camel cable-knit cardigan over a white blouse, red and navy plaid bow tie, beige pleated midi skirt, brown loafers",
       "doctor": "white lab coat over a black vest, white shirt and black tie"}
REFS = {"haru": ["haru_anime_base.png", "haru_sheet.png"], "sia": ["sia_anime_base.png", "sia_sheet.png"], "moa": ["moa_anime_base.png", "moa_sheet.png"],
        "doctor": ["doctor_sheet.png"], "fly": ["fruitfly_sprites_6.png"], "bot": ["jupanbot_ref_genspark_v0.png"]}
PAGE = {0: "index.html", 1: "01_history.html", 2: "02_light.html", 3: "03_contour.html", 4: "04_texture.html", 5: "05_prompt.html"}

def who(k):
    return CH[k] + (", wearing " + OUT[k] if k in OUT else "")

PROMPTS, WHO_OF = {}, {}
def add(key, page, part, alt, prompt, style, chars):
    PROMPTS[key] = (key + ".webp", page, part, alt, prompt, style)
    WHO_OF[key] = chars

def cover(key, no, alt, scene, chars, meta):
    p = f"Website top cover illustration, wide 16:9.\n{PIX}\nScene: {scene}\nCharacters:\n  " + ";\n  ".join(who(c) for c in chars) + f".\nVisual metaphor: {meta}\n{SAFE}\n{ENDC}"
    add(key, PAGE[no], f"{no}부 표지" if no else "목차 표지", alt, p, "pixel", chars)

SHOT_ARGS = {}
def shot(key, no, part, alt, ratio, style, chars, body, scene, cam="", light="", tex="", extra=""):
    SHOT_ARGS[key] = dict(no=no, ratio=ratio, style=style, chars=chars, body=body, scene=scene, cam=cam, light=light, tex=tex, extra=extra)
    st = {"anime": ANI, "semi": SEMI, "photo": PHOTO, "render": REND, "rich": RICH}[style]
    head = ("Photograph" if style == "photo" else "Illustration") + (", wide 16:9." if ratio == "16:9" else ", vertical 2:3.")
    L = [head, st] + [f"Character: {who(c)}." for c in chars] + [body, scene] + [x for x in (cam, light, tex, extra) if x] + [ENDP if style == "photo" else END]
    add(key, PAGE[no], part, alt, "\n".join(L), style, chars)

# ---------------- 표지 6장 (16비트 RPG 픽셀풍)
cover("cover_index", 0, "연구실 사진관 · 픽셀·애니·실사 세 액자 앞에 선 연구원들",
      "a cozy laboratory photo studio with a big window, a camera on a tripod and three large empty picture frames on the wall (left frame pixel-style, middle frame anime-style, right frame photo-style, all showing only a simple sphere). The researchers stand in front, the Professor points at the frames.",
      ["doctor", "haru", "sia", "moa", "fly", "bot"], "the same sphere shown three ways — from pixel to anime to photograph")
cover("cover_01", 1, "연구실 사진관 · 같은 공을 그림과 사진으로 찍어 보는 하루",
      "Haru holds a smooth peach-colored ball in front of an old wooden box camera and a modern camera on a tripod; a timeline ribbon with small icons (paint brush, computer, sparkle) runs along the wall.",
      ["haru", "doctor", "fly"], "from paintings that copied photos to computers that learned photos")
cover("cover_02", 2, "창가 조명 실험실 · 창문 빛을 받으며 반사판을 든 하루",
      "Haru stands by a large bright window holding a round white reflector disc; a ball on a wooden table shows a soft shadow on the bright side and a lighter underside from the reflector. AbaBot holds a small bare light bulb, the Fruit Fly hovers near the window.",
      ["haru", "bot", "fly"], "big soft window light versus a tiny hard bulb")
cover("cover_03", 3, "암실 촬영 스튜디오 · 가장자리 조명 앞에 선 시아",
      "Sia stands in front of a dark gray studio backdrop; a light behind her draws a thin glowing rim along her black hair. The Professor adjusts a camera lens, the Fruit Fly holds a small backlight.",
      ["sia", "doctor", "fly"], "edges drawn by light instead of lines")
cover("cover_04", 4, "옷감 실험실 · 니트 카디건을 확대경으로 살피는 모아",
      "Moa holds a large magnifying glass over the sleeve of her knit cardigan; on the table lie fabric swatches (knit, cotton, glossy leather) and a glass marble next to a tennis ball. AbaBot looks surprised at the marble.",
      ["moa", "bot", "fly"], "texture and shine reveal what something is made of")
cover("cover_05", 5, "연구실 사진관 · 모델이 된 세 연구원과 문장 카드를 든 초파리",
      "Haru, Sia and Moa pose side by side as models in front of a white studio backdrop with a camera and soft boxes; the Fruit Fly holds a stack of blank prompt cards, the Professor checks a clipboard.",
      ["haru", "sia", "moa", "fly", "doctor"], "writing a photo shoot as sentences")

# ---------------- 직접 만들어 보기 A·B 20장 (B는 A 그림을 첫 참고로 붙여 한 가지만 바꾼다)
WIN = "Scene: a bright sunlit room inside the laboratory with a large window on the left, strong sunlight streaming in with floating light particles, a light wooden floor and green plants."
CAFE = "Scene: a bright daytime cafe by a big window, sunlight streaming in, wooden tables, plants and warm pendant lamps in the background."
DARK = "Scene: a night city street with glowing out-of-focus bokeh lights and a deep blue sky."
def bshot(key, akey, no, part, alt, **over):
    """B = A와 같은 문장을 새로 그리되 한 가지만 바꾼다(편집하지 않음 — 편집은 화풍이 거의 안 바뀜)."""
    a = dict(SHOT_ARGS[akey]); a.update(over)
    shot(key, a.pop("no"), part, alt, a.pop("ratio"), a.pop("style"), a.pop("chars"), a.pop("body"), a.pop("scene"), **a)
# 1부
shot("m1_1a", 1, "1부 실습 1 A", "셀 애니 하루 — 창가 전신", "2:3", "anime", ["haru"], "Full body, standing relaxed with hands in the hoodie pocket, gentle smile, eye level.", WIN)
bshot("m1_1b", "m1_1a", 1, "1부 실습 1 B", "같은 문장에서 화풍 줄만 실사풍 애니로 바꾼 하루", style="rich")
shot("m1_2a", 1, "1부 실습 2 A", "하루 세 화풍 비교 — 픽셀·셀 애니·실사풍 애니", "16:9", "anime", ["haru"],
     "Layout: three equal vertical panels side by side, the same pose (upper body, gentle smile, facing slightly left) in each. Panel 1: 16-bit pixel art with visible square pixels. Panel 2: anime illustration with clean black lineart and two-tone cel shading. Panel 3: " + RICHWORDS + ", still clearly an anime illustration with anime eyes.",
     "Plain off-white background in every panel, the same soft light from the left, no borders between panels.")
bshot("m1_2b", "m1_2a", 1, "1부 실습 2 B", "셋째 그림에 사진 낱말을 적으면 — 실제 사진으로 넘어감",
      body="Layout: three equal vertical panels side by side, the same pose (upper body, gentle smile, facing slightly left) in each. Panel 1: 16-bit pixel art with visible square pixels. Panel 2: anime illustration with clean black lineart and two-tone cel shading. Panel 3: a photorealistic photograph of a real person dressed as the character, realistic skin texture (this shows what the word 'photorealistic' does).")
# 2부
shot("m2_1a", 2, "2부 실습 1 A", "큰 창문 빛 — 부드러운 그림자의 하루", "2:3", "rich", ["haru"], "Three-quarter body, standing by the window, looking at the viewer.", WIN,
     light="Large window light from the left, soft diffused shadows with wide gradual edges.")
bshot("m2_1b", "m2_1a", 2, "2부 실습 1 B", "같은 장면, 빛만 작은 스포트라이트로 — 또렷한 그림자", light="A single small hard spotlight from the upper left as the only light, crisp hard-edged shadows on her and on the wall.")
shot("m2_2a", 2, "2부 실습 2 A", "반사광과 접촉 그림자 — 바닥에 선 하루", "2:3", "rich", ["haru"], "Full body, standing with feet firmly on the light wooden floor, one hand on her hip.", WIN,
     light="Large window light from the left; warm light bounced from the wooden floor gently lights the undersides; soft dark contact shadows under her sneakers.")
bshot("m2_2b", "m2_2a", 2, "2부 실습 2 B", "같은 장면, 반사광·접촉 그림자 없이 — 떠 보이는 하루", light="Flat even lighting, no bounce light, no contact shadows under the shoes, no shadow on the floor.")
# 3부
shot("m3_1a", 3, "3부 실습 1 A", "가는 갈색 선 — 실사풍 애니 시아", "2:3", "rich", ["sia"], "Three-quarter body, standing beside a cafe table, looking slightly to the side.", CAFE,
     extra="Lineart: thin dark-brown lines only.")
bshot("m3_1b", "m3_1a", 3, "3부 실습 1 B", "같은 장면, 굵은 검은 윤곽선 — 스티커처럼 튀는 선", extra="Lineart: thick bold black outlines around every shape, like a cel anime sticker on top of the soft painting.")
shot("m3_2a", 3, "3부 실습 2 A", "밤 배경 · 뒤쪽 가장자리 빛으로 살린 시아의 흑발", "2:3", "rich", ["sia"], "Upper body, three-quarter view, calm expression.", DARK,
     light="Soft key light from the front left; a subtle cool rim light from behind draws a thin bright edge along her black hair and shoulders.")
bshot("m3_2b", "m3_2a", 3, "3부 실습 2 B", "같은 장면, 가장자리 빛 없이 — 배경에 녹는 흑발", light="Soft key light from the front left only; no rim light at all, so her black hair edge melts into the dark background.")
# 4부
shot("m4_1a", 4, "4부 실습 1 A", "매끈한 피부와 광택 — 모아 상반신", "2:3", "rich", ["moa"], "Head and shoulders, soft smile, looking at the viewer.", WIN,
     light="Large window light from the left.", tex="Smooth anime skin with soft glossy highlights (no skin pores); detailed glossy hair strands; soft wool knit texture on the cardigan.")
bshot("m4_1b", "m4_1a", 4, "4부 실습 1 B", "같은 장면, 피부에 모공·잔주름 — 사진 피부가 섞인 모아", tex="Realistic photographic skin texture with visible pores and fine lines on the face; detailed glossy hair strands; soft wool knit texture on the cardigan.")
shot("m4_2a", 4, "4부 실습 2 A", "옆에서 비스듬한 빛 — 니트 짜임이 살아난 카디건", "2:3", "rich", ["moa"], "Waist-up, arms gently crossed so the cardigan sleeves show, looking down at her sleeve with interest.", WIN,
     light="Low side light from the left raking across the fabric.", tex="Chunky camel cable-knit cardigan with detailed knit stitches that follow the folds of the arms.")
bshot("m4_2b", "m4_2a", 4, "4부 실습 2 B", "같은 장면, 짜임 없이 평평한 카디건 — 고무처럼 보임", light="Flat frontal light.", tex="A camel cardigan of flat smooth fabric with no knit texture at all, like rubber.")
# 5부
FULL = dict(light="Large window light from the left, warm bounce light from the wooden floor, subtle rim light.", tex="Glossy hair strands, smooth skin with soft highlights, soft cotton texture.", extra=NOPHOTO)
shot("m5_1a", 5, "5부 실습 1 A", "완성 문장 — 실사풍 애니 하루 전신", "2:3", "rich", ["haru"], "Full body, standing on a light wooden floor, one foot slightly forward, gentle smile.", "Scene: a bright room with a detailed background scenery softly blurred with depth of field.", **FULL)
add("m5_1b", PAGE[5], "5부 실습 1 B", "주판봇 문장 — 'photorealistic anime, 8k, best quality'",
    "Photorealistic anime girl, ultra realistic, 8k, best quality, masterpiece.\nCharacter: " + who("haru") + ".\nFull body, standing, gentle smile.\n" + END, "photo", ["haru"])
shot("m5_2a", 5, "5부 실습 2 A", "세 연구원 — 같은 실사풍 애니 화풍 한 장", "16:9", "rich", ["haru", "sia", "moa"],
     "Three characters side by side, full body, each standing naturally on the same light wooden floor, evenly spaced.", "Scene: a bright room with a detailed background scenery softly blurred with depth of field.", **FULL)
bshot("m5_2b", "m5_2a", 5, "5부 실습 2 B", "같은 장면, 화풍 낱말 섞기 — 화풍이 흔들림", style="anime", extra="Style words: anime, photorealistic, 3D render, cel shading, semi-realistic.")

MAKE = {
 1: [dict(title="화풍 줄 하나만 바꾸기", goal="A(셀 애니) 그림을 붙이고 화풍만 실사풍 애니로 바꾸면 빛·윤곽·질감이 한꺼번에 바뀌는지 확인합니다.", key="m1_1a", b_key="m1_1b", b_title="B — 화풍만 실사풍 애니로",
          check=[("A는 굵은 선과 두 단계 그림자, B는 가는 색선과 끊김 없는 그림자인가", "02_light.html#s1"), ("B도 애니 얼굴(큰 눈)을 지켰는가 — 사진이 되지 않았는가", "01_history.html#s4"), ("B에서도 하루의 고정값(번 두 개, 앞머리 가운데 남색 줄)이 지켜졌는가", "05_prompt.html#s4")]),
     dict(title="사진 낱말 하나의 힘", goal="세 화풍 비교에서 셋째(실사풍 애니)에만 사진 낱말을 넣으면 애니가 아니라 사진이 되는지 봅니다.", key="m1_2a", b_key="m1_2b", b_title="B — 셋째에 사진 낱말",
          check=[("A의 셋째는 선과 애니 눈이 남은 실사풍 애니인가", "01_history.html#s4"), ("B의 셋째는 선이 사라지고 피부 결이 생긴 사진인가", "04_texture.html#s1"), ("첫째·둘째는 A와 같은가", None)])],
 2: [dict(title="광원 크기 바꾸기", goal="큰 창문 빛과 작은 스포트라이트만 바꿔 그림자 가장자리 폭을 비교합니다.", key="m2_1a", b_key="m2_1b", b_title="B — 작은 스포트라이트로",
          check=[("A의 그림자 가장자리는 넓게 퍼지고, B는 또렷한가", "02_light.html#s4"), ("B의 벽에 작은 광원의 또렷한 그림자가 생겼는가", "02_light.html#s4"), ("두 그림의 자세·옷·구도가 같은가", None)]),
     dict(title="반사광과 접촉 그림자 빼기", goal="반사판·바닥 반사·접촉 그림자를 모두 빼면 인물이 떠 보이는지 확인합니다.", key="m2_2a", b_key="m2_2b", b_title="B — 반사광·접촉 그림자 없이",
          check=[("A의 신발 아래 좁고 진한 접촉 그림자가 있는가", "02_light.html#s2"), ("A의 옷 아랫면이 바닥 빛으로 살짝 밝은가", "02_light.html#s2"), ("B에서 인물이 바닥 위에 떠 보이는가", "02_light.html#s2")])],
 3: [dict(title="선 두께와 색", goal="가는 갈색 선과 굵은 검은 선만 바꿔, 부드러운 빛 위에서 선이 어떻게 보이는지 비교합니다.", key="m3_1a", b_key="m3_1b", b_title="B — 굵은 검은 선",
          check=[("A의 선이 가늘고 갈색이라 빛과 어울리는가", "03_contour.html#s1"), ("B의 선만 튀어 스티커처럼 보이는가", "03_contour.html#s1"), ("시아에게 머리 장식이 없는가(고정값)", "05_prompt.html#s4")]),
     dict(title="가장자리 빛과 윤곽선", goal="어두운 배경에서 흑발을 가장자리 빛으로 살린 사진과, 굵은 윤곽선을 그린 사진을 비교합니다.", key="m3_2a", b_key="m3_2b", b_title="B — 가장자리 빛 대신 굵은 윤곽선",
          check=[("A의 머리와 어깨 가장자리에 가는 빛 띠가 있는가", "03_contour.html#s3"), ("B는 사진 위에 펜으로 테두리를 그린 것처럼 어색한가", "03_contour.html#s1"), ("A의 빛 띠 굵기가 머리의 둥근 모양을 따라 달라지는가", "03_contour.html#s3")])],
 4: [dict(title="피부에 모공 넣기", goal="매끈한 광택 피부에 모공·잔주름을 넣으면 사진 피부가 섞여 어긋나는지 봅니다.", key="m4_1a", b_key="m4_1b", b_title="B — 모공과 잔주름",
          check=[("A의 피부는 매끈하고 광택이 부드러운가", "04_texture.html#s1"), ("B는 애니 얼굴에 사진 피부가 붙어 어색한가", "01_history.html#s4"), ("모아의 머리띠 하나와 왼쪽 귀(보는 사람의 오른쪽) 리본이 지켜졌는가", "04_texture.html#s3")]),
     dict(title="니트 짜임 빼기", goal="옆에서 비스듬한 빛과 짜임이 니트를 살리는지, 짜임을 빼면 고무처럼 되는지 봅니다.", key="m4_2a", b_key="m4_2b", b_title="B — 짜임 없이 평평하게",
          check=[("A의 소매에서 짜임마다 밝음과 그림자가 보이는가", "04_texture.html#s2"), ("A의 짜임이 팔의 주름을 따라 휘는가", "04_texture.html#s2"), ("B의 카디건이 고무나 비닐처럼 납작한가", "04_texture.html#s2")])],
 5: [dict(title="완성 문장과 주판봇 문장", goal="화풍 → 인물 → 옷 → 장면 → 빛 → 질감 → 사진 막기 → 기준 줄을 갖춘 문장과 'photorealistic anime, 8k'만 붙인 문장을 비교합니다.", key="m5_1a", b_key="m5_1b", b_title="B — 주판봇 문장",
          check=[("A는 애니 얼굴과 가는 색선이 남은 실사풍 애니인가", "05_prompt.html#s1"), ("B는 가발 쓴 코스프레 사진처럼 사진으로 넘어갔는가", "01_history.html#s4"), ("두 그림 모두 실존 인물과 닮지 않았는가", "05_prompt.html#s4")]),
     dict(title="화풍 낱말 섞기", goal="세 연구원 실사풍 애니 그림에서, 화풍 낱말을 여러 개 섞으면 어떻게 흔들리는지 봅니다.", key="m5_2a", b_key="m5_2b", b_title="B — 화풍 낱말 섞기",
          check=[("A의 세 사람이 같은 빛 방향·같은 바닥에 서 있는가", "02_light.html#s2"), ("B는 얼굴·피부·윤곽의 화풍이 사람마다, 부위마다 다른가", "05_prompt.html#s1"), ("세 사람의 고정값(하루 번·시아 장식 없음·모아 리본)이 지켜졌는가", "05_prompt.html#s4")])],
}
GROUPS = [("C01_표지1", ["cover_index", "cover_01", "cover_02"]), ("C02_표지2", ["cover_03", "cover_04", "cover_05"])] + \
         [(f"P{n}_make", [k for t in MAKE[n] for k in (t["key"], t["b_key"])]) for n in range(1, 6)]
CONV_OF = {k: g for g, ks in GROUPS for k in ks}
ATTACH_OF = {}
for g, ks in GROUPS:
    fs = []
    for k in ks:
        for c in WHO_OF[k]:
            for f in REFS.get(c, []):
                if f not in fs: fs.append(f)
    if g.startswith("C"): fs.append("pixel_style_ref_prev_cover.png")
    ATTACH_OF[g] = ", ".join("refs/" + f for f in fs)


# ---------------- 9부 — 이 그림들은 내 컴퓨터에서 (장면 그림 4장, 여러 명 → GPT)
REFS.update({"teacher": ["teacher_full.png"], "x1": ["x1_full.png"], "x2": ["x2_full.png"], "x3": ["x3_full.png"]})
TEACHER = "the Drawing Teacher (adult woman in her late thirties, dark navy bob haircut, a yellow pencil tucked behind her LEFT ear, gray work shirt with rolled-up sleeves, black trousers, a croquis sketchbook)"
XS = "X1, X2 and X3 (three adult-proportioned silhouette characters: solid dark-navy figures with small white dot eyes and no other facial features; X1 wears a small pink ribbon, X2 has a teal glint of glasses, X3 has a small yellow pom-pom)"
LOCAL_HEAD = "Illustration, wide 16:9.\n" + "Art style: " + RICHWORDS + "\n" + NOPHOTO + "\nMatch each character to the attached reference pictures exactly (face, hair, colors, outfit, fixed details); use their designs only, do not copy sheet layouts.\n"
LOCAL_SCENES = [
 ("l1_explain", "주판봇과 초파리 연구원이 서버 컴퓨터 앞에서 로컬 그림 과정을 설명하고, 작화선생이 놀라는 장면",
  ["bot", "fly", "teacher"],
  "Scene: a bright lab corner with a desktop PC tower glowing softly and two monitors that show only a soft blue glow with abstract progress bars (no writing). " + "AbaBot (boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes, short antenna topped with a red-brown abacus bead, small tank treads) points proudly at the PC tower; the Fruit Fly researcher (tiny cartoon fruit fly, large red compound eyes, retro dark blue helmet with a yellow-white stripe, tiny white lab coat, translucent wings) hovers beside the monitor explaining with one tiny arm raised. " + "On the right, " + TEACHER + " stands with wide surprised eyes, eyebrows raised, one hand over her open mouth, her sketchbook slipping under her arm."),
 ("l2_headache", "더 자세히 들으려다 머리 아파하는 작화선생, 신나게 계속 설명하는 주판봇과 초파리",
  ["bot", "fly", "teacher"],
  "Scene: the same bright lab corner with the glowing PC and blank glowing monitors. " + TEACHER + " sits on a stool leaning forward, both hands pressed to her temples, eyes squeezed shut with a pained, overwhelmed expression and a few small swirl marks above her head; her open sketchbook lies on her lap with only loose scribbled lines. " + "AbaBot (boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes, red-brown abacus bead antenna, tank treads) and the Fruit Fly researcher (tiny cartoon fruit fly, red compound eyes, dark blue helmet with a yellow-white stripe, tiny white lab coat) keep explaining enthusiastically, gesturing at the PC tower, not noticing her."),
 ("l3_escape", "설명을 피해 몰래 빠져나가는 하루·시아·모아",
  ["haru", "sia", "moa"],
  "Scene: the lab doorway seen from inside; in the far background a small glowing PC corner where a beige box robot and a tiny fruit fly are still talking. In the foreground Haru, Sia and Moa sneak toward the open door on tiptoe, crouching slightly, Haru holding a finger to her lips, Sia glancing back nervously, Moa already halfway out the door with a guilty grin. Light comedy mood."),
 ("l4_caught", "X1·X2·X3에게 붙잡혀 혼나는 하루·시아·모아",
  ["haru", "sia", "moa", "x1", "x2", "x3"],
  "Scene: just outside the lab door in a bright hallway. " + XS + " stand in a row blocking the way with arms crossed, leaning forward like stern teachers; X1 wags one finger. In front of them Haru, Sia and Moa stand in a line with heads bowed and hands clasped, apologetic sheepish faces, Moa scratching the back of her head. Light comedy mood, nobody is hurt."),
]
for k, alt, chars, scene in LOCAL_SCENES:
    who_lines = [who(c) for c in chars if c in CH]
    p = LOCAL_HEAD + scene + ("\nCharacters:\n  " + ";\n  ".join(who_lines) + "." if who_lines else "") + "\nBackground: bright, clean, white and pastel lab colors.\n" + END
    add(k, "09_local.html", "9부 장면", alt, p, "rich", chars)

# ---------------- 실사풍 애니 갤러리(받은 그림 1차 53장 + 2차 224장) (받은 그림 = 자세·구도·빛 참고, 원본은 사이트에 싣지 않음)
import glob as _glob
SRC_DIR = os.path.join(ROOT, "build", "gemini", "src")
GAL_CH = ["haru", "sia", "moa"]
GAL_OUT = ["cream cable-knit sweater, light blue straight jeans, white sneakers",
           "beige trench coat over a white turtleneck, dark slim trousers, ankle boots",
           "soft gray hoodie, black wide-leg trousers, white sneakers",
           "navy knit cardigan over a striped cotton shirt, camel midi skirt, loafers",
           "white linen shirt, olive cargo trousers, canvas sneakers",
           "lavender oversized sweatshirt, black leggings, running shoes",
           "camel wool coat, cream knit dress, brown boots",
           "denim jacket over a white t-shirt, black midi skirt, ankle boots"]
GAL = []
# 2차 갤러리(g54~) 묶음: 받은 그림의 종류로 나눈다
GROUPS = [("photo", "사진에 가까운 그림을 바탕으로", "받은 그림이 사진처럼 칠해진 경우입니다. 실사풍 애니로 옮기면서 사진으로 넘어가지 않는지 봅니다."),
          ("costume", "코스튬(팬 그림) 바탕", "잘 알려진 작품풍 의상을 재현한 팬 그림입니다. 의상은 그대로 두고 인물만 바꿨습니다."),
          ("white", "흰 배경 · 인물 중심", "배경 없이 인물만 있는 그림입니다. 빛·윤곽·질감을 인물에서만 봅니다."),
          ("scene", "배경이 있는 장면", "거리·실내·계절 배경이 있는 그림입니다. 배경 흐림과 빛이 함께 들어갑니다.")]
G_PHOTO = set(range(62, 78))   # 받은 그림 a009~a024
G_COSTUME = {a + 53 for a in (25, 26, 86, 87, 93, 94, 112, 143, 171, 186, 187, 188, 192, 195, 196, 197)}
G_WHITE = {57, 83, 86, 95, 105, 112, 118, 119, 130, 133, 134, 136, 139, 142, 146, 147, 149, 151, 152, 159, 163, 165, 167, 183, 186, 195, 196, 197, 198, 209, 214, 218, 224, 227, 230, 239, 246, 248, 249, 254, 260, 264, 265, 270}   # 테두리 밝기로 고름
def gal_group(i):
    return "photo" if i in G_PHOTO else "costume" if i in G_COSTUME else "white" if i in G_WHITE else "scene"
def _srcs():   # 번호 순서(src_9 < src_10 < src_100)
    return sorted(_glob.glob(os.path.join(SRC_DIR, "src_*.jpg")), key=lambda f: int(os.path.basename(f)[4:-4]))
def gallery():
    fs = _srcs()
    for i, f in enumerate(fs, 1):
        c = GAL_CH[(i - 1) % 3]; key = f"g{i:02d}"
        p = "\n".join([
            "Illustration, same aspect ratio as Picture 1.",
            "Picture 1 is the base image. Redraw Picture 1 keeping EVERYTHING the same — art style, pose, body angle, framing, camera angle, outfit, background, lighting and colors — and change ONLY the character's identity into the character below. Picture 2 is the character design reference (face, hair, colors, accessories).",
            f"Character: {CH[c]}. She is clearly an adult woman of about 25 with an adult face (horizontally longer eyes, a defined nose, adult jawline).",
            "Exceptions only: if the outfit in Picture 1 is a school uniform, keep it as a similar preppy school-look fashion outfit with no school emblem; if the place is a classroom, school hallway, school desk or school bag, replace it with a bright cafe or a city street; if the camera looks up under a skirt, move it to a natural angle. Everything else stays as in Picture 1.",
            NOPHOTO,
            ENDP])
        add(key, "06_gallery.html" if i <= 53 else "07_gallery2.html", f"{6 if i <= 53 else 7}부 실사 변환 {i}", f"받은 그림 {i}번에서 인물만 {CH[c].split(' (')[0]}(으)로 바꾼 그림", p, "rich", [c])
        GAL.append((key, i, c, os.path.basename(f)))
gallery()

STYLE_POOL = [f"src/{os.path.basename(f)}" for f in _srcs()]  # 받은 그림 전부(1차 53장 + 2차 224장)를 화풍 견본으로 돌려 쓴다
STYLE_N = 4  # 로컬 꾸러미에서는 앞 2장만 쓴다
_style_i = [0]
def next_style():
    out = [STYLE_POOL[(_style_i[0] + k) % len(STYLE_POOL)] for k in range(STYLE_N)]
    _style_i[0] += STYLE_N
    return out
STYLE_LINE = "The LAST FOUR attached pictures are ART-STYLE references only (all drawn in the same target style): match their rendering, line quality, eye and hair finish, color, contrast, lighting and polish. Do NOT take anything else from them — not their characters, faces, eye colors, hair, outfits, poses or backgrounds."
def wants_style(k):
    st = PROMPTS[k][5]
    return (st == "rich" or k in ("m1_2a", "m1_2b")) and not k.startswith("g")
def write_gemini():
    """제미나이 작업 꾸러미(jobs.jsonl + gemini_images.py + refs + src) — 모델 gemini-3-pro-image"""
    G = os.path.join(ROOT, "build", "gemini")
    jobs = []
    for k, (fn, page, part, alt, pr, st) in PROMPTS.items():
        aspect = "16:9" if (k.startswith("cover") or "wide 16:9" in pr.split("\n")[0]) else "2:3"
        refs = []
        pr_out = pr
        if k.startswith("g"):
            refs.append("src/" + [g for g in GAL if g[0] == k][0][3])
        if k == "m1_1b":
            refs.append("out:m1_1a")
        for c in WHO_OF[k]:
            for f in REFS.get(c, [])[: (1 if len(WHO_OF[k]) > 2 or k.startswith("g") or k == "m1_1b" else 2)]:
                if "refs/" + f not in refs: refs.append("refs/" + f)
        if wants_style(k):
            refs += next_style()
            first, rest = pr.split("\n", 1)
            who = "The first attached picture(s) define the CHARACTER: keep her face, eye color, hair color, hair buns, streaks and ahoge exactly as in those pictures."
            if k == "m1_1b":
                who = "Picture 1 is the base: redraw Picture 1 with the same character, pose, outfit, framing and room, changing ONLY the art style to match the last four pictures. Picture 2 confirms the character design (face, BLUE eyes, hair, ahoge)."
            pr_out = first + "\n" + who + "\n" + STYLE_LINE + "\n" + rest
        if k.startswith("cover"): refs.append("refs/pixel_style_ref_prev_cover.png")
        jobs.append(dict(key=k, aspect=aspect, refs=refs, prompt=pr_out, page=page, part=part, alt=alt))
    open(os.path.join(G, "jobs.jsonl"), "w", encoding="utf-8").write("\n".join(json.dumps(j, ensure_ascii=False) for j in jobs) + "\n")
    zp = os.path.join(ROOT, "docs", f"{TITLE}_제미나이작업_{len(jobs)}장.zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(G, "jobs.jsonl"), "jobs.jsonl"); z.write(os.path.join(G, "gemini_images.py"), "gemini_images.py")
        z.writestr("README.txt", README_G.format(n=len(jobs), ng=len(GAL)))
        used = {r for j in jobs for r in j["refs"] if not r.startswith("out:")}
        for r in sorted(used):
            src = os.path.join(G, r) if r.startswith("src/") else os.path.join(ROOT, "assets", r)
            z.write(src, r)
    print("gemini jobs", len(jobs), "→", zp)
    return zp

README_G = """drawing_lab_16 실사풍 애니 특강 — 제미나이 작업 꾸러미 ({n}장, 모델 gemini-3-pro-image = Nano Banana Pro)

1) 압축을 푼 폴더에서 아나콘다 프롬프트를 엽니다.
2) conda activate gemini   (없으면: conda create -n gemini python=3.11 -y  →  conda activate gemini)
3) pip install -U google-genai pillow
4) set GEMINI_API_KEY=키값
5) python gemini_images.py --dry-run      목록 확인
   python gemini_images.py --limit 2      두 장 시험
   python gemini_images.py                전체(이미 만든 그림은 건너뜀, 멈춰도 다시 실행하면 이어서)
6) out 폴더를 zip으로 묶어 보내 주세요. log.csv에 실패한 그림이 적힙니다.

그림 구성: cover_* 표지 6장(픽셀) · m*_a/b 직접 만들어 보기 20장 · g01~g{ng} 실사 변환 {ng}장.
화풍은 모두 '실사에 가까운 애니'(사진 아님). 실사풍 애니 그림에는 인물 기준 그림 뒤에 받은 그림 4장씩을 돌려 가며 화풍 견본으로 붙입니다(받은 그림 모두 사용, 화풍만 따르고 인물·옷·자세는 따르지 않음). m*b는 A와 같은 문장에서 한 가지만 바꿔 새로 그립니다.\ng01~g{ng}은 src/ 의 받은 그림에서 인물만 연구실 식구(하루·시아·모아 차례)로 바꿉니다. 화풍·자세·구도·옷·배경은 그대로(교복은 스쿨룩, 학교 배경은 카페·거리로).
src/ 그림은 다른 사람의 작품이라 사이트·저장소에는 싣지 않습니다.
"""

if __name__ == "__main__":
    write_gemini()
