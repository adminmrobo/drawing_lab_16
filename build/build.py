# -*- coding: utf-8 -*-
"""구조 먼저 그리기 연구실 16 · 실사 이미지 특강 — 페이지 빌드. python3 build/build.py
그림 파일(assets/img/{키}.webp)이 있으면 넣고, 없으면 '그림 준비 중' 자리만 둔다."""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import PARTS, BASELINE, FITLINE
from make_requests import PROMPTS, CONV_OF, ATTACH_OF, MAKE, GAL
ALT, MAKE_RES = {}, {}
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
SERIES = "구조 먼저 그리기 연구실 16 · 실사 이미지 특강"
E = html.escape
CH = {
 "doctor": ("박사", "해설. 짙은 머리의 흰 줄, 굵은 눈썹, 청록 사각 안경"),
 "haru": ("조수 하루", "모델(1·2·5부) + 수식 상자 담당. 정수리 번 2개와 앞머리 가운데 남색 줄"),
 "sia": ("시아", "인턴1 · 모델(3·5부). 흑발, 머리 장식 없음"),
 "moa": ("모아", "인턴2 · 모델(4·5부). 흰 프릴 머리띠와 왼쪽 귀 위 흰 리본"),
 "jupanbot": ("주판봇", "화가 A. '실사 = 매끈하고 자세하게'로 서두르다 틀린다"),
 "fruitfly": ("초파리 연구원", "화가 B. 손잡이를 하나씩 움직여 원리를 확인한다"),
 "x1": ("X1", "평가단. 사진처럼 보이는지 본다"),
 "x2": ("X2", "평가단. 원리를 본다"),
 "x3": ("X3", "평가단. 자연스러움과 같은 사람인지 본다"),
}
COLOR = {"doctor": "doc", "haru": "asst", "fruitfly": "fly", "jupanbot": "robo", "sia": "sia", "moa": "moa", "x1": "x", "x2": "x", "x3": "x"}
ABBR = [("실사풍", "사진기로 찍은 것처럼 보이게 만든 그림. 눈이 아니라 사진을 닮는다"),
        ("셀 그림자", "그림자를 두세 단계로 끊어 칠하는 애니메이션 채색"),
        ("반사광", "바닥·벽에서 튀어 와 그림자 쪽을 살짝 밝히는 빛"),
        ("접촉 그림자", "물체가 바닥에 닿은 곳의 좁고 가장 진한 그림자"),
        ("피부 속 빛", "빛이 피부 속으로 들어갔다 퍼져 나오는 현상. 그림자 경계와 귀가 붉게 번진다"),
        ("반그림자(흐린 띠)", "그림자 가장자리의 흐린 부분. 광원이 클수록 넓다"),
        ("대비", "두 곳의 밝기 차이. 선이 없는 사진에서 윤곽을 만든다"),
        ("f값(조리개)", "렌즈 구멍 크기를 나타내는 수. 작을수록 배경이 흐리다"),
        ("가장자리 빛(림 라이트)", "인물 뒤에서 비춰 가장자리에 가는 빛 띠를 만드는 조명"),
        ("거칠기", "표면이 얼마나 거친가. 거칠수록 하이라이트가 넓고 약하다"),
        ("확산 모델", "잡음에서 출발해 한 단계씩 잡음을 걷어 그림을 만드는 생성 AI"),
        ("피팅 모델 기준", "이 프로젝트의 실사 그림 기준: 가상의 성인 피팅 모델을 패션몰 상품 사진처럼 찍은 모습"),
        ("기준 줄", "요청문 끝에 붙이는 성인·방송 수준·교복 금지·실존 인물 금지 줄과 피팅 모델 줄")]
K = [
 ("concept/photo-not-eye", "Concept", "실사풍은 사진기를 닮는다", "Photorealism imitates the camera", "01_history.html", "#s1", "1839 사진술, 1969 포토리얼리즘 — 눈이 아니라 사진의 성질까지"),
 ("concept/subsurface", "Concept", "피부 속 빛", "Subsurface scattering", "01_history.html", "#s2", "빛이 피부 속에서 퍼져 경계가 붉고 부드럽다(2001)"),
 ("method/denoise", "Method", "잡음 걷기", "Denoising steps", "01_history.html", "#s3", "남은 잡음 = 1 − 단계 ÷ 전체, 빛 → 윤곽 → 질감 순"),
 ("method/cost", "Method", "상품 사진 비용", "Product photo cost", "01_history.html", "#s4", "비용 = 상품 수 × 컷 수 × 한 장 값, 배수 = 한 장 값의 비"),
 ("method/shade-levels", "Method", "그림자 단계", "Shading levels", "02_light.html", "#s1", "경계 수 = 단계 수 − 1, 실사는 끊김 없음"),
 ("concept/bounce-contact", "Concept", "반사광과 접촉 그림자", "Bounce light and contact shadow", "02_light.html", "#s2", "아랫면은 바닥 빛, 닿은 곳은 가장 진하게"),
 ("concept/sss-style", "Concept", "화풍별 피부 속 빛", "Subsurface by style", "02_light.html", "#s3", "애니 0, 반실사 조금, 실사 분명하게"),
 ("method/penumbra", "Method", "광원 크기와 흐린 띠", "Light size and penumbra", "02_light.html", "#s4", "흐린 띠 폭 = 광원 지름 × 물체–바닥 ÷ 광원–물체"),
 ("method/contrast", "Method", "밝기 대비", "Luminance contrast", "03_contour.html", "#s1", "대비 = |인물 − 배경|, 선 없는 윤곽"),
 ("method/aperture", "Method", "f값과 배경 흐림", "Aperture and background blur", "03_contour.html", "#s2", "배경 흐림 ∝ 1 ÷ f값"),
 ("concept/rim", "Concept", "가장자리 빛", "Rim light", "03_contour.html", "#s3", "뒤에서 오는 빛이 선 대신 테두리를 그린다"),
 ("method/pixel-step", "Method", "픽셀 계단", "Pixel staircase", "03_contour.html", "#s4", "화소 수 = (가로 ÷ k) × (세로 ÷ k)"),
 ("concept/skin-texture", "Concept", "피부 결", "Skin texture", "04_texture.html", "#s1", "결 0은 플라스틱, 하이라이트 안에서만"),
 ("concept/knit", "Concept", "니트 짜임", "Knit texture", "04_texture.html", "#s2", "짜임마다 밝음과 그림자"),
 ("concept/hair", "Concept", "덩어리 머리와 가닥 머리", "Hair clumps and strands", "04_texture.html", "#s3", "덩어리 → 가닥, 물결 하이라이트"),
 ("method/roughness", "Method", "거칠기와 하이라이트", "Roughness and highlights", "04_texture.html", "#s4", "지수 = 220 + (10 − 220) × 거칠기"),
 ("method/style-word", "Method", "화풍 낱말", "Style keyword", "05_prompt.html", "#s1", "낱말 하나가 손잡이 여러 개 — 화풍은 하나만"),
 ("method/camera-words", "Method", "카메라 낱말", "Camera keywords", "05_prompt.html", "#s2", "렌즈 + f값, 상품 50mm f/8"),
 ("method/light-texture-words", "Method", "빛·질감 낱말", "Light and texture keywords", "05_prompt.html", "#s3", "낱말 하나 = 손잡이 하나"),
 ("method/fitting-rule", "Method", "피팅 모델 기준 줄과 일관성", "Fitting-model rule and consistency", "05_prompt.html", "#s4", "모두 맞을 확률 = p ^ n, 기준 사진 후 한 장씩"),
 ("open/uncanny", "OpenQuestion", "불쾌한 골짜기", "Uncanny valley", "01_history.html", "#s1", "거의 사람인데 조금 다르면 불편하다(1970)"),
 ("application/fitting", "Application", "패션몰 AI 피팅 모델", "AI fitting models for e-commerce", "01_history.html", "#s4", "옷 사진에서 모델 착용 사진을 만든다"),
 ("analogy/crayon", "Analogy", "크레파스와 수채화", "Crayon vs watercolor", "02_light.html", "#s1", "두 색 경계 vs 번지는 색"),
 ("analogy/flashlight", "Analogy", "손전등과 손바닥", "Flashlight through a hand", "01_history.html", "#s2", "손가락 가장자리가 붉게 빛난다"),
 ("analogy/restaurant", "Analogy", "같은 주문, 다른 식당", "Same order, different restaurant", "05_prompt.html", "#s1", "화풍 낱말이 재료와 조리법을 한꺼번에 정한다"),
]
KG = K
seq = [k[0] for k in K[:20]]
KG_EDGES = [(seq[i], "motivates", seq[i + 1]) for i in range(len(seq) - 1)] + [
 ("concept/subsurface", "explains", "concept/sss-style"), ("method/denoise", "explains", "method/shade-levels"), ("method/aperture", "usedIn", "method/camera-words"),
 ("method/penumbra", "usedIn", "method/light-texture-words"), ("concept/skin-texture", "usedIn", "method/light-texture-words"), ("method/cost", "explains", "application/fitting"),
 ("application/fitting", "usedIn", "method/fitting-rule"), ("open/uncanny", "explains", "concept/skin-texture"), ("analogy/crayon", "explains", "method/shade-levels"),
 ("analogy/flashlight", "explains", "concept/subsurface"), ("analogy/restaurant", "explains", "method/style-word")]
REFS = [
 dict(id="meisel_1980", title="Photorealism", author="Louis K. Meisel", year=1980, note="Harry N. Abrams — '포토리얼리즘'이라는 이름(1969)과 다섯 가지 정의"),
 dict(id="mori_1970", title="The Uncanny Valley (不気味の谷)", author="Masahiro Mori", year=1970, note="Energy 7(4) — 거의 사람인데 조금 다를 때의 불편함"),
 dict(id="kajiya_1986", title="The Rendering Equation", author="James T. Kajiya", year=1986, note="SIGGRAPH 1986 — 빛이 튀고 모이는 과정을 식 하나로"),
 dict(id="jensen_2001", title="A Practical Model for Subsurface Light Transport", author="Henrik Wann Jensen, Stephen R. Marschner, Marc Levoy, Pat Hanrahan", year=2001, note="SIGGRAPH 2001 — 피부 속 빛 모형(2003 아카데미 기술상)"),
 dict(id="goodfellow_2014", title="Generative Adversarial Nets", author="Ian Goodfellow et al.", year=2014, note="NeurIPS 2014 — 만드는 쪽과 가려내는 쪽이 겨루는 생성 모델"),
 dict(id="karras_2019", title="A Style-Based Generator Architecture for Generative Adversarial Networks", author="Tero Karras, Samuli Laine, Timo Aila", year=2019, note="CVPR 2019 (StyleGAN) — 실제로 없는 사람의 얼굴 사진"),
 dict(id="ho_2020", title="Denoising Diffusion Probabilistic Models", author="Jonathan Ho, Ajay Jain, Pieter Abbeel", year=2020, note="NeurIPS 2020 — 잡음을 한 단계씩 걷어 내는 확산 모델"),
 dict(id="rombach_2022", title="High-Resolution Image Synthesis with Latent Diffusion Models", author="Robin Rombach et al.", year=2022, note="CVPR 2022 — Stable Diffusion의 바탕"),
 dict(id="mj_v5_2023", title="Midjourney v5 Creates Photorealistic Images and Even Does Hands Correctly", author="PetaPixel", year=2023, note="2023-03-17 기사 — 화풍을 적지 않으면 실사, 손 오류 감소"),
 dict(id="shirvani_2026", title="Image Generation Models: A Technical History", author="Rouzbeh Shirvani", year=2026, note="arXiv:2603.07455 — VAE·GAN·확산 모델까지의 기술사"),
 dict(id="fit_2025", title="Rise of AI-Generated Fashion Shoots Offers Cost Savings for Retailers", author="PYMNTS", year=2025, note="AI 패션 촬영 서비스와 한 장 값(1달러 안팎) — 1부 4단계 예시값의 근거"),
 dict(id="prev_series", title="구조 먼저 보는 캐릭터 그리기 연구실", author="안상선", year=2026, note="첫 시리즈. 구조·빛·주름 기초. https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"),
]
def footer(pre=""):
    links = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in FOOT_LINKS) + f' · <a href="{REPO}">저장소</a>'
    refs = "".join(f"<tr><td>[{i+1}]</td><td>{E(r['author'])} ({r['year']}). {E(r['title'])}</td><td>{E(r['note'])}</td></tr>" for i, r in enumerate(REFS))
    return f"""<footer><div class="wrap">
<h3>출처·참고</h3>
<div class="tbl"><table><thead><tr><th>#</th><th>자료</th><th>어디에 썼나</th></tr></thead><tbody>{refs}</tbody></table></div>
<h3>예시값·설명용 숫자</h3>
<p>실험 그림(공)의 그림자 단계, 피부 속 빛·반사광·접촉 그림자·가장자리 빛·피부 결·짜임·거칠기의 값, 잡음 단계(10), 촬영과 AI의 한 장 값(100,000원·1,500원), 광원 지름과 거리(1m·0.05m·0.2m·2m), 밝기와 대비 기준(30), f값과 흐림의 배수, 하이라이트 지수(220·10), 한 장이 맞을 확률 p, 평가단 점수는 모두 원리를 보이기 위한 예시값입니다. 실제 사진·도구·재질마다 다릅니다. 실험 그림은 페이지 안에서 직접 계산한 단순 모형이며, 실제 렌더러나 생성 AI의 계산과 같지 않습니다.</p>
<p>등장인물은 모두 성인 연구원입니다(하루·시아·모아는 20대, 박사는 성인 남성). 실사 그림은 이 프로젝트의 피팅 모델 기준(가상의 성인 피팅 모델을 패션몰 상품 사진처럼)과 공통 수위 기준(방송 수준까지 · 성인)을 따르며, 실존 인물과 닮은 그림은 쓰지 않습니다.</p>
<p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="{CHARREPO}">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p>
<p>{links}</p>
</div></footer>
<script src="{pre}assets/panels.js"></script>
</body></html>
"""

def face(k, e="e13", pre="", cls=""):
    n = CH[k][0]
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
    return f'<nav class="top"><div class="row"><a class="logo" href="{pre}index.html">구조 먼저 그리기 <i>· 실사 이미지 특강</i></a><div class="links">{a}</div></div></nav>\n'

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
<div class="box"><p>이 부에서 배운 원리를 그림 생성 AI(이 특강은 제미나이 Nano Banana Pro, gemini-3-pro-image)로 직접 확인합니다. 실습은 두 가지입니다. <b>A</b>는 이 페이지 그림을 만드는 프롬프트(그림이 들어오면 그 그림을 만든 문장 그대로), <b>B</b>는 원리를 하나 빼거나 바꾼 비교용 문장입니다.</p>
<ol style="margin:6px 0 0;padding-left:20px"><li>새 대화를 열고 아래 '첨부'에 적힌 참고 그림을 올립니다.</li><li>A를 붙여 넣어 만들고, 확인표로 결과를 점검합니다.</li><li>B는 <b>새 대화</b>에서 같은 참고 그림을 첨부하고 B 문장 전체를 넣어 만듭니다(같은 대화에 이어 붙이면 앞 그림을 따라가 차이가 약해집니다). A 결과와 나란히 비교합니다.</li><li>결과는 매번 다릅니다. 확인표가 맞으면 성공입니다.</li></ol>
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
<div>{art(t['key'], alt, ar, "A 결과 — 제미나이(Nano Banana Pro)로 만든 그림")}</div></div>
<div class="pair"><div class="promptbox"><b>{E(t['b_title'])}</b><p class="hint">첨부: {E(att)} · 새 대화에서</p><pre>{E(B)}</pre><button type="button" class="btn copy">복사하기</button></div><div>{art(t['b_key'], balt, ar, "B 결과")}</div></div>
<h4>결과에서 확인할 것</h4><ol>{chk}</ol>{resbox(MAKE_RES.get(t['key']))}{tip}</div>"""
    if not any(t['key'] in MAKE_RES for t in tasks):
        out += resbox("실제 결과: 아직 그림을 받지 않았습니다. A·B 그림이 들어오면 실습마다 나란히 놓고 실제로 무엇이 달라졌는지(또는 달라지지 않았는지) 적습니다.")
    return out + "</div></section>"


FOOT_LINKS = [("index.html", "목차")] + [(P["file"], f"{P['no']}부") for P in PARTS] + [("06_gallery.html", "6부 갤러리")]
FLOW = [
 (1, "역사", "실사풍이 무엇을 닮는지, 왜 지금 많이 쓰는지 모른다", "사진술·포토리얼리즘·렌더링·확산 모델·상품 사진 비용"),
 (2, "빛", "질감만 사진이고 빛은 그림이라 어색하다", "그림자 단계·반사광과 접촉 그림자·피부 속 빛·광원 크기"),
 (3, "윤곽", "빛이 사진이 되자 윤곽선이 어색해진다", "밝기 대비·f값과 흐림·가장자리 빛·픽셀 계단"),
 (4, "질감", "빛과 윤곽이 맞아도 매끈해서 인형 같다", "피부 결·니트 짜임·머리카락 가닥·거칠기"),
 (5, "프롬프트", "2~4부를 문장으로 어떻게 옮기는지 모른다", "화풍 낱말·카메라 낱말·빛과 질감 낱말·피팅 모델 기준 줄"),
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
    t = f"{SERIES} — 픽셀·애니풍과 실사풍은 빛·윤곽·질감이 어떻게 다른가"
    d = "같은 공을 픽셀·애니·반실사·실사로 그려 빛·윤곽·질감의 차이를 실험하고, 실사풍의 역사와 요즘 생성 AI에서 많이 쓰이는 까닭, 실사 프롬프트를 쓰는 법(화풍·카메라·빛·질감 낱말과 피팅 모델 기준 줄)까지."
    s = head(t, d, "og_index.jpg", "index.html")
    s += nav([("#howto", "읽는 법"), ("#four", "네 화풍"), ("#parts", "편 목록"), ("#map", "전체 흐름"), ("#cast", "등장인물"), ("#source", "원리와 출처")])
    s += cover("cover_index", "연구실 사진관 · 픽셀·애니·실사 세 액자 앞에 선 연구원들", [("fruitfly", "e09"), ("haru", "e15"), ("sia", "e13"), ("moa", "e19"), ("doctor", "e13"), ("jupanbot", "e16")])
    cards = [("haru", "e15", "1부 · 모델 하루", "역사", "사진을 닮은 그림, 빛을 계산한 컴퓨터, 잡음에서 꺼내는 AI, 그리고 왜 지금 실사인가."),
             ("haru", "e19", "2부 · 모델 하루", "빛", "그림자 단계, 반사광과 접촉 그림자, 피부 속 빛, 광원 크기."),
             ("sia", "e13", "3부 · 모델 시아", "윤곽", "밝기 대비, f값과 배경 흐림, 가장자리 빛, 픽셀 계단."),
             ("moa", "e19", "4부 · 모델 모아", "질감", "피부 결, 니트 짜임, 머리카락 가닥, 거칠기와 하이라이트."),
             ("fruitfly", "e09", "5부 · 모델 셋 모두", "프롬프트", "화풍 낱말, 카메라 낱말, 빛과 질감 낱말, 피팅 모델 기준 줄."),
             ("doctor", "e13", "6부 · 모델 셋 모두", "실사 변환 갤러리", "받은 그림 53장의 자세·구도를 실사 피팅 모델 사진 53장으로.")]
    cardh = "".join(f'<a class="card" href="{([P["file"] for P in PARTS] + ["06_gallery.html"])[i]}">{face(k, e)}<span class="n">{E(n)}</span><h3>{E(h)}</h3><p>{E(p)}</p></a>' for i, (k, e, n, h, p) in enumerate(cards))
    four = json.dumps({"multi": [["픽셀", {"style": "pixel"}], ["애니(셀)", {"style": "cel", "hair": 1}], ["반실사", {"style": "semi", "hair": 1}], ["실사", {"style": "photo", "hair": 2}]],
                       "fx": "'같은 공, 같은 빛 방향. 왼쪽부터 픽셀(점 1,200개·그림자 3단계·굵은 선) → 애니(그림자 2단계·선) → 반실사(6단계·가는 선·결 조금) → 실사(끊김 없음·선 없음·반사광·피부 속 빛·결·배경 흐림).'"}, ensure_ascii=False)
    rows = [("그림자", "2~3단계로 끊는다", "끊김 없이 잇는다", "shading, cel shading / soft gradual shadows", "02_light.html#s1"),
            ("반사광·접촉 그림자", "약하게 또는 생략", "아랫면 바닥 빛 + 닿은 곳 가장 진하게", "white reflector fill, contact shadows", "02_light.html#s2"),
            ("피부", "볼 홍조로 살결 약속", "경계·귀가 붉게 번짐", "natural skin tone, warm shadow edges", "02_light.html#s3"),
            ("그림자 가장자리", "광원과 상관없이 또렷", "광원 크기에 따라 폭이 다름", "large window light / hard flash", "02_light.html#s4"),
            ("윤곽", "선으로 그린다", "밝기 대비·초점·가장자리 빛", "lineart, outline / f/1.8, rim light", "03_contour.html#s1"),
            ("가장자리 화소", "픽셀은 계단, 섞지 않음", "한 화소에서 두 색이 섞임", "visible square pixels / photograph", "03_contour.html#s4"),
            ("질감", "매끈한 면", "피부 결·천 짜임·머리 가닥", "flat colors / natural skin texture, knit texture", "04_texture.html#s1"),
            ("하이라이트", "정해진 모양(점·띠)", "재질마다 크기·세기가 다름", "glossy, matte, soft wool", "04_texture.html#s4"),
            ("프롬프트 머리", "화풍 줄(그림의 약속)", "사진 조건(카메라·빛·재질) + 피팅 모델 줄", "Art style: anime … / Photograph: shot on …", "05_prompt.html#s1")]
    tbl = "".join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(c)}</td><td class="m">{E(d_)}</td><td><a href="{l}">보기</a></td></tr>' for a, b, c, d_, l in rows)
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">연구실 특강 · 그리기와 렌더링 · 열여섯 번째 편</span>
<h1>구조 먼저 그리기 연구실 16<br>실사 이미지 특강 — 사진기·빛·재질로 그리는 그림</h1>
<p class="lead">지금까지 연구실 그림은 표지는 픽셀, 본문은 애니풍이었습니다. 이번 특강은 <b>실사풍</b>입니다. 같은 공을 픽셀·애니·반실사·실사로 그려 놓고, 무엇이 사진처럼 보이게 하는지 <b>빛</b>(2부), <b>윤곽</b>(3부), <b>질감</b>(4부)으로 나눠 손잡이를 하나씩 움직여 봅니다. 1부에서는 실사풍이 언제 나왔고 왜 요즘 생성 AI에서 많이 쓰이는지, 5부에서는 이 모두를 <b>실사 프롬프트</b>로 옮기는 법을 다룹니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three("픽셀·애니풍과 실사풍이 빛·윤곽·질감에서 어떻게 다른지, 그 차이가 프롬프트에서 어떤 낱말로 바뀌는지 배웁니다.", "실사풍이 어색한 까닭은 대개 빛·윤곽·질감 가운데 하나가 그림 쪽에 남아 있기 때문입니다. 어디가 남았는지 알아야 고칠 수 있습니다.", "실사풍 일러스트, 패션몰 상품 사진 같은 AI 피팅 모델 사진, 제미나이 같은 그림 도구의 실사 요청문에 씁니다.", ABBR)}</div></section>
<section id="howto"><div class="wrap"><h2>읽는 순서와 시간</h2><div class="box"><ul style="margin:0;padding-left:20px">
<li><b>처음부터 차례로</b>(권장): 부마다 실험을 눌러 보며 25~35분, 전체 2시간 30분 안팎입니다. 1부(역사) → 2부(빛) → 3부(윤곽) → 4부(질감) → 5부(프롬프트).</li>
<li><b>프롬프트가 급하다면</b>: 5부부터 보고, 낱말 옆의 '→ 2부 4단계' 같은 표시를 따라 원리로 되짚어 가세요.</li>
<li><b>앞 편을 안 봤다면</b>: 바로 읽어도 됩니다. 빛·구조 기초는 <a href="{FIRST_SITE}">구조 먼저 보는 캐릭터 그리기 연구실</a>, 옷 주름은 <a href="{WARD_SITE}">01 옷장 편</a>에 있습니다. 캐릭터 디자인 전체 지도는 <a href="{RACK}">ahnboat.xyz 캐릭터 디자인</a>에서 볼 수 있습니다.</li>
<li>부마다 <b>프롬프트로 직접 만들어 보기 2개</b>(A·B 비교)가 있습니다. 실사 그림은 이 프로젝트의 <b>피팅 모델 기준</b>(가상의 성인 피팅 모델을 패션몰 상품 사진처럼)으로 만듭니다.</li>
<li>각 부 끝의 <b>평가단 채점</b>은 이야기 속 예시 점수입니다. 확인 퀴즈로 스스로 점검하세요.</li></ul></div></div></section>
<section id="four"><div class="wrap"><h2>네 화풍 한눈에 — 같은 공, 같은 빛</h2>
<p class="muted">페이지 안에서 직접 계산해 그린 공입니다. 표에서 '보기'를 누르면 그 차이를 실험하는 단계로 갑니다.</p>
<div class="panel"><div class="ph"><b>네 화풍</b><small>픽셀 · 애니(셀) · 반실사 · 실사</small></div><div data-panel="rd" data-spec="{E(four)}"></div><div class="ctrl"></div><div class="readout" aria-live="polite"></div></div>
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>무엇</th><th>픽셀·애니풍</th><th>실사풍</th><th>프롬프트 낱말 (그림 / 사진)</th><th>배우는 곳</th></tr></thead><tbody>{tbl}</tbody></table></div></div></section>
<section id="parts"><div class="wrap"><h2>편 목록</h2>
<p class="muted">모델은 하루(1·2부)·시아(3부)·모아(4부)·셋 모두(5부), 화가는 주판봇과 초파리, 평가단은 X1·X2·X3, 해설은 박사입니다.</p>
<div class="cards">{cardh}</div></div></section>
<section id="map"><div class="wrap"><h2>전체 흐름 — 1부부터 5부까지 이어지는 순서</h2>{flow_strip()}
<div class="tbl" style="margin-top:16px"><table><thead><tr><th>부</th><th>제목</th><th>이 부를 배우는 까닭</th><th>핵심</th></tr></thead><tbody>
{''.join(f"<tr><td>{n}</td><td>{E(t_)}</td><td>{E(a)}</td><td>{E(b)}</td></tr>" for n, t_, a, b in FLOW)}</tbody></table></div>
<p class="hint">순서의 까닭: 1부에서 확산 모델이 잡음을 걷을 때 빛 → 윤곽 → 질감 순서로 그림이 드러났습니다. 2~4부도 그 순서를 따릅니다.</p></div></section>
<section id="cast"><div class="wrap"><h2>등장인물</h2><div class="cast-grid">{''.join(f'<div class="who">{face(k, "e01" if k in ("haru","sia","moa") else "e13")}<b>{E(CH[k][0])}</b><span>{E(CH[k][1])}</span></div>' for k in ["doctor","haru","sia","moa","jupanbot","fruitfly","x1","x2","x3"])}</div>
<p class="hint" style="margin-top:10px">하루·시아·모아는 20대 성인 연구원, 박사는 성인 남성입니다. 실사 그림 속 인물은 이 캐릭터들의 차림을 한 가상의 성인 피팅 모델입니다.</p></div></section>
<section id="source"><div class="wrap"><h2>원리와 출처</h2>
<p>역사는 포토리얼리즘(마이젤, 1969년 이름·1970년 첫 인쇄), 불쾌한 골짜기(모리, 1970), 렌더링 방정식(카지야, 1986), 피부 속 빛 모형(옌센 외, 2001), GAN(굿펠로 외, 2014), StyleGAN(카라스 외, 2019), 확산 모델(호 외, 2020; 롬바흐 외, 2022), Midjourney 5판 보도(2023), AI 패션 촬영 보도(2025)를 참고했습니다. 빛·윤곽·질감의 원리는 사진 조명과 컴퓨터 그래픽의 일반 원리를 연구실 캐릭터와 직접 움직이는 실험으로 새로 만들었습니다.</p>
<p>실험 그림(공)은 페이지 안에서 직접 계산해 그립니다. 그림자 단계·피부 속 빛·반사광·흐림·결·거칠기는 원리를 보이려는 단순 모형이며 실제 렌더러와 같지 않습니다. 그림은 모두 {len(PROMPTS)}장(표지 6장은 16비트 RPG 픽셀풍, 직접 만들어 보기 20장은 실사 피팅 모델 사진 위주, 6부 실사 변환 갤러리 53장)을 제미나이 Nano Banana Pro(gemini-3-pro-image)로 만들어 싣습니다. 갤러리는 받은 그림 53장을 자세·구도·빛 참고로만 쓰고 인물·옷·나이·배경은 바꿔 만들며, 받은 그림 자체는 다른 사람의 작품이라 싣지 않습니다. 지금은 그림을 받기 전이라 '그림 준비 중' 자리로 두었고, 페이지와 실험은 그림 없이도 모두 동작합니다. 그림이 들어오면 요청과 다르게 나온 곳을 '실제 결과'에 그대로 적습니다.</p>
<p>이 특강은 실사 그림을 만드는 기법을 전할 뿐, 어떤 주장도 하지 않습니다. 실사 그림은 실존 인물과 닮지 않게 만들고, 상품 사진에 쓸 때는 실제 상품과 색·길이·무늬가 같은지 사람이 확인해야 합니다.</p></div></section>
"""
    s += kg_block("index", [P["file"] for P in PARTS])
    s += footer()
    open(os.path.join(ROOT, "index.html"), "w").write(s)

def build_gallery():
    t = f"{SERIES} 6부 — 실사 변환 갤러리"
    d = "받은 그림 53장의 자세·구도·빛만 빌려, 연구실 캐릭터 차림의 가상의 성인 피팅 모델을 실사 상품 사진처럼 찍은 갤러리. 그림마다 실제 프롬프트를 함께 싣습니다."
    s = head(t, d, "og_05.jpg", "06_gallery.html")
    s += nav([("#how", "만드는 법"), ("#gal", "갤러리"), ("index.html", "목차")])
    tmpl = PROMPTS[GAL[0][0]][4]
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">6부 · 모델 하루·시아·모아 · 부록</span><h1>실사 변환 갤러리 — 자세는 빌리고, 사람·옷·빛은 사진으로</h1>
<p class="lead">받은 그림 53장의 자세·몸 방향·구도·빛의 방향만 참고로 삼아, 하루·시아·모아 차림의 가상의 성인 피팅 모델을 실사 상품 사진처럼 찍었습니다. 2~5부의 빛·윤곽·질감·프롬프트가 한 장에 모두 들어가는 실전 예제입니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="how"><div class="wrap"><h2>만드는 법</h2><div class="box"><ol style="margin:0;padding-left:20px">
<li><b>참고 그림은 자세만</b>: 첫 첨부 그림에서 자세·몸 방향·구도·빛의 방향만 가져오고, 옷·얼굴·나이 인상·화풍은 따르지 않게 적습니다.</li>
<li><b>사람은 연구실 캐릭터</b>: 하루 → 시아 → 모아 차례로 고정값(머리·장식)과 설정 시트를 붙이고, 약 25세 성인 얼굴을 숫자와 생김새로 적습니다.</li>
<li><b>옷은 일상 패션</b>: 니트·코트·후드·셔츠 같은 일상복 여덟 벌을 돌아가며 입힙니다. 학교 옷과 학교 배경(교실·책상·가방)은 카페나 거리로 바꿉니다.</li>
<li><b>사진 조건</b>: 85mm f/2.8, 참고 그림의 빛 방향에 맞춘 부드러운 자연광, 피부와 천의 결, 윤곽선과 셀 그림자 없음(2~4부).</li>
<li><b>기준 줄</b>: 피팅 모델 줄과 공통 기준선 네 줄(5부 4단계). 구도는 패션 화보의 자연스러운 각도로 둡니다.</li></ol>
<p class="hint" style="margin-top:8px">모델: 제미나이 Nano Banana Pro(gemini-3-pro-image). 받은 그림은 다른 사람의 작품이라 이 페이지에 싣지 않고 번호로만 적습니다. 결과가 실존 인물과 닮았거나 어려 보이면 싣지 않고 다시 만듭니다.</p></div>
<div class="promptbox" style="margin-top:12px"><b>공통 프롬프트 (1번 예시 — 인물·옷 줄만 그림마다 바뀜)</b><pre>{E(tmpl)}</pre><button type="button" class="btn copy">복사하기</button></div></div></section>
<section id="gal"><div class="wrap"><h2>갤러리 — 53장</h2><div class="cards">"""
    for key, i, c, src in GAL:
        s += f'<div class="card" id="{key}">{art(key, PROMPTS[key][3], "2/3", f"{i}번 · {CH[c][0]} · 자세 참고: 받은 그림 {i}번")}<details class="code"><summary>이 그림의 프롬프트</summary><div class="promptbox"><pre>{E(PROMPTS[key][4])}</pre><button type="button" class="btn copy">복사하기</button></div></details></div>'
    s += '</div></div></section>'
    s += footer()
    open(os.path.join(ROOT, "06_gallery.html"), "w").write(s)

if __name__ == "__main__":
    build_gallery()
    JS = ["js_base.js", "js_tools.js", "js_render.js", "js_copy.js", "js_tail.js"]
    open(os.path.join(ROOT, "assets", "panels.js"), "w").write("".join(open(os.path.join(ROOT, "build", f)).read() for f in JS))
    build_index()
    for P in PARTS:
        build_part(P)
    print("built", len(PARTS) + 1, "pages")
