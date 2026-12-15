# -*- coding: utf-8 -*-
"""그림 요청 꾸러미(docs/image_requests) 생성 — 16 실사 이미지 특강. python3 build/make_requests.py
페이지의 A·B 프롬프트도 여기서 가져간다(이 파일이 원본). PROMPTS[키] = (파일 이름, 페이지, 쓰는 곳, 그림 설명, 프롬프트, 화풍)
수위·실사 기준: 프로젝트 공통 수위 기준 + 실사풍 = 패션몰 피팅 모델 기준(가상의 성인 피팅 모델, 상품 사진처럼)."""
import os, csv, sys, shutil, zipfile, json
sys.path.insert(0, os.path.dirname(__file__))
from content import BASELINE, FITLINE
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "docs", "image_requests")
TITLE = "drawing_lab_16_실사특강"

PIX = "Art style (required, always): 16-bit RPG style pixel art with clearly visible square pixels, limited palette, bold dark outline, 2–3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look.\nMatch the characters' proportions and colors of the attached reference images exactly, drawn in this same pixel-art style.\nBright daytime photo-studio mood inside the laboratory, soft natural sunlight through large windows, clean white walls, light lavender, mint and pink accents."
ANI = "Art style: high-quality anime illustration, clean confident lineart, two-tone cel shading, flat colors, natural adult proportions.\nMatch the attached reference images exactly (face shape, hair, colors, accessories)."
SEMI = "Art style: semi-realistic illustration, soft painterly shading, thin lines, realistic skin tones, natural adult proportions.\nMatch the attached reference images (hair, colors, accessories)."
PHOTO = "Photograph (not an illustration, not a 3D render): a fictional adult fitting model in her twenties dressed as the character in the attached reference, photographed like a fashion e-commerce product shoot.\nUse the reference only for hair style, hair color, accessories and outfit; the face is a real-looking adult face that does not resemble any real person or celebrity."
REND = "Art style: glossy 3D CG game-character render, smooth subsurface-free plastic-like skin, perfect clean surfaces."
END = "\n".join(BASELINE)
ENDP = END + "\n" + FITLINE
ENDC = "No text, no letters, no numbers, no logos, no weapons, no real brands, everyone an adult with an adult face, broadcast-safe (no nudity, no lingerie)."
SAFE = "Composition: every face and hand inside the central safe area (12% margin left and right, 10% top, 18% bottom); bottom-left corner plain and bright."
CH = {
 "haru": "Haru (adult lab assistant in her twenties, long straight pink hair with navy streaks and EXACTLY ONE thick navy streak down the CENTER of the bangs, EXACTLY TWO round hair buns on top, small ahoge, blue eyes)",
 "sia": "Sia (adult intern in her twenties, long straight jet-black hair, no headdress, gray eyes, small silver earrings)",
 "moa": "Moa (adult intern in her twenties, long ash-beige wavy hair, EXACTLY ONE white frilled headband and ONE white ribbon over her LEFT ear (viewer's right side), amber eyes)",
 "doctor": "the Professor (adult male scientist in his thirties, dark charcoal spiky hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses)",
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

def shot(key, no, part, alt, ratio, style, chars, body, scene, cam="", light="", tex="", extra=""):
    st = {"anime": ANI, "semi": SEMI, "photo": PHOTO, "render": REND}[style]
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
cover("cover_05", 5, "연구실 사진관 · 피팅 모델이 된 세 연구원과 문장 카드를 든 초파리",
      "Haru, Sia and Moa pose side by side as fitting models in front of a white studio backdrop with a camera and soft boxes; the Fruit Fly holds a stack of blank prompt cards, the Professor checks a clipboard.",
      ["haru", "sia", "moa", "fly", "doctor"], "writing a photo shoot as sentences")

# ---------------- 직접 만들어 보기 A·B 20장
WIN = "Scene: a bright, clean photo studio inside the laboratory with a large window on the left and a light wooden floor; plain off-white wall."
CAFE = "Scene: a cozy daytime cafe with wooden tables, plants and warm pendant lamps in the background."
DARK = "Scene: a seamless dark charcoal-gray studio backdrop."
# 1부
shot("m1_1a", 1, "1부 실습 1 A", "애니풍 하루 — 창가 스튜디오 전신", "2:3", "anime", ["haru"], "Full body, standing relaxed with hands in the hoodie pocket, gentle smile, eye level.", WIN)
shot("m1_1b", 1, "1부 실습 1 B", "같은 문장에서 화풍 줄만 실사(피팅 모델)로 바꾼 하루", "2:3", "photo", ["haru"], "Full body, standing relaxed with hands in the hoodie pocket, gentle smile, eye level.", WIN)
shot("m1_2a", 1, "1부 실습 2 A", "하루 네 화풍 비교 — 픽셀·애니·반실사·실사", "16:9", "anime", ["haru"],
     "Layout: four equal vertical panels side by side, the same pose (upper body, gentle smile, facing slightly left) in each. Panel 1: 16-bit pixel art with visible square pixels. Panel 2: anime illustration with clean lineart and two-tone cel shading. Panel 3: semi-realistic painterly illustration with thin lines. Panel 4: a realistic photograph of a fictional adult model dressed as Haru, soft window light, natural skin texture, no outlines.",
     "Plain off-white background in every panel, the same soft light from the left.", extra="Panel 4 only: " + FITLINE)
shot("m1_2b", 1, "1부 실습 2 B", "넷째 그림만 실사 대신 3D CG 렌더로 바꾼 비교", "16:9", "anime", ["haru"],
     "Layout: four equal vertical panels side by side, the same pose (upper body, gentle smile, facing slightly left) in each. Panel 1: 16-bit pixel art with visible square pixels. Panel 2: anime illustration with clean lineart and two-tone cel shading. Panel 3: semi-realistic painterly illustration with thin lines. Panel 4: a glossy 3D CG game-character render with perfectly smooth plastic-like skin and clean surfaces.",
     "Plain off-white background in every panel, the same soft light from the left.")
# 2부
shot("m2_1a", 2, "2부 실습 1 A", "큰 창문 빛 — 부드러운 그림자의 하루", "2:3", "photo", ["haru"], "Three-quarter body, standing by the window, looking at the camera.", WIN,
     "Shot on an 85mm lens at f/4, eye level.", "Large window light from the left, soft diffused shadows with wide gradual edges.", "Natural skin texture, soft cotton texture.")
shot("m2_1b", 2, "2부 실습 1 B", "같은 장면, 카메라 플래시(작은 광원) — 또렷한 그림자", "2:3", "photo", ["haru"], "Three-quarter body, standing by the window, looking at the camera.", WIN,
     "Shot on an 85mm lens at f/4, eye level.", "Hard direct on-camera flash as the only light, small light source, crisp hard-edged shadows on the wall behind her.", "Natural skin texture, soft cotton texture.")
shot("m2_2a", 2, "2부 실습 2 A", "반사판과 접촉 그림자 — 바닥에 선 하루", "2:3", "photo", ["haru"], "Full body, standing with feet firmly on the light wooden floor, one hand on her hip.", WIN,
     "Shot on a 50mm lens at f/8, eye level, full body.", "Large window light from the left; a white reflector gently fills the shadows from below; warm light bounced from the wooden floor on the underside of her clothes; soft dark contact shadows under her sneakers.", "Natural skin texture.")
shot("m2_2b", 2, "2부 실습 2 B", "같은 장면, 평평한 빛·그림자 없음 — 떠 보이는 하루", "2:3", "photo", ["haru"], "Full body, standing with feet on the light wooden floor, one hand on her hip.", WIN,
     "Shot on a 50mm lens at f/8, eye level, full body.", "Flat, perfectly even lighting from every direction, no shadows anywhere, no reflected light, no contact shadows under the shoes.", "Natural skin texture.")
# 3부
shot("m3_1a", 3, "3부 실습 1 A", "85mm f/1.8 — 배경이 흐린 카페 속 시아", "2:3", "photo", ["sia"], "Three-quarter body, standing beside a cafe table, looking slightly to the side.", CAFE,
     "Shot on an 85mm lens at f/1.8, shallow depth of field: the background is softly blurred while Sia and her dress stay in sharp focus.", "Soft window light from the right.", "Natural skin texture, matte fabric.")
shot("m3_1b", 3, "3부 실습 1 B", "같은 장면, f/11 — 배경까지 또렷한 시아", "2:3", "photo", ["sia"], "Three-quarter body, standing beside a cafe table, looking slightly to the side.", CAFE,
     "Shot on an 85mm lens at f/11, deep depth of field: the background, tables and plants are all in sharp focus.", "Soft window light from the right.", "Natural skin texture, matte fabric.")
shot("m3_2a", 3, "3부 실습 2 A", "어두운 배경 · 뒤쪽 가장자리 빛으로 살린 시아의 흑발", "2:3", "photo", ["sia"], "Upper body, three-quarter view, calm expression.", DARK,
     "Shot on an 85mm lens at f/2.8.", "Soft key light from the front left; a subtle rim light from behind draws a thin bright edge along her black hair and shoulders, separating her from the dark background.", "Natural skin texture, glossy black hair strands.")
shot("m3_2b", 3, "3부 실습 2 B", "같은 장면, 가장자리 빛 대신 굵은 검은 윤곽선", "2:3", "photo", ["sia"], "Upper body, three-quarter view, calm expression.", DARK,
     "Shot on an 85mm lens at f/2.8.", "Soft key light from the front left, no rim light.", "Natural skin texture.", "A thick black outline drawn around her whole figure, like a cartoon line on top of the photo.")
# 4부
shot("m4_1a", 4, "4부 실습 1 A", "자연스러운 피부 결 — 모아 상반신", "2:3", "photo", ["moa"], "Close-up of head and shoulders, soft smile, looking at the camera.", WIN,
     "Shot on a 100mm lens at f/4.", "Large window light from the left, white reflector fill.", "Natural skin texture with fine pores visible in the highlights, no airbrushed look; soft wool knit texture on the cardigan.")
shot("m4_1b", 4, "4부 실습 1 B", "같은 장면, 'flawless airbrushed' — 매끈한 플라스틱 피부", "2:3", "photo", ["moa"], "Close-up of head and shoulders, soft smile, looking at the camera.", WIN,
     "Shot on a 100mm lens at f/4.", "Large window light from the left, white reflector fill.", "Flawless airbrushed porcelain skin, perfectly smooth, no texture.")
shot("m4_2a", 4, "4부 실습 2 A", "옆에서 비스듬한 빛 — 니트 짜임이 살아난 카디건", "2:3", "photo", ["moa"], "Waist-up, arms gently crossed so the cardigan sleeves show, looking down at her sleeve with interest.", WIN,
     "Shot on a 85mm lens at f/5.6.", "Low side light from the left raking across the fabric.", "Chunky camel cable-knit cardigan with clearly visible knit stitches that follow the folds of the arms; matte cotton blouse; natural skin texture.")
shot("m4_2b", 4, "4부 실습 2 B", "같은 장면, 질감 낱말 없음 + 정면 빛 — 납작한 카디건", "2:3", "photo", ["moa"], "Waist-up, arms gently crossed so the cardigan sleeves show, looking down at her sleeve with interest.", WIN,
     "Shot on a 85mm lens at f/5.6.", "Flat frontal light.", "")
# 5부
FULL = dict(cam="Shot on a 50mm lens at f/8, eye level.", light="Large window light from the left, white reflector fill, soft contact shadows.", tex="Natural skin texture, soft cotton texture.")
shot("m5_1a", 5, "5부 실습 1 A", "완성 문장 — 피팅 모델 하루 상품 사진", "2:3", "photo", ["haru"], "Full body, standing on a light wooden floor, one foot slightly forward, gentle smile.", "Scene: a bright studio with a plain off-white backdrop.", **FULL)
add("m5_1b", PAGE[5], "5부 실습 1 B", "주판봇 문장 — 'photorealistic, 8k, best quality'만 붙인 하루",
    "Photorealistic, ultra realistic, 8k, best quality, masterpiece.\nCharacter: " + who("haru") + ".\nFull body, standing, gentle smile.\n" + END, "photo", ["haru"])
shot("m5_2a", 5, "5부 실습 2 A", "세 연구원 피팅 모델 — 같은 기준의 상품 사진 한 장", "16:9", "photo", ["haru", "sia", "moa"],
     "Three fictional adult fitting models side by side, full body, each standing naturally on the same light wooden floor, evenly spaced.", "Scene: a bright studio with a plain off-white backdrop.", **FULL)
shot("m5_2b", 5, "5부 실습 2 B", "같은 장면, 화풍 낱말 섞기('anime, photorealistic')", "16:9", "anime", ["haru", "sia", "moa"],
     "Three characters side by side, full body, evenly spaced. Style words: anime, photorealistic, semi-realistic, cel shading, 3D.", "Scene: a bright studio with a plain off-white backdrop.")

MAKE = {
 1: [dict(title="화풍 줄 하나만 바꾸기", goal="같은 인물·옷·장면 문장에서 화풍 줄만 애니풍 → 실사(피팅 모델)로 바꾸면 빛·윤곽·질감이 한꺼번에 바뀌는지 확인합니다.", key="m1_1a", b_key="m1_1b", b_title="B — 화풍 줄만 실사로",
          check=[("A는 윤곽선과 두 단계 그림자가 있고, B는 선이 없고 그림자가 끊김 없는가", "02_light.html#s1"), ("B의 그림자 경계와 귀·손끝에 붉은 번짐이 있는가", "02_light.html#s3"), ("B에서도 하루의 고정값(번 두 개, 앞머리 가운데 남색 줄)이 지켜졌는가", "05_prompt.html#s4")]),
     dict(title="실사와 3D 렌더의 차이", goal="네 화풍 비교에서 넷째 그림을 실사 대신 3D CG 렌더로 바꿔, '사진'과 '매끈한 3D'가 어떻게 다른지 봅니다.", key="m1_2a", b_key="m1_2b", b_title="B — 넷째만 3D CG 렌더로",
          check=[("A의 넷째 그림에 피부 결과 부드러운 그림자 경계가 있는가", "04_texture.html#s1"), ("B의 넷째 그림은 하이라이트가 매끈한 동그라미(플라스틱)인가", "04_texture.html#s4"), ("넷 모두 같은 자세·같은 빛 방향인가", "01_history.html#s3")])],
 2: [dict(title="광원 크기 바꾸기", goal="큰 창문 빛과 작은 플래시 빛만 바꿔 그림자 가장자리 폭을 비교합니다.", key="m2_1a", b_key="m2_1b", b_title="B — 카메라 플래시로",
          check=[("A의 그림자 가장자리는 넓게 퍼지고, B는 또렷한가", "02_light.html#s4"), ("B의 벽에 작은 광원의 또렷한 그림자가 생겼는가", "02_light.html#s4"), ("두 그림의 자세·옷·구도가 같은가", None)]),
     dict(title="반사광과 접촉 그림자 빼기", goal="반사판·바닥 반사·접촉 그림자를 모두 빼면 인물이 떠 보이는지 확인합니다.", key="m2_2a", b_key="m2_2b", b_title="B — 평평한 빛, 그림자 없음",
          check=[("A의 신발 아래 좁고 진한 접촉 그림자가 있는가", "02_light.html#s2"), ("A의 옷 아랫면이 바닥 빛으로 살짝 밝은가", "02_light.html#s2"), ("B에서 인물이 바닥 위에 떠 보이는가", "02_light.html#s2")])],
 3: [dict(title="f값 바꾸기", goal="같은 카페 장면에서 f/1.8과 f/11만 바꿔 배경 흐림을 비교합니다.", key="m3_1a", b_key="m3_1b", b_title="B — f/11로",
          check=[("A의 배경이 뭉개지고 시아는 또렷한가", "03_contour.html#s2"), ("B의 배경 탁자·화분까지 또렷한가", "03_contour.html#s2"), ("시아에게 머리 장식이 없는가(고정값)", "05_prompt.html#s4")]),
     dict(title="가장자리 빛과 윤곽선", goal="어두운 배경에서 흑발을 가장자리 빛으로 살린 사진과, 굵은 윤곽선을 그린 사진을 비교합니다.", key="m3_2a", b_key="m3_2b", b_title="B — 가장자리 빛 대신 굵은 윤곽선",
          check=[("A의 머리와 어깨 가장자리에 가는 빛 띠가 있는가", "03_contour.html#s3"), ("B는 사진 위에 펜으로 테두리를 그린 것처럼 어색한가", "03_contour.html#s1"), ("A의 빛 띠 굵기가 머리의 둥근 모양을 따라 달라지는가", "03_contour.html#s3")])],
 4: [dict(title="피부 결 빼기", goal="'natural skin texture'를 'flawless airbrushed'로 바꿔 플라스틱 피부가 되는지 봅니다.", key="m4_1a", b_key="m4_1b", b_title="B — flawless airbrushed",
          check=[("A의 하이라이트 안에서 결이 잘게 보이는가", "04_texture.html#s1"), ("B의 하이라이트가 매끈한 덩어리인가", "04_texture.html#s4"), ("모아의 머리띠 하나와 왼쪽 귀(보는 사람의 오른쪽) 리본이 지켜졌는가", "04_texture.html#s3")]),
     dict(title="니트 짜임과 빛의 방향", goal="옆에서 비스듬한 빛과 짜임 낱말이 니트를 살리는지, 둘을 빼면 납작해지는지 봅니다.", key="m4_2a", b_key="m4_2b", b_title="B — 질감 낱말 없음 + 정면 빛",
          check=[("A의 소매에서 짜임마다 밝음과 그림자가 보이는가", "04_texture.html#s2"), ("A의 짜임이 팔의 주름을 따라 휘는가", "04_texture.html#s2"), ("B의 카디건이 고무나 비닐처럼 납작한가", "04_texture.html#s2")])],
 5: [dict(title="완성 문장과 주판봇 문장", goal="인물 → 옷 → 장면 → 카메라 → 빛 → 질감 → 기준 줄을 갖춘 문장과 'photorealistic, 8k'만 붙인 문장을 비교합니다.", key="m5_1a", b_key="m5_1b", b_title="B — 주판봇 문장",
          check=[("A는 상품 사진처럼 배경·빛·초점이 정돈되었는가", "05_prompt.html#s2"), ("B는 매끈한 피부나 과한 선명함처럼 '3D 인형' 느낌이 있는가", "04_texture.html#s1"), ("두 그림 모두 실존 인물과 닮지 않았는가", "05_prompt.html#s4")]),
     dict(title="화풍 낱말 섞기", goal="세 연구원 피팅 모델 사진에서, 화풍 낱말을 여러 개 섞으면 어떻게 흔들리는지 봅니다.", key="m5_2a", b_key="m5_2b", b_title="B — 화풍 낱말 섞기",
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

def write():
    shutil.rmtree(D, ignore_errors=True)
    os.makedirs(os.path.join(D, "prompts")); os.makedirs(os.path.join(D, "refs"))
    for f in os.listdir(os.path.join(ROOT, "assets", "refs")):
        shutil.copy(os.path.join(ROOT, "assets", "refs", f), os.path.join(D, "refs", f))
    rows = []
    for g, keys in GROUPS:
        out = [f"# {g} — Genspark 대화 하나\n", f"첨부할 참고 그림: {ATTACH_OF[g]}\n",
               "요령: 그림마다 아래 프롬프트 전체를 붙여 넣습니다. ★표시(B 비교 그림)는 같은 첨부로 **새 대화**에서 만듭니다. 받은 그림은 '저장 이름' 그대로 저장해 주세요.\n"]
        for i, k in enumerate(keys, 1):
            fn, page, part, alt, pr, st = PROMPTS[k]
            star = " ★새 대화" if k.startswith("m") and k.endswith("b") else ""
            out.append(f"\n## {i}. {fn}{star}\n- 쓰는 곳: {page} · {part}\n- 그림 설명: {alt}\n\n```\n{pr}\n```\n")
            rows.append([fn, page, part, st, g, alt])
        open(os.path.join(D, "prompts", g + ".md"), "w").write("".join(out))
    with open(os.path.join(D, "checklist.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["저장 이름", "페이지", "쓰는 곳", "화풍", "요청문 파일", "그림 설명"]); w.writerows(rows)
    n = len(rows)
    open(os.path.join(D, "README.md"), "w").write(f"""# 구조 먼저 그리기 연구실 16 · 실사 이미지 특강 — 그림 요청 꾸러미

- 모두 **{n}장**: 표지 6장(16비트 RPG 픽셀풍) · 직접 만들어 보기 A·B 20장(실사 피팅 모델 사진 위주, 비교용 애니·3D 포함).
- `prompts/` 의 파일 하나 = Genspark 대화 하나. 파일 맨 위의 참고 그림(`refs/`)을 첨부하고, 그림마다 프롬프트 **전체**를 붙여 넣습니다.
- ★새 대화 표시(B 비교 그림)는 같은 참고 그림을 첨부한 **새 대화**에서 만듭니다.
- 실사 그림 기준: 가상의 성인 피팅 모델이 연구실 캐릭터 차림을 하고 패션몰 상품 사진처럼 찍힌 모습. 자세·구도 제한 없음, 공통 수위 기준(방송 수준까지 · 성인), 실존 인물과 닮으면 다시 생성.
- 고정값: 하루 번 EXACTLY TWO · 앞머리 가운데 남색 줄 / 모아 머리띠 하나 + 리본은 LEFT ear(보는 사람의 오른쪽) / 시아 머리 장식 없음.
- 받은 그림은 `checklist.csv` 의 '저장 이름' 그대로 보내 주세요. 크기: 표지 1600×900, 가로 1200×675, 세로 600×900으로 맞춰 넣습니다.
""")
    zp = os.path.join(ROOT, "docs", f"{TITLE}_그림요청.zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(D):
            for f in files:
                p = os.path.join(root, f); z.write(p, os.path.relpath(p, D))
    print("requests", n, "images in", len(GROUPS), "conversations")


# ---------------- 실사 변환 갤러리 53장 (받은 그림 = 자세·구도·빛 참고, 원본은 사이트에 싣지 않음)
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
def gallery():
    fs = sorted(_glob.glob(os.path.join(SRC_DIR, "src_*.jpg")))
    for i, f in enumerate(fs, 1):
        c = GAL_CH[(i - 1) % 3]; o = GAL_OUT[(i - 1) % len(GAL_OUT)]; key = f"g{i:02d}"
        p = "\n".join([
            "Photograph, vertical 2:3.", PHOTO,
            "Use the FIRST attached image only as a reference for pose, body angle, framing and lighting mood. Do NOT copy its outfit, its face, its age impression or its art style.",
            f"Character: {CH[c]}, wearing {o}. She is clearly an adult woman of about 25 with an adult face (horizontally longer eyes, a defined nose, adult jawline).",
            "Setting: keep the kind of place shown in the reference only if it is not a school; if the reference shows a classroom, school hallway, school desk or school bag, replace the place with a bright cafe or a city street and remove the school items.",
            "Camera: keep the reference framing at a natural fashion-catalog angle; the camera is never aimed up under clothing.",
            "Photo conditions: shot on an 85mm lens at f/2.8, soft natural light matching the reference direction, natural skin texture, real fabric texture, no outlines, no cel shading.",
            ENDP])
        add(key, "06_gallery.html", f"6부 실사 변환 {i}", f"받은 그림 {i}번의 자세·구도로 찍은 실사 피팅 모델 사진 — {CH[c].split(' (')[0]}", p, "photo", [c])
        GAL.append((key, i, c, os.path.basename(f)))
gallery()

def write_gemini():
    """제미나이 작업 꾸러미(jobs.jsonl + gemini_images.py + refs + src) — 모델 gemini-3-pro-image"""
    G = os.path.join(ROOT, "build", "gemini")
    jobs = []
    for k, (fn, page, part, alt, pr, st) in PROMPTS.items():
        aspect = "16:9" if (k.startswith("cover") or "wide 16:9" in pr.split("\n")[0]) else "2:3"
        refs = []
        if k.startswith("g"):
            refs.append("src/" + [g for g in GAL if g[0] == k][0][3])
        for c in WHO_OF[k]:
            for f in REFS.get(c, [])[: (1 if len(WHO_OF[k]) > 2 or k.startswith("g") else 2)]:
                if "refs/" + f not in refs: refs.append("refs/" + f)
        if k.startswith("cover"): refs.append("refs/pixel_style_ref_prev_cover.png")
        jobs.append(dict(key=k, aspect=aspect, refs=refs, prompt=pr, page=page, part=part, alt=alt))
    open(os.path.join(G, "jobs.jsonl"), "w", encoding="utf-8").write("\n".join(json.dumps(j, ensure_ascii=False) for j in jobs) + "\n")
    zp = os.path.join(ROOT, "docs", f"{TITLE}_제미나이작업_{len(jobs)}장.zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(G, "jobs.jsonl"), "jobs.jsonl"); z.write(os.path.join(G, "gemini_images.py"), "gemini_images.py")
        z.writestr("README.txt", README_G.format(n=len(jobs)))
        used = {r for j in jobs for r in j["refs"]}
        for r in sorted(used):
            src = os.path.join(G, r) if r.startswith("src/") else os.path.join(ROOT, "assets", r)
            z.write(src, r)
    print("gemini jobs", len(jobs), "→", zp)
    return zp

README_G = """drawing_lab_16 실사 특강 — 제미나이 작업 꾸러미 ({n}장, 모델 gemini-3-pro-image = Nano Banana Pro)

1) 압축을 푼 폴더에서 아나콘다 프롬프트를 엽니다.
2) conda activate gemini   (없으면: conda create -n gemini python=3.11 -y  →  conda activate gemini)
3) pip install -U google-genai pillow
4) set GEMINI_API_KEY=키값
5) python gemini_images.py --dry-run      목록 확인
   python gemini_images.py --limit 2      두 장 시험
   python gemini_images.py                전체(이미 만든 그림은 건너뜀, 멈춰도 다시 실행하면 이어서)
6) out 폴더를 zip으로 묶어 보내 주세요. log.csv에 실패한 그림이 적힙니다.

그림 구성: cover_* 표지 6장(픽셀) · m*_a/b 직접 만들어 보기 20장 · g01~g53 실사 변환 53장.
g01~g53은 src/ 의 받은 그림을 자세·구도·빛 참고로만 쓰고, 인물(하루·시아·모아 차례), 옷, 나이, 학교 배경은 바꿉니다.
src/ 그림은 다른 사람의 작품이라 사이트·저장소에는 싣지 않습니다.
"""

if __name__ == "__main__":
    write_gemini()
