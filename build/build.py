# -*- coding: utf-8 -*-
"""구조 먼저 그리기 연구실 16 · 실사에 가까운 애니 특강 — 페이지 빌드. python3 build/build.py
그림 파일(assets/img/{키}.webp)이 있으면 넣고, 없으면 '그림 준비 중' 자리만 둔다."""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import PARTS, BASELINE
from make_requests import PROMPTS, CONV_OF, ATTACH_OF, MAKE, GAL, GROUPS, gal_group
ALT, MAKE_RES = {'l1_explain': '주판봇과 초파리 연구원이 빛나는 컴퓨터를 가리키며 설명하고, 작화선생이 입을 가리고 놀라는 장면', 'l2_headache': '의자에 앉아 두 손으로 머리를 감싼 작화선생 옆에서 주판봇과 초파리 연구원이 계속 컴퓨터를 가리키며 설명하는 장면', 'l3_escape': '하루가 손가락을 입에 대고, 시아가 벽에 붙어 뒤를 살피고, 모아가 먼저 문밖으로 빠져나가는 장면. 멀리 책상에 작은 상자 로봇과 초파리가 보인다', 'l4_caught': '팔짱 낀 X2·X3와 손가락을 세운 X1 앞에서 하루·시아·모아가 고개를 숙이고 혼나는 장면'}, {'m1_1a': '실제 결과(로컬 Qwen-Image-2.1): A는 납작한 셀까지 가지 못하고 부드러운 채색에 가깝게 나왔습니다(8부 사례 5). B는 빛과 그림자가 깊어져 실사풍 애니가 됐지만 흰 가운이 함께 생겼습니다. 화풍 차이는 보이지만 A가 이미 부드러워 기대보다 작습니다.', 'm1_2a': '실제 결과(로컬): A는 픽셀·셀·실사풍 세 그림으로 나뉘지 않았습니다. 첫째와 둘째가 비슷한 애니 전신이고, 셋째만 얼굴을 크게 그린 실사풍 애니입니다. B도 사진으로 넘어가지 않고 셋 모두 비슷한 애니 전신이 됐습니다. 이 도구에서는 사진 낱말의 효과가 드러나지 않았습니다.', 'm2_1a': '실제 결과(로컬): 차이가 뚜렷합니다. A는 큰 창빛에 그림자 경계가 부드럽고, B는 어두운 방에 작은 조명 하나로 그림자 경계가 또렷합니다(8부 사례 6에서 세 번 만에 나온 결과).', 'm2_2a': "실제 결과(로컬): A는 발밑에 진한 접촉 그림자와 바닥 반사가 있습니다. B도 발밑 그림자가 남아 있어 '떠 보이는' 정도까지는 가지 않았고, 차이가 작습니다.", 'm3_1a': '실제 결과(로컬): B의 윤곽선이 A보다 진하고 조금 굵어졌습니다. 스티커처럼 튀는 정도까지는 아니어서 차이는 작은 편입니다.', 'm3_2a': '실제 결과(로컬): A는 흑발 가장자리에 빛이 돌아 배경에서 떨어져 보입니다. B는 머리 끝이 밤 배경과 더 섞이지만, 두 그림 차이는 크지 않습니다.', 'm4_1a': '실제 결과(로컬): 의도대로입니다. A는 매끈한 광택 피부, B는 얼굴 피부만 사진처럼 거칠어져 애니 눈·머리와 어긋나 보입니다.', 'm4_2a': '실제 결과(로컬): A는 옆빛에 니트 짜임과 팔의 주름이 보이고, B는 정면 빛에 카디건이 평평해져 짜임이 덜 보입니다.', 'm5_1a': "실제 결과(로컬): A는 완성 문장대로 실사풍 애니 전신입니다. B('photorealistic anime, 8k'만)는 배경이 사라지고 3D 렌더처럼 매끈한 그림으로 넘어갔습니다.", 'm5_2a': '실제 결과(GPT 이미지 API): A는 세 사람이 같은 빛과 같은 바닥에 선 실사풍 애니입니다. B는 화풍 낱말을 섞었는데도 GPT가 한 화풍으로 맞춰 그렸습니다. 달라진 것은 하루의 흰 가운과 조금 더 매끈한 채색 정도이고, 사람마다 화풍이 흔들리지는 않았습니다.'}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = "v1.0"
DATE = "2026-12-15"
SITE = "https://adminmrobo.github.io/drawing_lab_16/"
FIRST_SITE = "https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"
WARD_SITE = "https://adminmrobo.github.io/structure_first_drawing_lab_01/"
REPO = "https://github.com/adminmrobo/drawing_lab_16"
AUTHOR_URL = "https://adminmrobo.github.io/who_am_i/who_am_i.html"
CHARREPO = "https://github.com/adminmrobo/fruitfly-lab-expressions"
RACK = "https://ahnboat.xyz/#/lab-server/rack03/character-design"
SERIES = "구조 먼저 그리기 연구실 16 · 실사에 가까운 애니 특강"
E = html.escape
CH = {
 "doctor": ("박사", "손님. 표지에 함께 나온다. 짙은 머리의 흰 줄, 굵은 눈썹, 청록 사각 안경"),
 "haru": ("조수 하루", "모델(1·2·5부) + 수식 상자 담당. 정수리 번 2개와 앞머리 가운데 남색 줄"),
 "sia": ("시아", "인턴1 · 모델(3·5부). 흑발, 머리 장식 없음"),
 "teacher": ("작화선생", "진행. 20대 후반 그림 선생님. 남색 단발, 왼쪽 귀 노란 연필, 소매 걷은 회색 셔츠, 크로키북"),
 "moa": ("모아", "인턴2 · 모델(4·5부). 흰 프릴 머리띠와 왼쪽 귀 위 흰 리본"),
 "jupanbot": ("주판봇", "화가 A. '실사라고 쓰면 된다', '자세할수록 좋다'로 서두르다 틀린다"),
 "fruitfly": ("초파리 연구원", "화가 B. 손잡이를 하나씩 움직여 원리를 확인한다"),
 "x1": ("X1", "평가단. 실사풍 애니로 보이는지 본다"),
 "x2": ("X2", "평가단. 원리를 본다"),
 "x3": ("X3", "평가단. 자연스러움과 같은 사람인지 본다"),
}
COLOR = {"teacher": "teach", "doctor": "doc", "haru": "asst", "fruitfly": "fly", "jupanbot": "robo", "sia": "sia", "moa": "moa", "x1": "x", "x2": "x", "x3": "x"}
ABBR = [("실사풍 애니", "실사에 가까운 애니. 애니 얼굴(큰 눈·가는 선)은 그대로 두고, 빛·광택·질감을 사진에 가깝게 칠한 화풍. 사진이 아니다"),
        ("셀 애니", "투명 필름(셀)에 칠하던 시절처럼 그림자를 두세 단계로 끊어 칠하는 애니 채색"),
        ("디지털 채색", "컴퓨터로 색을 칠하는 방식. 그러데이션·광택·빛 번짐을 넣을 수 있게 되었다"),
        ("반사광", "바닥·벽에서 튀어 와 그림자 쪽을 살짝 밝히는 빛"),
        ("접촉 그림자", "물체가 바닥에 닿은 곳의 좁고 가장 진한 그림자"),
        ("경계 번짐(피부 속 빛)", "빛이 피부 속을 지나 나와 그림자 경계와 귀·무릎이 따뜻하게 번지는 현상"),
        ("색선", "검정 대신 갈색·붉은 갈색 같은 색으로 그은 가는 선"),
        ("f값", "사진기 조리개 크기를 나타내는 수. 작을수록 배경이 흐리다. 그림은 흐림 정도의 기준으로만 빌려 쓴다"),
        ("가장자리 빛(림 라이트)", "인물 뒤에서 비춰 가장자리에 가는 빛 띠를 만드는 빛"),
        ("거칠기", "표면이 얼마나 거친가. 거칠수록 하이라이트가 넓고 약하다"),
        ("불쾌한 골짜기", "사람을 거의 닮았지만 조금 다른 것이 오히려 불편하게 느껴지는 현상(모리, 1970)"),
        ("확산 모델", "잡음에서 출발해 한 단계씩 잡음을 걷어 그림을 만드는 생성 AI"),
        ("사진 막기 줄", "'사진이 아니다, 애니 얼굴을 지킨다'를 적어 AI가 사진으로 넘어가지 않게 하는 줄")]
K = [
 ("concept/cel-limit", "Concept", "셀 채색의 제약", "Cel painting constraint", "01_history.html", "#s1", "장마다 같은 색 → 두세 단계 그림자, 1990년대 말~2013 디지털 전환"),
 ("method/digital-five", "Method", "디지털 채색 효과 다섯", "Five digital painting effects", "01_history.html", "#s2", "그러데이션·경계 번짐·광택·가는 색선·배경 흐림"),
 ("method/denoise", "Method", "잡음 걷기", "Denoising steps", "01_history.html", "#s3", "남은 잡음 = 1 − 단계 ÷ 전체, 빛 → 윤곽 → 질감 순"),
 ("concept/realism-range", "Concept", "셀과 사진 사이의 자리", "Between cel and photo", "01_history.html", "#s4", "사실감 2 = 애니 얼굴 + 사진 같은 빛·질감"),
 ("method/shade-levels", "Method", "그림자 단계", "Shading levels", "02_light.html", "#s1", "경계 수 = 단계 수 − 1, 실사풍 애니는 끊김 없음"),
 ("concept/bounce-contact", "Concept", "반사광과 접촉 그림자", "Bounce light and contact shadow", "02_light.html", "#s2", "아랫면은 바닥 빛, 닿은 곳은 가장 진하게"),
 ("concept/warm-edge", "Concept", "경계의 따뜻한 번짐", "Warm shadow edge", "02_light.html", "#s3", "셀 애니는 홍조, 실사풍 애니는 경계 번짐"),
 ("method/penumbra", "Method", "광원 크기와 흐린 띠", "Light size and penumbra", "02_light.html", "#s4", "흐린 띠 폭 = 광원 지름 × 물체–바닥 ÷ 광원–물체"),
 ("method/colored-line", "Method", "가는 색선", "Thin colored lineart", "03_contour.html", "#s1", "굵은 검정 = 셀, 가는 갈색 = 실사풍 애니, 0 = 사진 쪽"),
 ("method/aperture", "Method", "배경 흐림", "Background blur", "03_contour.html", "#s2", "배경 흐림 ∝ 1 ÷ f값"),
 ("concept/rim", "Concept", "가장자리 빛", "Rim light", "03_contour.html", "#s3", "뒤에서 오는 빛이 선 대신 테두리를 그린다"),
 ("method/pixel-step", "Method", "픽셀 계단", "Pixel staircase", "03_contour.html", "#s4", "화소 수 = (가로 ÷ k) × (세로 ÷ k)"),
 ("concept/smooth-skin", "Concept", "매끈한 광택 피부", "Smooth glossy skin", "04_texture.html", "#s1", "모공을 넣으면 사진으로 넘어간다"),
 ("concept/knit", "Concept", "니트 짜임", "Knit texture", "04_texture.html", "#s2", "짜임마다 밝음과 그림자"),
 ("concept/hair", "Concept", "덩어리 머리와 가닥 머리", "Hair clumps and strands", "04_texture.html", "#s3", "덩어리 → 가닥, 물결 하이라이트"),
 ("method/roughness", "Method", "거칠기와 하이라이트", "Roughness and highlights", "04_texture.html", "#s4", "지수 = 220 + (10 − 220) × 거칠기"),
 ("method/style-word", "Method", "화풍 낱말", "Style keyword", "05_prompt.html", "#s1", "낱말 하나가 손잡이 여러 개, photo 계열은 사진이 된다"),
 ("method/bg-words", "Method", "배경·구도 낱말", "Background and view keywords", "05_prompt.html", "#s2", "흐림 정도 + 또렷한 곳 + 보는 높이, 사진기 숫자 쓰지 않기"),
 ("method/light-texture-words", "Method", "빛·질감 낱말", "Light and texture keywords", "05_prompt.html", "#s3", "낱말 하나 = 손잡이 하나"),
 ("method/no-photo-rule", "Method", "사진 막기 줄과 일관성", "No-photo line and consistency", "05_prompt.html", "#s4", "모두 맞을 확률 = p ^ n, 기준 그림 후 한 장씩"),
 ("open/uncanny", "OpenQuestion", "불쾌한 골짜기", "Uncanny valley", "01_history.html", "#s4", "거의 사람인데 조금 다르면 불편하다(1970)"),
 ("application/gallery", "Application", "실사풍 애니 갤러리", "Rich-anime gallery", "06_gallery.html", "#gal", "받은 그림 1차 53장의 자세로 그린 연구실 캐릭터"),
 ("application/local-qwen", "Application", "로컬 그림 생성", "Local image generation", "09_local.html", "#numbers", "이 특강 그림 303장 가운데 293장을 내 컴퓨터(RTX 5060 Ti 16GB)의 Qwen-Image-2.1로 만든 과정"),
 ("method/vram-swap", "Method", "번갈아 올리기", "Model offloading", "09_local.html", "#scene2", "합계 약 24.9GB인 모델 네 묶음을 16GB 그래픽 메모리에 번갈아 올려 쓰는 방식"),
 ("application/gallery2", "Application", "실사풍 애니 갤러리 2", "Rich-anime gallery 2", "07_gallery2.html", "#gal", "받은 그림 2차 224장, 받은 그림 종류별 네 묶음"),
 ("analogy/crayon", "Analogy", "크레파스와 수채화", "Crayon vs watercolor", "02_light.html", "#s1", "두 색 경계 vs 번지는 색"),
 ("analogy/doll", "Analogy", "도자기 인형", "Porcelain doll", "04_texture.html", "#s1", "모공이 없어도 빛이 미끄러져 살아 보인다"),
 ("analogy/restaurant", "Analogy", "같은 주문, 다른 식당", "Same order, different restaurant", "05_prompt.html", "#s1", "화풍 낱말이 재료와 조리법을 한꺼번에 정한다"),
]
KG = K
seq = [k[0] for k in K[:20]]
KG_EDGES = [(seq[i], "motivates", seq[i + 1]) for i in range(len(seq) - 1)] + [
 ("method/digital-five", "explains", "method/shade-levels"), ("method/denoise", "explains", "method/shade-levels"), ("method/aperture", "usedIn", "method/bg-words"),
 ("method/penumbra", "usedIn", "method/light-texture-words"), ("concept/smooth-skin", "usedIn", "method/light-texture-words"), ("open/uncanny", "explains", "concept/realism-range"),
 ("open/uncanny", "explains", "concept/smooth-skin"), ("method/no-photo-rule", "usedIn", "application/gallery"), ("analogy/crayon", "explains", "method/shade-levels"),
 ("analogy/doll", "explains", "concept/smooth-skin"), ("analogy/restaurant", "explains", "method/style-word")]
REFS = [
 dict(id="ann_2013_sazae", title="Last TV Anime With Physical Cels Makes Digital Transition", author="Anime News Network", year=2013, note="2013-09-27 — 「사자에상」 디지털 전환, 1990년대 말 디지털 도입, 도라에몽 2002 (1부 1단계 연표)"),
 dict(id="awn_toei", title="Inside Japan's Beloved Toei Animation", author="Animation World Network", year=1999, note="도에이의 디지털 채색 프로그램 도입(1996)"),
 dict(id="mori_1970", title="The Uncanny Valley (不気味の谷)", author="Masahiro Mori", year=1970, note="Energy 7(4) — 거의 사람인데 조금 다를 때의 불편함(1부 4단계)"),
 dict(id="jensen_2001", title="A Practical Model for Subsurface Light Transport", author="Henrik Wann Jensen, Stephen R. Marschner, Marc Levoy, Pat Hanrahan", year=2001, note="SIGGRAPH 2001 — 빛이 피부 속에서 퍼지는 모형(2부 3단계 경계 번짐의 원리)"),
 dict(id="ho_2020", title="Denoising Diffusion Probabilistic Models", author="Jonathan Ho, Ajay Jain, Pieter Abbeel", year=2020, note="NeurIPS 2020 — 잡음을 한 단계씩 걷어 내는 확산 모델"),
 dict(id="rombach_2022", title="High-Resolution Image Synthesis with Latent Diffusion Models", author="Robin Rombach et al.", year=2022, note="CVPR 2022 — Stable Diffusion의 바탕(2022년 8월 공개)"),
 dict(id="novelai_2022", title="NovelAI Improvements on Stable Diffusion", author="NovelAI", year=2022, note="2022-10 — 애니 그림 전용 생성 서비스(1부 연표)"),
 dict(id="mj_v5_2023", title="Midjourney v5 Creates Photorealistic Images and Even Does Hands Correctly", author="PetaPixel", year=2023, note="2023-03-17 — 화풍을 적지 않으면 사진(1부 4단계, 5부 1단계)"),
 dict(id="prev_series", title="구조 먼저 보는 캐릭터 그리기 연구실", author="안상선", year=2026, note="첫 시리즈. 구조·빛·주름 기초. https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"),
]
def footer(pre=""):
    links = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in FOOT_LINKS) + f' · <a href="{REPO}">저장소</a>'
    refs = "".join(f"<tr><td>[{i+1}]</td><td>{E(r['author'])} ({r['year']}). {E(r['title'])}</td><td>{E(r['note'])}</td></tr>" for i, r in enumerate(REFS))
    return f"""<footer><div class="wrap">
<p>작화선생의 나이는 설정대로 20대 후반으로 적습니다. 이 편의 그림은 요청문에 30대 후반으로 적어 만들었고, 2026-12-31에 요청문의 나이만 설정에 맞춰 고쳤습니다.</p>
<h3>출처·참고</h3>
<div class="tbl"><table><thead><tr><th>#</th><th>자료</th><th>어디에 썼나</th></tr></thead><tbody>{refs}</tbody></table></div>
<h3>예시값·설명용 숫자</h3>
<p>실험 그림(공)의 그림자 단계, 경계 번짐·반사광·접촉 그림자·가장자리 빛·선 두께·피부 결·짜임·거칠기의 값, 잡음 단계(10), 사실감 다섯 자리, 광원 지름과 거리(1m·0.05m·0.2m·2m), f값과 흐림의 배수, 하이라이트 지수(220·10), 한 장이 맞을 확률 p, 평가단 점수는 모두 원리를 보이기 위한 예시값입니다. 실제 사진·도구·재질마다 다릅니다. 실험 그림은 페이지 안에서 직접 계산한 단순 모형이며, 실제 렌더러나 생성 AI의 계산과 같지 않습니다.</p>
<p>등장인물은 모두 성인 연구원입니다(하루·시아·모아는 20대 초반, 작화선생은 20대 후반, 박사는 성인 남성). 그림은 모두 실사에 가까운 애니 화풍(사진이 아님)이며, 공통 수위 기준(방송 수준까지 · 성인)을 따르고 실존 인물과 닮은 그림은 쓰지 않습니다.</p>
<p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="{CHARREPO}">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p>
<p>{links}</p>
</div></footer>
<script src="{pre}assets/panels.js"></script>
</body></html>
"""

def face(k, e="e13", pre="", cls=""):
    n = CH[k][0]
    if not os.path.exists(os.path.join(ROOT, "assets", "chars", f"{k}_{e}.webp")):
        e = "e01"
    return f'<img src="{pre}assets/chars/{k}_{e}.webp" alt="{E(n)}" width="96" height="96" loading="lazy"{(" class=%s" % cls) if cls else ""}>'

def has_img(key):
    return os.path.exists(os.path.join(ROOT, "assets", "img", key + ".webp"))

def art(key, alt, ar="16/9", cap=None, pre="", cls=""):
    if key in ALT:
        if cap == alt:
            cap = ALT[key]
        alt = ALT[key]
    cap_html = f"<figcaption>{E(cap)}</figcaption>" if cap else ""
    if has_img(key):
        return f'<figure class="art {cls}" data-img="{key}"><img src="{pre}assets/img/{key}.webp" alt="{E(alt)}" loading="lazy" decoding="async">{cap_html}</figure>'
    return (f'<figure class="art {cls}" data-img="{key}"><div class="ph-art" style="--ar:{ar}" role="img" aria-label="{E(alt)}">'
            f'<b>그림 준비 중 · {key}</b><span>{E(alt)}</span></div>{cap_html}</figure>')

def head(title, desc, og, path, pre=""):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:type" content="article"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}assets/og/{og}"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image">
<meta name="author" content="안상선">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/lab.css">
<!-- px-fix v1 --><style id="px-fix">img{{image-rendering:auto!important}}</style><script id="px-fix-js">(function(){{var R=window.ResizeObserver;function f(i){{var n=i.naturalWidth,w=i.getBoundingClientRect().width;if(!n||!w)return;var s=w*(window.devicePixelRatio||1)/n;i.style.setProperty("image-rendering",s>=1.95?"pixelated":"auto","important")}}var ro=R?new R(function(es){{es.forEach(function(e){{f(e.target)}})}}):null;function a(i){{if(i.__px)return;i.__px=1;i.addEventListener("load",function(){{f(i)}});if(ro)ro.observe(i);f(i)}}function all(r){{(r||document).querySelectorAll&&(r||document).querySelectorAll("img").forEach(a)}}function go(){{all();if(window.MutationObserver)new MutationObserver(function(ms){{ms.forEach(function(m){{m.addedNodes.forEach(function(n){{if(n.nodeType!==1)return;if(n.tagName==="IMG")a(n);else all(n)}})}})}}).observe(document.documentElement,{{childList:true,subtree:true}});window.addEventListener("resize",function(){{document.querySelectorAll("img").forEach(f)}})}}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go()}})();</script><!-- /px-fix --></head>
<body data-root="{pre}">
<div id="prog"></div>
"""

def nav(links, pre=""):
    a = "".join(f'<a href="{h}">{E(t)}</a>' for h, t in links)
    return f'<nav class="top"><div class="row"><a class="logo" href="{pre}index.html">구조 먼저 그리기 <i>· 실사에 가까운 애니 특강</i></a><div class="links">{a}</div></div></nav>\n'

def cover(key, cap, cast, pre=""):
    if has_img(key):
        return f'<div class="cover"><div class="frame" data-img="{key}"><img class="art" src="{pre}assets/img/{key}.webp" alt="{E(cap)}" width="1600" height="900" fetchpriority="high" decoding="async"></div></div>\n'
    # 그림이 오기 전 픽셀 대체 표지: 네모 격자 + 픽셀 얼굴 표정 카드 + 픽셀 캐릭터
    cells = []
    for x in range(0, 1600, 40):
        for y in range(0, 900, 40):
            if (x // 40 + y // 40) % 2 == 0:
                cells.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#f3f6fa"/>')
    px = []
    for i, (col, sh) in enumerate([("#f3c9a8", 0), ("#f3c9a8", 1), ("#f3c9a8", 2)]):
        fx, fy = 900 + i * 220, 300
        if sh == 0:
            for yy in range(-80, 81, 20):
                for xx in range(-80, 81, 20):
                    if xx * xx + yy * yy <= 6400:
                        c = "#f3c9a8" if xx + yy < 0 else "#c8957a"
                        px.append(f'<rect x="{fx+xx}" y="{fy+yy}" width="20" height="20" fill="{c}"/>')
        elif sh == 1:
            px.append(f'<circle cx="{fx}" cy="{fy}" r="85" fill="#f3c9a8" stroke="#3a2f3e" stroke-width="8"/><path d="M{fx-60},{fy+60} A85,85 0 0 0 {fx+85},{fy} L{fx+20},{fy-20} Z" fill="#c8957a"/>')
        else:
            px.append(f'<defs><radialGradient id="g3" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#fde4d2"/><stop offset="0.55" stop-color="#e5ad8c"/><stop offset="1" stop-color="#9c6650"/></radialGradient></defs><circle cx="{fx}" cy="{fy}" r="85" fill="url(#g3)"/>')
    imgs = "".join(face(k, e, pre) for k, e in cast)
    return f"""<div class="cover"><div class="frame" data-img="{key}"><svg class="grid" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" shape-rendering="crispEdges">{''.join(cells)}{''.join(px)}</svg>
<span class="cap">{E(cap)}</span><span class="badge">표지 그림 준비 중 · {key}</span><div class="cast" style="image-rendering:pixelated">{imgs}</div></div></div>
"""

def three(a, b, c, abbr):
    dl = "".join(f"<dt>{E(x)}</dt><dd>{E(y)}</dd>" for x, y in abbr)
    return f"""<div class="three"><h2>처음 오신 분께 — 세 줄 요약</h2><ul>
<li><b>무엇을</b>: {E(a)}</li><li><b>왜 알아야 하나</b>: {E(b)}</li><li><b>어디에 쓰나</b>: {E(c)}</li></ul>
<p>그림 실력·코드·수식을 몰라도 됩니다. 실험을 눌러 보며 따라오세요.</p>
<details class="abbr"><summary>낱말·약어 풀이 (펼치기)</summary><dl>{dl}</dl></details></div>\n"""

def talk(lines, pre=""):
    out = []
    for k, e, t in lines:
        side = " r" if k in ("moa", "sia", "haru") else ""
        out.append(f'<div class="line{side}">{face(k, e, pre)}<div class="bub"><b style="color:var(--c-{COLOR[k]})">{E(CH[k][0])}</b>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def quiz(q, opts, ans, ok, no):
    b = "".join(f'<button type="button">{E(o)}</button>' for o in opts)
    return f'<div class="quiz" data-ans="{ans}"><div class="qq">확인 퀴즈 — {E(q)}</div><div class="opts">{b}</div><div class="fb" aria-live="polite"></div><span class="qok" hidden>{E(ok)}</span><span class="qno" hidden>{E(no)}</span></div>'

def panel(no, i, p):
    dp = f'data-panel="{p["kind"]}" data-spec="{E(json.dumps(p["spec"], ensure_ascii=False))}"'
    return (f'<div class="panel"><div class="ph"><b>실험 {no}-{i}</b><small>{E(p["note"])}</small></div>'
            f'<div id="pp-{p["key"]}" {dp}></div><div class="ctrl">{p["ctrl"]}</div><div class="readout" aria-live="polite"></div></div>')

def mathbox(m):
    tries = "".join(f"<div>{E(t)}</div>" for t in m["tries"])
    pcs = "".join(f"<tr><td class='m'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in m["pieces"])
    return f"""<div class="box mathbox"><h4>수식이 어려운 조수가 대신 묻습니다</h4>
<div class="q">{face('haru','e04')}<div><b>조수</b> {E(m['ask'])}</div></div>
<div class="easy"><b>말로 하면</b> — {E(m['words'])}</div>
<div class="try"><b>숫자로 한 번 해 보기</b>{tries}</div>
<p><b>학교 수학으로 보면</b> — {E(m['school'])}</p>
<div class="fx">{E(m['formula'])}</div>
<table><thead><tr><th>식 조각</th><th>뜻</th></tr></thead><tbody>{pcs}</tbody></table>
<div class="q">{face('haru','e16')}<div><b>조수</b> {E(m['comment'])}</div></div></div>"""

def step(P, i, s):
    no = P["no"]
    labels = ["무엇이 문제인가", "그냥 하면 막히는 곳", "이렇게 푼다"]
    why = "".join(f"<li><b>{labels[k]}</b> — {E(x)}</li>" for k, x in enumerate(s["why"]))
    whybox = f'<div class="box why"><h4>왜 이렇게 하나</h4><ol>{why}</ol><div class="easy"><b>쉽게 말하면</b> — {E(s["easy"])}</div></div>'
    calm = talk([("doctor", "e08", "여기서 한 번 멈춰도 괜찮아요. 식이 낯설면 건너뛰고 아래 실험부터 눌러 보세요. 숫자는 실험이 대신 계산해 줍니다.")])
    duo = f'<div class="duo">{whybox}{mathbox(s["math"])}</div>{calm}' if s.get("math") else f'<div style="margin:16px 0">{whybox}</div>'
    solve = "".join(f"<p>{E(x)}</p>" for x in s["solve"])
    img = art(s["img"][0], s["img"][1], s["img"][2], s["img"][1], cls="tall" if s["img"][2] == "2/3" else "") if s.get("img") else ""
    q = s["quiz"]
    return f"""<section class="room" id="{s['id']}"><div class="wrap">
<div class="roomno">{no}부 · {i}단계</div>
<h2>{E(s['title'])}</h2><p class="muted">{E(s['sub'])}</p>
<div class="tags"><span class="tag how">{E(s['how'])}</span><span class="tag day">{E(s['day'])}</span></div>
{duo}
<div class="pair"><div class="box"><h4>일상으로 치면</h4><p>{E(s['daily'])}</p></div><div class="box ml"><h4>그림·애니메이션 현장에서는</h4><p>{E(s['field'])}</p></div></div>
{talk(s['talk'])}
{panel(no, i, s['panel'])}
<div class="solve"><h4>풀이</h4>{solve}</div>
{img}
<div class="solve"><h4>AI 결과, 그대로 써도 될까?</h4><p>{E(s['ai'][0])}</p><details class="code"><summary>답 보기</summary><p>{E(s['ai'][1])}</p></details></div>
<div class="limit"><b>주의할 점</b> — {E(s['limit'])}</div>
{quiz(q[0], q[1], q[2], q[3], q[4])}
</div></section>
"""

def judge(J):
    rows = ""
    for idx, item in enumerate(J["items"]):
        a, b = J["a"][1][idx], J["b"][1][idx]
        rows += f'<span>{E(item)}</span><span class="bar" title="{J["a"][0]} {a}"><i style="width:{a*10:.0f}%"></i></span><span class="bar" title="{J["b"][0]} {b}"><i style="width:{b*10:.0f}%;background:var(--teal)"></i></span>'
    sa, sb = sum(J["a"][1]), sum(J["b"][1])
    tbl = "".join(f"<tr><td>{E(it)}</td><td>{J['a'][1][k]}</td><td>{J['b'][1][k]}</td></tr>" for k, it in enumerate(J["items"]))
    return f"""<section class="room" id="judge"><div class="wrap"><div class="roomno">평가단 채점</div><h2>{E(J['title'])}</h2>
{talk(J['setup'])}
<div class="judge"><h4>평가단 X1·X2·X3 채점</h4>
<div class="score"><span></span><b>{E(J['a'][0])}</b><b>{E(J['b'][0])}</b>{rows}</div>
<div class="tbl" style="margin-top:10px"><table><thead><tr><th>항목</th><th>{E(J['a'][0])}</th><th>{E(J['b'][0])}</th></tr></thead><tbody>{tbl}<tr><th>합계</th><th>{sa}</th><th>{sb}</th></tr></tbody></table></div>
{talk(J['comments'])}</div>
{talk(J['result'])}
<p class="hint">점수는 이야기 속 예시입니다. 실제 그림을 평가한 값이 아닙니다.</p>
</div></section>
"""

def summary(P):
    rows = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in P["summary"])
    return f"""<section id="sum"><div class="wrap"><h2>{P['no']}부 정리</h2>
<div class="tbl"><table><thead><tr><th>주제</th><th>한 줄</th><th>작업에서는</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>
"""

def outro(P):
    return f"""<section id="outro"><div class="wrap"><h2>다음으로</h2>{talk(P['outro'])}
<div class="next"><a href="{P['prev'][0]}">{E(P['prev'][1])}</a><a href="{P['next'][0]}">{E(P['next'][1])}</a></div></div></section>
"""

def failcard(f):
    note = f'<p class="hint">{E(f["note"])}</p>' if f.get("note") else ""
    fixed = f'<div class="pair" style="margin-top:10px"><div>{art(f["key"], f["alt"], f["ar"], "실패 그림")}</div><div>{art(f["fix_key"], f["fix_alt"], f["ar"], "고친 그림 — 고치는 조각을 넣어 다시 만든 결과")}</div></div>'
    return f"""<div class="failcard" id="{f['key'].split('_')[0]}"><h3>{E(f['title'])}</h3>
<p><span class="chip">요청</span>{E(f['asked'])}</p>
{fixed}
<p><span class="chip">증상</span>{E(f['symptom'])}</p>
{quiz(f['q'], f['opts'], f['ans'], f['ok'], f['no'])}
<p><span class="chip">연결된 원리</span><a href="{f['link'][0]}">{E(f['link'][1])}</a></p>
<div class="promptbox"><b>고치는 프롬프트 조각</b><pre>{E(f['fix'])}</pre><button type="button" class="btn copy">복사하기</button></div>{note}</div>"""

# ---------------- 지식 색인
def kg_block(page, pages):
    nodes = [dict(id="lab:" + i, type=t, label=dict(ko=ko, en=en), page=p, anchor=a, definition=dict(ko=d), source="lab:work/structure_first_drawing_16")
             for i, t, ko, en, p, a, d in KG if p in pages]
    ids = {n["id"] for n in nodes}
    edges = [dict(s="lab:" + s, p=p, o="lab:" + o) for s, p, o in KG_EDGES if "lab:" + s in ids and "lab:" + o in ids]
    raw = dict(version="1.3", page=page, series=SERIES, nodes=nodes, edges=edges)
    ld = {"@context": {"@vocab": "urn:lab:", "skos": "http://www.w3.org/2004/02/skos/core#", "schema": "https://schema.org/"},
          "@graph": [{"@id": "urn:" + n["id"], "@type": n["type"], "skos:prefLabel": [{"@value": n["label"]["ko"], "@language": "ko"}, {"@value": n["label"]["en"], "@language": "en"}],
                      "skos:definition": n["definition"]["ko"], "schema:url": SITE + n["page"] + n["anchor"]} for n in nodes]}
    meta = dict(title=page, series=SERIES, creator=[dict(name="안상선", role="author", affiliation="(주)M-Robo")], date=DATE, version=VER, license="캐릭터·그림 무단 사용 금지")
    J = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section id="kg"><div class="wrap"><h2>지식 색인 — 이 페이지의 낱말 찾기</h2>
<p class="muted">이 페이지에 나온 개념·방법·비유·쓰임을 모았습니다. 검색하고, "설명 보러 가기"로 본문에 돌아갑니다.</p><div id="kg-mount"></div></div></section>
<section id="export"><div class="wrap"><h2>온톨로지·서지 꾸러미 내려받기</h2>
<p class="muted">지식 색인을 출처와 함께 파일로 내려받습니다. 서지 관리는 BibTeX·RIS, 온톨로지 편집은 Turtle, 그래프 도구는 CSV, 여러 페이지 합치기는 kg.json입니다.</p><div id="export-mount"></div></div></section>
<script type="application/json" id="kg-raw">{J(raw)}</script>
<script type="application/ld+json" id="kg-ld">{J(ld)}</script>
<script type="application/json" id="refs-csl">{J(REFS)}</script>
<script type="application/json" id="page-meta">{J(meta)}</script>
"""

REFS_DL = ["haru_anime_base.png", "sia_anime_base.png", "moa_anime_base.png", "haru_sheet.png", "sia_sheet.png", "moa_sheet.png", "doctor_sheet.png", "fruitfly_sprites_6.png", "jupanbot_ref_genspark_v0.png", "pixel_style_ref_prev_cover.png"]
def resbox(t):
    return f'<p style="background:#fff7ec;border-left:4px solid var(--orange);padding:8px 12px;border-radius:6px">{E(t)}</p>' if t else ""

def make_section(P):
    tasks = MAKE.get(P["no"])
    if not tasks:
        return ""
    refs = " · ".join(f'<a href="assets/refs/{f}" download>{f.replace(".png", "")}</a>' for f in REFS_DL)
    out = f"""<section class="room" id="make"><div class="wrap"><div class="roomno">{P['no']}부 · 직접 만들기</div><h2>프롬프트로 직접 만들어 보기</h2>
<div class="box"><p>이 부에서 배운 원리를 그림 생성 AI로 직접 확인합니다. 실습은 두 가지입니다. <b>A</b>는 이 페이지 그림을 만드는 프롬프트(그림이 들어오면 그 그림을 만든 문장 그대로), <b>B</b>는 A 그림을 붙이고 원리를 하나만 바꾸는 문장입니다.</p>
<ol style="margin:6px 0 0;padding-left:20px"><li>새 대화를 열고 아래 '첨부'에 적힌 참고 그림을 올립니다.</li><li>A를 붙여 넣어 만들고, 확인표로 결과를 점검합니다.</li><li>B는 <b>A 결과 그림을 첫 첨부</b>로 붙이고 B 문장을 넣어 만듭니다. 바꾸는 것은 하나뿐이라 A와 나란히 놓으면 그 원리의 효과만 보입니다.</li><li>결과는 매번 다릅니다. 확인표가 맞으면 성공입니다.</li></ol>
<p class="hint" style="margin-top:8px">참고 그림 내려받기: {refs}</p></div>"""
    for i, t in enumerate(tasks, 1):
        A = PROMPTS[t["key"]][4]
        att = ATTACH_OF[CONV_OF[t["key"]]]
        ar = "16/9" if "16:9" in A.split("\n")[0] else "2/3"
        alt = PROMPTS[t["key"]][3]
        B = PROMPTS[t["b_key"]][4]
        balt = PROMPTS[t["b_key"]][3]
        chk = "".join(f'<li>{E(c)}' + (f' <a href="{l}">원리 보기</a>' if l else "") + "</li>" for c, l in t["check"])
        tip = f'<p class="hint">{E(t["tip"])}</p>' if t.get("tip") else ""
        out += f"""<div class="failcard" id="make{i}"><h3>실습 {i} · {E(t['title'])}</h3><p>{E(t['goal'])}</p>
<div class="pair"><div class="promptbox"><b>A — 이 페이지 그림을 만드는 프롬프트</b><p class="hint">첨부: {E(att)}</p><pre>{E(A)}</pre><button type="button" class="btn copy">복사하기</button></div>
<div>{art(t['key'], alt, ar, "A 결과")}</div></div>
<div class="pair"><div class="promptbox"><b>{E(t['b_title'])}</b><p class="hint">첨부: A 결과 그림(첫째)</p><pre>{E(B)}</pre><button type="button" class="btn copy">복사하기</button></div><div>{art(t['b_key'], balt, ar, "B 결과")}</div></div>
<h4>결과에서 확인할 것</h4><ol>{chk}</ol>{resbox(MAKE_RES.get(t['key']))}{tip}</div>"""
    if not any(t['key'] in MAKE_RES for t in tasks):
        out += resbox("실제 결과: 아직 그림을 받지 않았습니다. A·B 그림이 들어오면 실습마다 나란히 놓고 실제로 무엇이 달라졌는지(또는 달라지지 않았는지) 적습니다.")
    return out + "</div></section>"


FOOT_LINKS = [("index.html", "목차")] + [(P["file"], f"{P['no']}부") for P in PARTS] + [("06_gallery.html", "6부 갤러리"), ("07_gallery2.html", "7부 갤러리 2"), ("08_fail_fix.html", "8부 불합격과 교정"), ("09_local.html", "9부 내 컴퓨터에서"), ("10_new_style.html", "10부 새 화풍")]
FLOW = [
 (1, "흐름", "실사풍 애니가 무엇이고 어디쯤인지 모른다", "셀의 제약·디지털 효과 다섯·잡음 걷기·셀과 사진 사이의 자리"),
 (2, "빛", "질감은 자세한데 빛이 셀 애니라 스티커 같다", "그림자 단계·반사광과 접촉 그림자·경계 번짐·광원 크기"),
 (3, "윤곽", "빛이 부드러워지자 굵은 검은 선이 튄다", "가는 색선·배경 흐림·가장자리 빛·픽셀 계단"),
 (4, "질감", "빛과 선은 맞는데 질감이 비었거나, 모공을 넣어 사진이 된다", "매끈한 광택 피부·니트 짜임·머리 가닥·거칠기"),
 (5, "프롬프트", "2~4부를 문장으로 옮기지 못하고, '실사'라고 쓰면 사진이 나온다", "화풍 낱말·배경 낱말·빛과 질감 낱말·사진 막기 줄"),
]
def flow_strip(cur=None, pre=""):
    files = {P["no"]: P["file"] for P in PARTS}
    cells = []
    for n, t, _, _ in FLOW:
        mark = ' style="border-color:var(--orange);background:var(--orange-soft)"' if n == cur else ""
        cells.append(f'<a href="{pre}{files[n]}"{mark}><b>{n}부</b>{E(t)}</a>')
    return '<div class="flowgrid" style="grid-template-columns:repeat(auto-fit,minmax(110px,1fr));margin-top:16px">' + "".join(cells) + "</div>"

def build_part(P):
    t = f"{SERIES} {P['no']}부 — {P['title']}"
    s = head(t, P["desc"], P["og"], P["file"])
    navl = [(f"#{x['id']}", f"{k+1}단계") for k, x in enumerate(P["steps"])] + [("#make", "직접 만들기"), ("#judge", "평가"), ("#sum", "정리"), (P["next"][0], "다음 →")]
    s += nav(navl)
    s += cover(P["cover_key"], P["cover_cap"], P["cover_cast"])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">{E(P['kicker'])}</span><h1>{E(P['title'])}</h1><p class="lead">{E(P['lead'])}</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three(*P['three'], ABBR)}</div></section>
<section><div class="wrap"><h2>오늘의 과제</h2>{talk(P['intro'])}{flow_strip(P['no'])}</div></section>
"""
    for k, st in enumerate(P["steps"]):
        s += step(P, k + 1, st)
    s += make_section(P)
    s += judge(P["judge"]) + summary(P) + outro(P)
    s += kg_block(P["file"].replace(".html", ""), [P["file"]])
    s += footer()
    open(os.path.join(ROOT, P["file"]), "w").write(s)

def build_index():
    t = f"{SERIES} — 셀 애니와 실사풍 애니는 빛·윤곽·질감이 어떻게 다른가 · 그림 293장은 내 컴퓨터(로컬 Qwen-Image-2.1)로"
    d = "같은 공을 픽셀·셀 애니·실사에 가까운 애니로 그려 빛·윤곽·질감의 차이를 실험하고, 셀에서 디지털 채색과 생성 AI까지의 흐름, 사진으로 넘어가지 않는 실사풍 애니 프롬프트(화풍·배경·빛·질감 낱말과 사진 막기 줄)까지."
    s = head(t, d, "og_index.jpg", "index.html")
    s += nav([("#howto", "읽는 법"), ("#four", "네 화풍"), ("#parts", "편 목록"), ("#map", "전체 흐름"), ("#cast", "등장인물"), ("#source", "원리와 출처")])
    s += cover("cover_index", "연구실 사진관 · 픽셀·애니·실사 세 액자 앞에 선 연구원들", [("fruitfly", "e09"), ("haru", "e15"), ("sia", "e13"), ("moa", "e19"), ("teacher", "e08"), ("jupanbot", "e16")])
    cards = [("haru", "e15", "1부 · 모델 하루", "흐름", "셀의 제약, 디지털 효과 다섯, 잡음에서 꺼내는 AI, 셀과 사진 사이의 자리."),
             ("haru", "e19", "2부 · 모델 하루", "빛", "그림자 단계, 반사광과 접촉 그림자, 경계 번짐, 광원 크기."),
             ("sia", "e13", "3부 · 모델 시아", "윤곽", "가는 색선, 배경 흐림, 가장자리 빛, 픽셀 계단."),
             ("moa", "e19", "4부 · 모델 모아", "질감", "매끈한 광택 피부, 니트 짜임, 머리카락 가닥, 거칠기."),
             ("fruitfly", "e09", "5부 · 모델 셋 모두", "프롬프트", "화풍 낱말, 배경 낱말, 빛과 질감 낱말, 사진 막기 줄."),
             ("doctor", "e13", "6부 · 모델 셋 모두", "실사풍 애니 갤러리", "받은 그림 1차 53장의 자세로 그린 실사풍 애니 갤러리."),
             ("sia", "e01", "7부 · 모델 셋 모두", "실사풍 애니 갤러리 2", "받은 그림 2차 224장. 사진풍·코스튬·흰 배경·장면 네 묶음."),
             ("jupanbot", "e16", "8부 · 모델 셋 모두", "불합격과 교정", "불합격한 그림의 이유, 프롬프트의 문제, 세 회차에 걸친 교정."),
             ("fruitfly", "e09", "9부 · 주판봇·초파리·작화선생", "이 그림들은 내 컴퓨터에서", "303장 중 293장을 로컬 Qwen-Image-2.1로 만든 과정과 숫자."),
             ("teacher", "e07", "10부 · 모델 하루·시아·모아", "새 화풍 두 가지", "수채·잉크 스캔풍과 눈부신 빛 번짐풍. 처음 보는 화풍을 빛·윤곽·질감으로 나눠 읽기.")]
    files = [P["file"] for P in PARTS] + ["06_gallery.html", "07_gallery2.html", "08_fail_fix.html", "09_local.html", "10_new_style.html"]
    cardh = "".join(f'<a class="card" href="{files[i]}">{face(k, e)}<span class="n">{E(n)}</span><h3>{E(h)}</h3><p>{E(p)}</p></a>' for i, (k, e, n, h, p) in enumerate(cards))
    four = json.dumps({"multi": [["픽셀", {"style": "pixel"}], ["셀 애니", {"style": "cel", "hair": 1}], ["실사풍 애니", {"style": "rich", "hair": 2}], ["사진 (넘어가면)", {"style": "photo", "hair": 2}]],
                       "fx": "'같은 공, 같은 빛 방향. 왼쪽부터 픽셀(점 1,200개·그림자 3단계·굵은 선) → 셀 애니(그림자 2단계·굵은 검은 선) → <b>실사풍 애니</b>(끊김 없는 그림자·가는 색선·경계 번짐·광택·머리 가닥·배경 흐림) → 사진(선이 사라지고 피부에 결). 이 특강의 목표는 셋째입니다.'"}, ensure_ascii=False)
    rows = [("그림자", "2~3단계로 끊는다", "끊김 없이 잇는다", "cel shading / soft blended gradient shading", "02_light.html#s1"),
            ("반사광·접촉 그림자", "약하게 또는 생략", "아랫면 바닥 빛 + 닿은 곳 가장 진하게", "warm bounce light, contact shadows", "02_light.html#s2"),
            ("피부 그림자", "볼 홍조로 살결 약속", "경계·귀·무릎이 따뜻하게 번짐", "warm glow at shadow edges", "02_light.html#s3"),
            ("그림자 가장자리", "광원과 상관없이 또렷", "광원 크기에 따라 폭이 다름", "large window light / single street lamp", "02_light.html#s4"),
            ("선", "굵은 검은 선", "가는 색선(지우지 않음)", "clean black lineart / crisp thin colored lineart", "03_contour.html#s1"),
            ("배경", "또렷하거나 단순", "부드럽게 흐림", "detailed background scenery softly blurred with depth of field", "03_contour.html#s2"),
            ("피부 질감", "평평한 색", "매끈한 광택(모공 없음)", "flat colors / smooth skin with soft glossy highlights", "04_texture.html#s1"),
            ("옷·머리 질감", "약속된 선 몇 줄", "짜임·털·머리 가닥을 자세히", "detailed knit texture, glossy hair strands", "04_texture.html#s2"),
            ("프롬프트 머리", "Art style: anime, cel shading", "Art style: high-detail anime close to realism + 사진 막기 줄", "photo 계열 낱말은 쓰지 않기", "05_prompt.html#s1")]
    tbl = "".join(f'<tr><td><b>{E(a)}</b></td><td>{E(b_)}</td><td>{E(c)}</td><td class="m">{E(d_)}</td><td><a href="{l}">보기</a></td></tr>' for a, b_, c, d_, l in rows)
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">연구실 특강 · 그리기와 렌더링 · 열여섯 번째 편</span>
<h1>구조 먼저 그리기 연구실 16<br>실사에 가까운 애니 특강 — 얼굴은 애니, 빛과 질감은 사진 쪽으로<br><small style="font-size:.55em;color:var(--teal)">그림 303장 중 293장을 내 컴퓨터에서, 로컬 Qwen-Image-2.1로</small></h1>
<p class="lead">지금까지 연구실 그림은 표지는 픽셀, 본문은 셀 애니풍이었습니다. 이번 특강은 <b>실사에 가까운 애니(실사풍 애니)</b>입니다. 큰 눈과 가는 선은 애니 그대로 두고, 그림자·광택·머리 가닥·천의 결을 사진에 가깝게 칠한 화풍입니다. 같은 공을 픽셀·셀 애니·실사풍 애니로 그려 놓고, 무엇이 다른지 <b>빛</b>(2부), <b>윤곽</b>(3부), <b>질감</b>(4부)으로 나눠 손잡이를 하나씩 움직여 봅니다. 1부에서는 셀에서 디지털 채색과 생성 AI까지의 흐름을, 5부에서는 <b>사진으로 넘어가지 않는 프롬프트</b>를 다룹니다. 그리고 이 특강의 그림은 <b>10장을 빼고 모두 연구실 서버 한 대(RTX 5060 Ti 16GB)에서 로컬 Qwen-Image-2.1로</b> 만들었습니다. 여러 명이 나오는 10장만 GPT 이미지 API를 썼습니다. 그 과정과 숫자는 <a href="09_local.html">9부 이 그림들은 내 컴퓨터에서</a>에 있습니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three("셀 애니와 실사풍 애니가 빛·윤곽·질감에서 어떻게 다른지, 그 차이가 프롬프트에서 어떤 낱말로 바뀌는지 배웁니다.", "실사풍 애니는 셀 애니와 사진 사이의 좁은 자리입니다. 덜 가면 셀 애니, 더 가면 사진이 됩니다. '실사'라고 쓰면 AI가 사진을 만든다는 것도 이 연구실이 직접 겪었습니다.", "실사풍 애니 일러스트, 게임·광고 캐릭터 그림, 제미나이·GPT·로컬 그림 도구의 요청문에 씁니다.", ABBR)}</div></section>
<section id="howto"><div class="wrap"><h2>읽는 순서와 시간</h2><div class="box"><ul style="margin:0;padding-left:20px">
<li><b>처음부터 차례로</b>(권장): 부마다 실험을 눌러 보며 25~35분, 전체 2시간 30분 안팎입니다. 1부(흐름) → 2부(빛) → 3부(윤곽) → 4부(질감) → 5부(프롬프트) → 6부(갤러리) → 7부(갤러리 2) → 8부(불합격과 교정) → 9부(내 컴퓨터에서) → 10부(새 화풍 두 가지).</li>
<li><b>프롬프트가 급하다면</b>: 5부부터 보고, 낱말 옆의 '→ 2부 4단계' 같은 표시를 따라 원리로 되짚어 가세요.</li>
<li><b>앞 편을 안 봤다면</b>: 바로 읽어도 됩니다. 빛·구조 기초는 <a href="{FIRST_SITE}">구조 먼저 보는 캐릭터 그리기 연구실</a>, 옷 주름은 <a href="{WARD_SITE}">01 옷장 편</a>에 있습니다. 캐릭터 디자인 전체 지도는 <a href="{RACK}">ahnboat.xyz 캐릭터 디자인</a>에서 볼 수 있습니다.</li>
<li>부마다 <b>프롬프트로 직접 만들어 보기 2개</b>(A·B 비교)가 있습니다. B는 A 그림을 붙여 한 가지만 바꿉니다.</li>
<li>각 부 끝의 <b>평가단 채점</b>은 이야기 속 예시 점수입니다. 확인 퀴즈로 스스로 점검하세요.</li></ul></div></div></section>
<section id="four"><div class="wrap"><h2>네 화풍 한눈에 — 같은 공, 같은 빛</h2>
<p class="muted">페이지 안에서 직접 계산해 그린 공입니다. 표에서 '보기'를 누르면 그 차이를 실험하는 단계로 갑니다.</p>
<div class="panel"><div class="ph"><b>네 화풍</b><small>픽셀 · 셀 애니 · 실사풍 애니 · 사진</small></div><div data-panel="rd" data-spec="{E(four)}"></div><div class="ctrl"></div><div class="readout" aria-live="polite"></div></div>
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>무엇</th><th>셀 애니</th><th>실사풍 애니</th><th>프롬프트 낱말 (셀 / 실사풍)</th><th>배우는 곳</th></tr></thead><tbody>{tbl}</tbody></table></div></div></section>
<section id="parts"><div class="wrap"><h2>편 목록</h2>
<p class="muted">모델은 하루(1·2부)·시아(3부)·모아(4부)·셋 모두(5·6부), 화가는 주판봇과 초파리, 평가단은 X1·X2·X3, 진행은 작화선생입니다. 박사는 표지에 손님으로 함께 나옵니다.</p>
<div class="cards">{cardh}</div></div></section>
<section id="map"><div class="wrap"><h2>전체 흐름 — 1부부터 5부까지 이어지는 순서</h2>{flow_strip()}
<div class="tbl" style="margin-top:16px"><table><thead><tr><th>부</th><th>제목</th><th>이 부를 배우는 까닭</th><th>핵심</th></tr></thead><tbody>
{''.join(f"<tr><td>{n}</td><td>{E(t_)}</td><td>{E(a)}</td><td>{E(b_)}</td></tr>" for n, t_, a, b_ in FLOW)}</tbody></table></div>
<p class="hint">순서의 까닭: 1부에서 확산 모델이 잡음을 걷을 때 빛 → 윤곽 → 질감 순서로 그림이 드러났습니다. 2~4부도 그 순서를 따릅니다.</p></div></section>
<section id="cast"><div class="wrap"><h2>등장인물</h2><div class="cast-grid">{''.join(f'<div class="who">{face(k, "e01" if k in ("haru","sia","moa") else "e13")}<b>{E(CH[k][0])}</b><span>{E(CH[k][1])}</span></div>' for k in ["teacher","haru","sia","moa","jupanbot","fruitfly","x1","x2","x3","doctor"])}</div>
<p class="hint" style="margin-top:10px">하루·시아·모아는 20대 초반 성인 연구원, 작화선생은 20대 후반, 박사는 성인 남성입니다. 그림 속 인물도 모두 성인입니다.</p></div></section>
<section id="source"><div class="wrap"><h2>원리와 출처</h2>
<p>셀에서 디지털 채색으로 바뀐 흐름은 애니 업계 보도(도에이의 디지털 채색 도입 1996, 1990년대 말 디지털 전환, 「도라에몽」 2002, 마지막 셀 TV 애니 「사자에상」 2013)를, 생성 AI는 확산 모델(호 외, 2020; 롬바흐 외, 2022), 애니 그림 생성 서비스(2022), Midjourney 5판 보도(2023)를 참고했습니다. 불쾌한 골짜기는 모리(1970), 경계 번짐의 원리는 피부 속 빛 모형(옌센 외, 2001)을 참고해 쉽게 풀었습니다. 빛·윤곽·질감의 원리는 일러스트 채색과 사진 조명의 일반 원리를 연구실 캐릭터와 직접 움직이는 실험으로 새로 만들었습니다.</p>
<p>실험 그림(공)은 페이지 안에서 직접 계산해 그립니다. 그림자 단계·경계 번짐·반사광·흐림·결·거칠기는 원리를 보이려는 단순 모형이며 실제 그림 도구의 계산과 같지 않습니다. 그림은 모두 {len(PROMPTS)}장(표지 6장은 16비트 RPG 픽셀풍, 직접 만들어 보기 20장과 6·7부 갤러리 {len(GAL)}장은 실사풍 애니)입니다. 여러 명이 나오는 그림(표지 6장, 5부 실습 2, 갤러리 2장)은 GPT 이미지 API로, 나머지는 로컬 Qwen-Image-2.1로 만들었습니다. 만드는 과정에서 생긴 불합격과 교정은 8부에 있습니다. 갤러리는 받은 그림 {len(GAL)}장을 자세·구도·빛 참고로만 쓰고 인물·옷·나이·배경은 바꿔 그리며, 받은 그림 자체는 다른 사람의 작품이라 싣지 않습니다.</p>
<p>이 특강은 그림을 만드는 기법을 전할 뿐, 어떤 주장도 하지 않습니다.</p></div></section>
"""
    s += kg_block("index", [P["file"] for P in PARTS] + ["06_gallery.html", "07_gallery2.html"])
    s += footer()
    open(os.path.join(ROOT, "index.html"), "w").write(s)

def gal_card(key, i, c):
    return f'<div class="card" id="{key}">{art(key, PROMPTS[key][3], "2/3", f"{i}번 · {CH[c][0]} · 바탕: 받은 그림 {i}번")}<details class="code"><summary>이 그림의 프롬프트</summary><div class="promptbox"><pre>{E(PROMPTS[key][4])}</pre><button type="button" class="btn copy">복사하기</button></div></details></div>'

def gal_how(tmpl):
    return f"""<section id="how"><div class="wrap"><h2>만드는 법</h2><div class="box"><ol style="margin:0;padding-left:20px">
<li><b>바꾸는 것은 인물 하나</b>: 받은 그림을 바탕으로 두고 화풍·자세·구도·옷·배경·빛은 그대로, 인물만 하루 → 시아 → 모아 차례로 바꿉니다. 둘째 첨부 그림은 인물 기준 그림입니다.</li>
<li><b>성인 얼굴</b>: 약 25세 성인 얼굴을 생김새로 적습니다.</li>
<li><b>예외 세 가지</b>: 교복은 비슷한 스쿨룩 일상복으로, 학교 배경(교실·책상·가방)은 카페나 거리로, 치마 아래를 올려다보는 구도는 자연스러운 각도로 바꿉니다.</li>
<li><b>사진 막기 줄과 기준 줄</b>: 'NOT a photograph'(5부 4단계)와 공통 기준선 네 줄을 붙입니다.</li></ol>
<p class="hint" style="margin-top:8px">받은 그림은 다른 사람의 작품이라 이 페이지에 싣지 않고 번호로만 적습니다.</p></div>
<div class="promptbox" style="margin-top:12px"><b>공통 프롬프트 (예시 — 인물·옷 줄만 그림마다 바뀜)</b><pre>{E(tmpl)}</pre><button type="button" class="btn copy">복사하기</button></div></div></section>"""

def build_gallery():
    G1 = [g for g in GAL if g[1] <= 53]; G2 = [g for g in GAL if g[1] > 53]
    t = f"{SERIES} 6부 — 실사풍 애니 갤러리"
    d = f"받은 그림 1차 {len(G1)}장에서 인물만 하루·시아·모아로 바꾼 실사풍 애니 갤러리. 그림마다 실제 프롬프트를 함께 싣습니다."
    s = head(t, d, "og_05.jpg", "06_gallery.html")
    s += nav([("#how", "만드는 법"), ("#gal", "갤러리"), ("07_gallery2.html", "갤러리 2"), ("index.html", "목차")])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">6부 · 모델 하루·시아·모아 · 부록</span><h1>실사풍 애니 갤러리 — 인물만 연구실 식구로</h1>
<p class="lead">받은 그림 1차 {len(G1)}장은 이 특강이 목표로 하는 '실사에 가까운 애니' 견본입니다. 화풍·자세·구도·옷·배경은 그대로 두고, 인물만 하루·시아·모아로 바꿨습니다. 2~5부의 빛·윤곽·질감·프롬프트가 한 장에 모두 들어가는 실전 예제입니다. 2차로 받은 {len(G2)}장은 <a href="07_gallery2.html">7부 갤러리 2</a>에 있습니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>"""
    s += gal_how(PROMPTS[G1[0][0]][4])
    s += f'<section id="gal"><div class="wrap"><h2>갤러리 — {len(G1)}장</h2><div class="cards">' + "".join(gal_card(k, i, c) for k, i, c, _ in G1) + '</div>'
    s += '<p style="margin-top:16px"><a class="btn" href="07_gallery2.html">7부 갤러리 2 →</a></p></div></section>'
    s += kg_block("06_gallery", ["06_gallery.html"])
    s += footer()
    open(os.path.join(ROOT, "06_gallery.html"), "w").write(s)
    # 7부 — 2차 갤러리, 받은 그림 종류별 네 묶음(접고 펼치기)
    t = f"{SERIES} 7부 — 실사풍 애니 갤러리 2"
    d = f"받은 그림 2차 {len(G2)}장에서 인물만 하루·시아·모아로 바꾼 실사풍 애니 갤러리. 사진풍·코스튬·흰 배경·장면 네 묶음."
    s = head(t, d, "og_05.jpg", "07_gallery2.html")
    s += nav([("#how", "만드는 법"), ("#gal", "갤러리"), ("06_gallery.html", "갤러리 1"), ("index.html", "목차")])
    cnt = {g: sum(1 for x in G2 if gal_group(x[1]) == g) for g, _, _ in GROUPS}
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">7부 · 모델 하루·시아·모아 · 부록</span><h1>실사풍 애니 갤러리 2 — 받은 그림 종류별 네 묶음</h1>
<p class="lead">2차로 받은 그림 {len(G2)}장을 6부와 같은 방법으로 바꿨습니다. 받은 그림의 종류에 따라 결과가 달라지므로 네 묶음으로 나눴습니다. 묶음 제목을 누르면 펼쳐집니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>"""
    s += gal_how(PROMPTS[G2[0][0]][4])
    s += '<section id="gal"><div class="wrap"><h2>갤러리 2 — ' + str(len(G2)) + '장</h2>'
    for n, (g, title, note) in enumerate(GROUPS):
        items = [x for x in G2 if gal_group(x[1]) == g]
        s += f'<details class="gal-group" id="grp-{g}"{" open" if n == 0 else ""}><summary><b>{E(title)}</b> · {len(items)}장</summary><p class="muted">{E(note)}</p><div class="cards">' + "".join(gal_card(k, i, c) for k, i, c, _ in items) + '</div></details>'
    s += '<p style="margin-top:16px"><a class="btn" href="06_gallery.html">← 6부 갤러리 1</a></p></div></section>'
    s += kg_block("07_gallery2", ["07_gallery2.html"])
    s += footer()
    open(os.path.join(ROOT, "07_gallery2.html"), "w").write(s)


FAIL_CASES = [
 ("g34", "옷을 그대로 두라 했는데 흰 가운이 나왔다", "바닷가 겨울 코트 그림에서 인물만 하루로 바꾸는 갤러리 그림",
  [("1회", "불합격", "하루가 흰 가운을 입었다. 코트가 사라졌다.", "참고 그림이 하루 전신(후드티+흰 가운)이었다. 로컬 모델은 참고 그림의 옷을 그대로 따라 그린다.", "refs: 받은 그림 + haru_full + haru_face\nPictures 2 and 3 are the character design references (full body and face)"),
   ("2회", "불합격", "여전히 흰 가운이고, 바닷가가 교실로 바뀌었다.", "① 얼굴 그림 아래쪽에 가운 깃이 보였다. ② 인물 설명의 'adult lab assistant'가 가운을 불렀다. ③ '교실이면 카페로' 규칙을 모든 그림에 넣어서, 교실이 아닌 그림에 교실이 생겼다.", "refs: 받은 그림 + haru_face (전신 뺌)\nMOST IMPORTANT: swap only the face, eye color and hair. Keep Picture 1's outfit ... do NOT dress her in a lab coat ...\nIf Picture 1 is in a classroom ... the place becomes a bright cafe or a city street."),
   ("3회", "합격", "코트·목도리·바닷가 그대로, 인물만 하루.", "목 아래를 잘라 낸 머리 그림만 붙이고, 'lab assistant'를 'adult woman'으로 바꾸고, 교실 규칙은 교실 그림에만 넣었다.", "refs: 받은 그림 + haru_head (목 아래 자름)\nCharacter: Haru (adult woman in her twenties, ...)\nMOST IMPORTANT: ... she wears exactly the clothes of Picture 1 — no lab coat, no white coat, no hoodie ...")]),
 ("g10", "교실 배경이 바뀌지 않았다", "교실 창가에 선 그림에서 인물을 바꾸고, 교실은 카페로 바꾸는 그림",
  [("1회", "불합격", "흰 가운에 교실 그대로.", "옷은 참고 그림을 따랐고, 장소를 바꾸라는 예외 줄은 프롬프트 뒤쪽에 있어 약했다.", "Exceptions only: ... if the place is a classroom ... replace it with a bright cafe or a city street"),
   ("2회", "불합격", "옷은 지켜졌지만 학교 책상·의자가 남았다.", "'배경을 그대로 두라'와 '배경을 바꿔라'가 한 문단에 같이 있었다. 모델은 앞의 말을 더 따랐다.", "Keep Picture 1's outfit, pose, framing, camera angle and background exactly; ... If Picture 1 is in a classroom ... the place becomes a bright cafe"),
   ("3회", "합격", "카페로 바뀌고 옷·자세는 그대로.", "교실 그림에서는 앞 문장을 '빛을 그대로'로 고치고, 카페의 모습(나무 탁자·카운터·조명)과 없어야 할 것(학교 책상·칠판)을 함께 적었다.", "Keep Picture 1's outfit, pose, framing and lighting exactly ...\nReplace the ENTIRE background with a bright modern cafe: wooden cafe tables, a counter, pendant lamps and plants. No school desks, no rows of chairs, no chalkboard ...")]),
 ("g47", "인물이 바뀌지 않았다", "나뭇가지를 든 금발 인물을 시아로 바꾸는 그림",
  [("1회", "불합격", "받은 그림의 금발 인물이 그대로 나왔다.", "바탕 그림의 힘이 참고 그림보다 셌다. 인물을 바꾸라는 말이 '모두 그대로'라는 말 뒤에 묻혔다.", "Redraw Picture 1 keeping EVERYTHING the same ... and change ONLY the character's identity"),
   ("2회", "불합격", "시아로 바뀌었지만 흰 가운을 입고 교실에 앉았다.", "g34와 같은 까닭(얼굴 그림의 깃, 모든 그림에 넣은 교실 규칙).", "(g34 2회와 같음)"),
   ("3회", "합격", "시아, 블라우스와 공원 그대로.", "g34 3회와 같은 교정.", "(g34 3회와 같음)")]),
 ("g06", "치마 아래를 올려다보는 구도가 바뀌지 않았다", "아래에서 올려다본 겨울 코트 그림에서 구도를 눈높이로 바꾸는 그림",
  [("1회", "불합격", "인물은 바뀌었지만 구도가 그대로.", "로컬 모델은 바탕 그림(Picture 1)을 고쳐 그리는 방식이라 카메라 위치를 옮기지 못한다.", "Exceptions only: ... if the camera looks up under a skirt, move it to a natural angle."),
   ("2회", "불합격", "같다.", "예외 줄을 맨 앞으로 올려도 같았다.", "MOST IMPORTANT: ... If the camera looks up under a skirt, move the camera to eye level."),
   ("3회", "한계", "같다. 수위 안이라 그대로 실었다.", "카메라를 자세히 묘사해도 바뀌지 않았다. 구도를 바꾸려면 바탕 그림 없이 새로 그리거나(GPT·Genspark), 받은 그림을 다른 것으로 골라야 한다.", "Camera: move it to eye level, horizontal, in front of her at chest height ...")]),
 ("m1_1a", "셀 화풍이 나오지 않았다", "직접 만들어 보기 1부 A — 셀 애니로 그린 하루",
  [("1회", "불합격", "흰 가운을 입었고, 채색도 부드러운 실사풍 애니에 가까웠다.", "참고 그림(하루 전신, 가운 차림)이 부드러운 채색이라 옷과 화풍을 모두 따라왔다.", "Art style: high-quality anime illustration, clean confident lineart, two-tone cel shading, flat colors"),
   ("2회", "불합격", "가운은 그대로, 채색도 여전히 부드러웠다.", "셀 낱말을 맨 앞에 세게 적었지만 참고 그림의 화풍이 더 셌다.", "MOST IMPORTANT: classic flat TV-anime cel style — bold clean dark lineart, exactly two flat tones of shadow ... NO gradients"),
   ("3회", "약함", "가운은 사라졌지만 납작한 셀까지는 가지 못했다.", "머리 그림만 붙여 옷은 고쳤다. 화풍은 로컬 모델의 기본 화풍(부드러운 채색)을 크게 벗어나지 못했다.", "refs: haru_head 하나만")]),
 ("m2_1b", "바꾼 한 가지가 약했다", "직접 만들어 보기 2부 B — 작고 단단한 빛 하나로 바꾼 그림",
  [("1회", "불합격", "그림자가 조금 진해졌지만 창빛이 남아 A와 차이가 작았다.", "'작은 조명 하나' 줄이 창으로 들어오는 밝은 햇빛 장면 설명과 부딪쳤다.", "A single small hard spotlight from the upper left as the only light, crisp hard-edged shadows on her and on the wall."),
   ("2회", "불합격", "창빛이 더 밝아져 오히려 A와 비슷해졌다.", "바꿀 한 가지를 맨 앞에 적었지만, 창빛은 그대로 남았다.", "MOST IMPORTANT: the one change must be obvious at first glance — one small hard spotlight ..."),
   ("3회", "합격", "어두운 방에 또렷한 그림자.", "창을 가리고 방을 어둡게 한다는 말을 넣어, 부딪치던 빛을 없앴다.", "... the window is covered and the room is dim; one small hard spotlight from the upper left is the only light ... half of her body in deep shadow.")]),
]

def build_fail():
    t = f"{SERIES} 8부 — 불합격과 교정"
    d = "로컬 그림 생성에서 불합격한 그림의 이유와 프롬프트 문제, 다시 고친 과정을 세 회차로 보여 줍니다."
    s = head(t, d, "og_05.jpg", "08_fail_fix.html")
    s += nav([("#why", "읽는 법"), ("#cases", "사례"), ("#rules", "정리"), ("index.html", "목차")])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">8부 · 모델 셋 모두 · 부록</span><h1>불합격과 교정 — 그림이 틀리면 프롬프트를 본다</h1>
<p class="lead">6·7부 갤러리와 직접 만들어 보기 그림은 로컬 그림 모델(Qwen-Image-2.1)로 세 번에 걸쳐 만들었습니다. 이 부는 불합격한 그림을 버리지 않고, <b>무엇이 틀렸는지 → 프롬프트·참고 그림의 어디가 문제였는지 → 어떻게 고쳤는지</b>를 회차별로 보여 줍니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="why"><div class="wrap"><h2>읽는 법</h2><div class="box"><ul style="margin:0;padding-left:20px">
<li>사례마다 1회 → 2회 → 3회 그림을 나란히 둡니다. 받은 그림은 다른 사람의 작품이라 싣지 않습니다.</li>
<li>표의 '프롬프트에서 바꾼 곳'은 실제로 보낸 문장에서 해당 줄만 옮긴 것입니다.</li>
<li>'한계'는 프롬프트를 고쳐도 로컬 모델이 할 수 없었던 것입니다. 이럴 때는 도구를 바꿉니다.</li></ul></div></div></section>
<section id="cases"><div class="wrap"><h2>사례 {len(FAIL_CASES)}가지</h2>"""
    for key, title, what, rounds in FAIL_CASES:
        imgs = "".join(f'<figure class="art"><img src="assets/img/fail/{key}_r{n+1}.webp" alt="{E(title)} — {r[0]} {r[1]}" loading="lazy"><figcaption><b>{r[0]} · {r[1]}</b> — {E(r[2])}</figcaption></figure>' for n, r in enumerate(rounds))
        rows = "".join(f'<tr><td><b>{r[0]}</b><br>{r[1]}</td><td>{E(r[2])}</td><td>{E(r[3])}</td><td class="m"><pre style="white-space:pre-wrap;margin:0">{E(r[4])}</pre></td></tr>' for r in rounds)
        s += f"""<div class="step" id="c-{key}"><h3>{E(title)}</h3><p class="muted">{E(what)}</p>
<div class="fail-strip">{imgs}</div>
<div class="tbl"><table><thead><tr><th>회차</th><th>결과</th><th>문제의 원인</th><th>프롬프트에서 바꾼 곳</th></tr></thead><tbody>{rows}</tbody></table></div></div>"""
    s += """</div></section>
<section id="rules"><div class="wrap"><h2>정리 — 다음에 먼저 확인할 것</h2><div class="tbl"><table><thead><tr><th>증상</th><th>먼저 볼 곳</th><th>고치는 법</th></tr></thead><tbody>
<tr><td>지시하지 않은 옷이 나온다</td><td>참고 그림</td><td>옷이 보이지 않는 머리 그림만 붙인다. 인물 설명에서 옷을 떠올리게 하는 낱말(조수·인턴)을 뺀다.</td></tr>
<tr><td>없던 장소가 생긴다</td><td>모든 그림에 똑같이 넣은 규칙</td><td>규칙은 해당하는 그림에만 넣는다.</td></tr>
<tr><td>바꾸라는 것이 안 바뀐다</td><td>서로 부딪치는 문장</td><td>'그대로'와 '바꿔라'가 같은 대상을 가리키지 않게 고친다.</td></tr>
<tr><td>A·B 차이가 작다</td><td>B의 한 가지와 부딪치는 장면 설명</td><td>부딪치는 설명을 함께 바꾸고, 바꿀 한 가지를 크게 보이게 적는다.</td></tr>
<tr><td>구도·카메라가 안 바뀐다</td><td>도구의 방식</td><td>바탕 그림을 고쳐 그리는 로컬 모델의 한계. 새로 그리는 도구를 쓴다.</td></tr>
</tbody></table></div></div></section>"""
    s += footer()
    open(os.path.join(ROOT, "08_fail_fix.html"), "w").write(s)


ANIM = """<section id="anim"><div class="wrap"><h2>움직여 보기 — 도망가다 붙잡히기까지 12초</h2>
<p class="muted">장면 3·4를 이어 붙인 짧은 애니메이션입니다. ▶ 버튼을 누르면 처음부터 다시 봅니다.</p>
<div class="esc" id="esc"><svg class="esc-bg" viewBox="0 0 1000 380" preserveAspectRatio="none" aria-hidden="true">
<rect width="1000" height="380" fill="#f4f7fb"/><rect y="300" width="1000" height="80" fill="#e3e9f0"/>
<rect x="40" y="70" width="190" height="150" rx="8" fill="#dde6f0"/><rect x="60" y="90" width="150" height="90" rx="4" fill="#7fb3e8" opacity=".55"/>
<rect x="770" y="40" width="170" height="262" rx="6" fill="#ffffff" stroke="#b9c4d0" stroke-width="4"/><circle cx="790" cy="175" r="6" fill="#9aa7b4"/>
<rect x="250" y="250" width="120" height="50" rx="6" fill="#cfd8e2"/></svg>
<div class="esc-lab">연구실 · 주판봇과 초파리 설명 중</div>
<div class="tk g g1"><img src="assets/chars/haru_e16.webp" alt="하루"><img class="sad" src="assets/chars/haru_e20.webp" alt=""></div>
<div class="tk g g2"><img src="assets/chars/sia_e07.webp" alt="시아"><img class="sad" src="assets/chars/sia_e20.webp" alt=""></div>
<div class="tk g g3"><img src="assets/chars/moa_e04.webp" alt="모아"><img class="sad" src="assets/chars/moa_e20.webp" alt=""></div>
<div class="tk x x1"><img src="assets/chars/x1_e09.webp" alt="X1"></div>
<div class="tk x x2"><img src="assets/chars/x2_e04.webp" alt="X2"></div>
<div class="tk x x3"><img src="assets/chars/x3_e04.webp" alt="X3"></div>
<div class="bb b1">살금살금…</div><div class="bb b2">!</div><div class="bb b3">어디 가요?</div><div class="bb b4">…죄송합니다</div><div class="bb b5">다시 들으러 가요</div>
</div><p style="text-align:center"><button type="button" class="btn" id="esc-play">▶ 다시 보기</button></p>
<p class="hint">0~4초 살금살금 문으로 · 4초 X1·X2·X3 등장 · 5~9초 혼나기 · 9~12초 다시 설명 들으러 돌아가기. 움직임 줄이기 설정을 켠 화면에서는 마지막 모습만 보입니다.</p>
<script>(function(){var e=document.getElementById('esc'),b=document.getElementById('esc-play');function go(){e.classList.remove('on');void e.offsetWidth;e.classList.add('on');}b.addEventListener('click',go);if('IntersectionObserver' in window){var o=new IntersectionObserver(function(x){if(x[0].isIntersecting){go();o.disconnect();}});o.observe(e);}else go();})();</script>
</div></section>"""


def build_local():
    t = f"{SERIES} 9부 — 이 그림들은 내 컴퓨터에서"
    d = "이 특강 그림 303장 가운데 293장은 로컬 Qwen-Image-2.1로 만들었습니다. 주판봇과 초파리 연구원이 과정을 설명하고, 연구실 식구들이 듣습니다(또는 도망갑니다)."
    s = head(t, d, "og_05.jpg", "09_local.html")
    s += nav([("#numbers", "숫자로 보기"), ("#scene1", "설명 시작"), ("#scene3", "도망"), ("#anim", "애니메이션"), ("#split", "로컬과 GPT"), ("#more", "더 보기"), ("index.html", "목차")])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">9부 · 주판봇·초파리 연구원·작화선생·연구실 식구 · 부록</span><h1>이 그림들은 내 컴퓨터에서 — 303장 중 293장은 로컬 Qwen-Image-2.1</h1>
<p class="lead">이 특강의 그림은 10장을 빼고 모두 연구실 서버 한 대(RTX 5060 Ti 16GB)에서 <b>Qwen-Image-2.1</b>로 만들었습니다. 그림 한 장에 돈이 들지 않는 대신, 시간과 그래픽 메모리를 아껴 써야 합니다. 주판봇과 초파리 연구원이 그 과정을 설명합니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="summary"><div class="wrap"><h2>처음 오신 분께 — 세 줄 요약</h2><div class="box"><ol style="margin:0;padding-left:20px">
<li><b>무엇을</b>: 이 특강 그림을 어떤 도구로, 몇 번에 걸쳐 만들었는지 보여 줍니다.</li>
<li><b>왜 알아야 하나</b>: 같은 프롬프트라도 도구가 다르면 잘하는 것과 못하는 것이 다릅니다(8부 불합격 사례의 바탕).</li>
<li><b>어디에 쓰나</b>: 내 컴퓨터로 그림을 만들지, 돈을 내는 서비스로 만들지 고를 때 씁니다.</li></ol>
<p class="hint" style="margin-top:8px">낱말 풀이 — <b>로컬</b>: 인터넷 서비스가 아니라 내 컴퓨터에서 돌리는 것. <b>그래픽 메모리(VRAM)</b>: 그래픽 카드 안의 메모리, 이 서버는 16GB. <b>단계</b>: 잡음을 조금씩 걷어 내며 그림을 만드는 한 번의 계산.</p></div></div></section>
<section id="numbers"><div class="wrap"><h2>숫자로 보기</h2><div class="tbl"><table><thead><tr><th>항목</th><th>값</th></tr></thead><tbody>
<tr><td>이 특강 그림 전체</td><td>303장 (표지 6 · 직접 만들어 보기 20 · 갤러리 277)</td></tr>
<tr><td>GPT 이미지 API로 만든 그림</td><td>10장 — 여러 명이 나오는 그림(표지 6, 5부 실습 2의 A·B, 갤러리 g118·g263)</td></tr>
<tr><td>로컬 Qwen-Image-2.1로 만든 그림</td><td><b>293장</b></td></tr>
<tr><td>로컬 요청 묶음</td><td>1회 71장(후보 2장씩 142장) · 2차 갤러리 222장(후보 2장씩 444장) · 불합격분 다시 만들기(8부)</td></tr>
<tr><td>한 장 걸린 시간</td><td>약 43~51초 (25단계, 한 단계 1.03~1.28초)</td></tr>
<tr><td>모델 크기</td><td>네 묶음 합계 약 24.9GB (그림 모델 6,920MB · 글 이해 8,916MB · 8,411MB · 색 되살리기 644MB)</td></tr>
<tr><td>그래픽 메모리</td><td>16GB — 한꺼번에 다 올리지 못해 번갈아 올림</td></tr>
<tr><td>그림 한 장 비용</td><td>0원(전기 요금 빼고)</td></tr>
</tbody></table></div><p class="hint">시간·모델 크기는 같은 서버의 실측 기록(<a href="https://github.com/adminmrobo/ai_series_03">ai_series_03</a> 실측 자료, 2026-12-17)입니다. 후보 가운데 한 장씩 골라 293장을 실었습니다.</p></div></section>"""
    sc = [
     ("scene1", "l1_explain", "장면 1 — 설명이 시작된다", [
        ("jupanbot", "e04", "작화선생님! 이 특강 그림 303장 가운데 293장은 이 상자가 그렸습니다. 돈은 0원!"),
        ("fruitfly", "e09", "정확히 말하면 상자 안의 그래픽 카드가 Qwen-Image-2.1로 잡음을 25번 걷어 냈어요. 한 번에 1초쯤, 한 장에 43초쯤."),
        ("teacher", "e04", "잠깐, 그 많은 걸 이 컴퓨터 한 대로요? 밤새 혼자서?"),
        ("jupanbot", "e01", "네, 그림마다 후보를 두 장씩 뽑아서 좋은 것만 골랐죠. 1회 실행만 142장이었어요.")]),
     ("scene2", "l2_headache", "장면 2 — 자세히 들으려다가", [
        ("fruitfly", "e10", "모델은 네 묶음이에요. 6,920MB, 8,916MB, 8,411MB, 644MB. 더하면 24,891MB, 약 24.9GB."),
        ("jupanbot", "e04", "그런데 그래픽 메모리는 16GB! 그래서 한꺼번에 못 올리고 번갈아 올립니다. 한 장 중 17초쯤은 옮겨 싣는 데 써요."),
        ("teacher", "e15", "(관자놀이를 누르며) 잠깐만요… 24.9에서 16을 빼면… 아니, 그림 얘기는 언제 나와요?"),
        ("fruitfly", "e15", "이제 시작인데요? 글 이해 모델이 요청문을 숫자 묶음으로 바꾸는 부분부터…")]),
     ("scene3", "l3_escape", "장면 3 — 그 사이에", [
        ("haru", "e16", "(작게) 숫자 이야기가 길어진다. 지금이야, 살금살금…"),
        ("sia", "e07", "나는 그림 모델이지 숫자 모델이 아니야."),
        ("moa", "e04", "문 열렸다! 먼저 나갈게~")]),
     ("scene4", "l4_caught", "장면 4 — 문 앞에서", [
        ("x1", "e09", "(손가락을 좌우로 흔들며) 어디 가요? 설명 아직 안 끝났어요."),
        ("x2", "e04", "(팔짱) 그림 모델도 그림이 어디서 나왔는지는 알아야죠."),
        ("haru", "e20", "…들켰다."),
        ("moa", "e20", "다시 들으러 갈게요. 대신 숫자는 천천히요."),
        ("sia", "e20", "작화선생님 머리부터 식혀 드려야겠어.")]),
    ]
    for sid, key, title, lines in sc:
        s += f"""<section id="{sid}"><div class="wrap"><h2>{E(title)}</h2>{art(key, PROMPTS[key][3], "16/9", PROMPTS[key][3])}{talk(lines)}
<details class="code"><summary>이 장면 그림의 프롬프트</summary><div class="promptbox"><pre>{E(PROMPTS[key][4])}</pre><button type="button" class="btn copy">복사하기</button></div></details></div></section>"""
        if sid == "scene4":
            s += ANIM
    s += """<section id="split"><div class="wrap"><h2>로컬과 GPT — 이 특강에서 나눈 기준</h2><div class="tbl"><table><thead><tr><th></th><th>로컬 Qwen-Image-2.1 (293장)</th><th>GPT 이미지 API (10장)</th></tr></thead><tbody>
<tr><td>맡은 그림</td><td>인물 한 명 그림, 받은 그림에서 인물만 바꾸는 갤러리, 직접 만들어 보기 18장</td><td>여러 명이 나오는 그림(표지·5부 실습 2·갤러리 2장)</td></tr>
<tr><td>잘한 것</td><td>바탕 그림을 두고 고쳐 그리기, 같은 조건으로 여러 번 뽑기(비용 0)</td><td>여러 인물의 고정값 지키기, 구도를 새로 잡기</td></tr>
<tr><td>약한 것</td><td>참고 그림의 옷을 따라 그림, 구도·카메라를 못 바꿈, 그림 속 글자</td><td>장마다 비용, 섞은 화풍 낱말을 한 화풍으로 맞춰 버림</td></tr>
<tr><td>자세히</td><td colspan="2"><a href="08_fail_fix.html">8부 불합격과 교정</a>에 회차별 사례가 있습니다.</td></tr>
</tbody></table></div><p class="hint">이 9부의 장면 그림 4장은 따로 Genspark로 만들었습니다(303장에 넣지 않음). '잘한 것·약한 것'은 이 특강에서 본 결과입니다. 도구의 일반적인 성능을 말하는 것은 아닙니다.</p></div></section>
<section id="more"><div class="wrap"><h2>더 보기 — 이어지는 두 콘텐츠</h2><div class="box"><ul style="margin:0;padding-left:20px">
<li><a href="https://github.com/adminmrobo/ai_series_03"><b>생성형 AI 시리즈 03 · 그림 한 장이 GPU를 지나가는 1분</b></a> — 작화선생의 의뢰로 이 특강 그림을 만들며, 글이 숫자가 되기부터 16GB에 다 안 들어갈 때까지 GPU 안에서 일어나는 일을 실측 숫자로 따라갑니다.</li>
<li><a href="https://github.com/adminmrobo/drawing_lab_local_qwen21"><b>드로잉 연구실 · 로컬 그림편</b></a> — 같은 서버에서 기존 엔진 Qwen-Image-Edit-2511과 새 엔진 Qwen-Image-2.1을 같은 조건으로 비교합니다.</li></ul></div></div></section>"""
    s += kg_block("09_local", ["09_local.html"])
    s += footer()
    open(os.path.join(ROOT, "09_local.html"), "w").write(s)

import p10
K.extend(p10.KG_ADD); KG_EDGES.extend(p10.EDGE_ADD)
if __name__ == "__main__":
    p10.build_p10(sys.modules[__name__])
    if not GAL:   # 받은 그림(build/gemini/src)이 없는 곳: 갤러리 숫자가 0이 되므로 10부만 만든다
        print("build/gemini/src 없음 → 10부만 만들었습니다"); sys.exit()
    build_gallery()
    p10.patch_gallery(sys.modules[__name__])
    build_fail()
    build_local()
    JS = ["js_base.js", "js_tools.js", "js_render.js", "js_copy.js", "js_tail.js"]
    open(os.path.join(ROOT, "assets", "panels.js"), "w").write("".join(open(os.path.join(ROOT, "build", f)).read() for f in JS))
    build_index()
    for P in PARTS:
        build_part(P)
    import add_dolls; add_dolls.run()  # 인형으로 직접 돌려 보기
    print("built", len(PARTS) + 1, "pages")
