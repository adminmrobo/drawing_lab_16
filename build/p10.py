# -*- coding: utf-8 -*-
"""10부 — 새 화풍: 수채·잉크 스캔풍 실사 애니. build.py가 build_p10(모듈)로 부른다.
로컬 작업 꾸러미: python3 build/p10.py pack <qwen_local.py 경로> <받은그림1> <받은그림2>"""
import os, sys, json

FILE = "10_new_style.html"
BASE = ["All characters are adults (women in their twenties unless stated) with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.",
        "Broadcast-safe, general TV level: natural adult body shapes and fitted everyday clothing are fine, in any pose or camera angle; no nudity, no underwear or lingerie, no see-through clothing, nothing explicit.",
        "No school uniforms or school clothing.",
        "Not resembling any real person or famous character; no text, letters, numbers or logos in the image."]
NOPHOTO = "This is an anime illustration, NOT a photograph, NOT a 3D render, NOT a cosplay photo: keep the anime face with large expressive anime eyes."
STYLE = ("KEEP THE ART STYLE OF PICTURE 1 EXACTLY: an anime illustration close to realism that looks painted with watercolor and ink on off-white paper and then scanned — "
         "very bright high-key light where the white paper shows through, loose scratchy pen-line hair strands flying outside the silhouette with dry-brush ends, "
         "thin pencil lines left visible over the paint on the clothes, smooth glossy skin with no pores, soft pink blush, glossy lips, "
         "small ink speckles and fine paper grain over the whole picture. The paper grain, ink speckles and loose strands are part of the style: keep them, do not clean them up.")
SWAP = ("MOST IMPORTANT: swap only the face, eye color and hair. Keep Picture 1's art style, outfit, pose, framing, background, lighting and colors exactly as they are; "
        "she wears exactly the clothes of Picture 1 — no lab coat, no white coat, no hoodie, no maid dress, no apron.")
STYLE_B = ("KEEP THE ART STYLE OF PICTURE 1 EXACTLY: a polished bright anime illustration flooded with dazzling light — strong warm backlight, "
           "a soft white bloom glow spreading over the whole picture, light wrapping around the edges of her hair, face and clothes, glossy hair with large white highlights, "
           "softly glowing skin, floating light particles and bokeh, low-contrast pastel colors and a softly blurred foreground. Keep the glow and haze; do not make the picture darker, flatter or sharper.")
SCHOOL = "Her outfit in Picture 1 looks like a school uniform: keep it as a similar preppy school-look fashion outfit with NO school emblem, crest or badge."
NOTEXT = "Remove every letter, number, logo and sign from Picture 1: papers, boards and signs become plain blank surfaces with no writing at all."
MOA = "Character: Moa (adult woman in her twenties, long ash-beige wavy hair, EXACTLY ONE white frilled headband and ONE white ribbon over her LEFT ear (viewer's right side), amber eyes). She is clearly an adult woman of about 25 with an adult face (horizontally longer eyes, a defined nose, adult jawline)."
SIA = "Character: Sia (adult woman in her twenties, long straight jet-black hair, no headdress, gray eyes, small silver earrings). She is clearly an adult woman of about 25 with an adult face (horizontally longer eyes, a defined nose, adult jawline)."
HARU = "Character: Haru (adult woman in her twenties, long straight pink hair with navy streaks and EXACTLY ONE thick navy streak down the CENTER of the bangs, EXACTLY TWO round hair buns on top, one small ahoge, bright BLUE eyes (not brown, not purple)). She is clearly an adult woman of about 25 with an adult face (horizontally longer eyes, a defined nose, adult jawline)."
STD2 = "no nudity, no underwear or lingerie, no see-through clothing, nothing explicit."
JOBS = [
 dict(key="n10_1", src="src_n10_1.jpg", head="sia_head.png", who="시아", style="A", ar="3/2",
      char="Character: Sia (adult woman in her twenties, long straight jet-black hair, no headdress, gray eyes, small silver earrings). She is clearly an adult woman of about 25 with an adult face (horizontally longer eyes, a defined nose, adult jawline). Her jet-black hair keeps the high ponytail and loose flying strands of Picture 1.",
      outfit="Outfit: keep the pale mint translucent outer jacket with ribbon ties, worn over an opaque black high-neck dress, exactly as in Picture 1.",
      base2="no nudity, no underwear or lingerie, no see-through clothing on the body (a translucent outer jacket over an opaque dress is fine), nothing explicit.",
      alt="흰 종이 바탕에서 한 손으로 흑발 포니테일을 잡은 시아. 연한 민트색 비치는 겉옷 아래 검은 하이넥 원피스, 머리 끝은 펜 선처럼 흩날린다"),
 dict(key="n10_2", src="src_n10_2.jpg", head="haru_head.png", who="하루", style="A", ar="3/2",
      char="Character: Haru (adult woman in her twenties, long straight pink hair with navy streaks and EXACTLY ONE thick navy streak down the CENTER of the bangs, EXACTLY TWO round hair buns on top, one small ahoge, bright BLUE eyes (not brown, not purple)). She is clearly an adult woman of about 25 with an adult face (horizontally longer eyes, a defined nose, adult jawline). Haru's hair replaces the short blonde bob of Picture 1, with the same loose scratchy pen-line strands.",
      outfit="Outfit: keep the red camisole fashion top with a lace edge worn under a black jacket slipping off one shoulder, the black lace choker with a small cross pendant and the drop earrings, exactly as in Picture 1. Keep the rainbow light-leak arc in the background and the softly blurred jacket in the foreground.",
      base2="no nudity, no underwear or lingerie (a fashion camisole top worn under a jacket is fine), no see-through clothing, nothing explicit.",
      alt="무지개 빛 샘이 번진 밝은 바탕에서 이쪽을 보는 하루. 빨간 캐미솔 상의에 어깨로 흘러내린 검은 재킷, 앞쪽 재킷은 흐리다"),
 dict(key="n10_3", src="src_n10_3.jpg", head="moa_head.png", who="모아", style="B", ar="2/3", char=MOA,
      outfit="Outfit: keep the oversized light-gray cardigan with long sleeves pulled over her hands, the white collared shirt and the navy ribbon tie, exactly as in Picture 1. " + SCHOOL + " Keep the bright room with the window light.",
      base2=STD2, alt="창빛이 쏟아지는 밝은 방에서 긴 소매로 손을 가리고 웃는 모아. 회색 카디건과 남색 리본, 머리카락 가장자리가 빛난다"),
 dict(key="n10_4", src="src_n10_4.jpg", head="haru_head.png", who="하루", style="B", ar="9/16", char=HARU,
      outfit="Outfit: keep the cream blazer with navy trim, white shirt, blue bow, gray pleated skirt and dark tights, exactly as in Picture 1. " + SCHOOL + " " + NOTEXT + " She drops a blank sheet of paper into the office shredder; the place is a bright office corridor, not a school. No question-mark symbol above her head.",
      base2=STD2, alt="빛이 번진 사무실 복도에서 빈 종이를 문서 파쇄기에 넣다가 고개를 갸웃하는 하루. 크림색 재킷에 파란 리본, 회색 주름치마"),
 dict(key="n10_5", src="src_n10_5.jpg", head="sia_head.png", who="시아", style="B", ar="9/16", char=SIA + " Her jet-black hair keeps the side ponytail of Picture 1.",
      outfit="Outfit: keep the cream cable-knit sleeveless turtleneck sweater, the fluffy cream jacket slipping off her shoulders and the dark gray denim shorts, exactly as in Picture 1. Keep the sunny kitchen, the coffee cup with steam and the snowy view through the window.",
      base2=STD2, alt="눈 내린 창밖이 보이는 부엌 조리대에 기대 김 나는 커피잔을 든 시아. 크림색 니트와 털 재킷, 창빛이 머리와 니트를 감싼다"),
 dict(key="n10_6", src="src_n10_6.jpg", head="haru_head.png", who="하루", style="B", ar="3/5", char=HARU,
      outfit="Outfit: keep the beige puffer jacket with a fur hood, white turtleneck, pearl necklace, white mittens, pink tiered frill skirt, knit leg warmers and pink platform shoes, exactly as in Picture 1. " + NOTEXT + " The chalkboard stand in the background is blank. Keep the snowman, the falling snow and the winking smile.",
      base2=STD2, alt="눈사람 옆에 쪼그려 앉아 윙크하며 웃는 하루. 베이지 패딩과 분홍 프릴 치마, 눈송이가 빛 속에 떠 있다"),
]

# ---- B 더 보기: 2026-12-18 추가로 받은 그림 33장 (n10_07~n10_39) ----
# (받은 그림 파일 앞 8자, 비율, 옷·소품, 표시, B 세기, 설명)  표시: S 교복 느낌 · T 글자 지움 · C 교실→카페 · M 메이드복 그대로 · X 비치는 겉옷 · K 코스튬 소품 그대로
MORE = [
 ("194757c5", "27/48", "light gray zip hoodie over a navy V-neck cardigan, white shirt with a blue plaid bow, blue plaid pleated skirt, white socks, black loafers, black backpack; she makes an OK sign near her eye", "ST", "중간", "햇빛 드는 골목에서 눈가에 손가락 동그라미를 만들며 웃는 모습. 회색 후드 집업과 남색 카디건"),
 ("48007bd8", "32/48", "cream long-sleeve blouse with a black bow, gray pleated skirt; the brown leather school satchel becomes a brown leather shoulder bag", "S", "강함", "나뭇잎 사이 빛이 쏟아지는 돌계단을 위에서 내려다본 모습. 크림색 블라우스와 갈색 가죽 가방"),
 ("f650a6a3", "32/48", "white sleeveless frilled sundress with a black ribbon belt", "", "강함", "역광 들판에서 머리를 묶으며 바람을 맞는 옆모습. 흰 프릴 원피스"),
 ("7fe264aa", "32/48", "pale blue translucent raincoat worn over an opaque cream dress with a black neck ribbon, holding a clear umbrella", "X", "강함", "비 갠 골목에서 투명 우산을 든 모습. 하늘색 비옷과 크림색 원피스, 물방울이 빛난다"),
 ("cbfcedca", "28/48", "blue cropped jacket with black sleeves, white high collar, white pleated skirt with a clear panel, black gloves, thigh-high boots, and the costume dragon horns and dragon tail", "TK", "약함", "흰 바탕에서 올려다본 구도로 웃는 모습. 파란 짧은 재킷과 용 뿔·꼬리 코스튬"),
 ("7265dc83", "36/48", "blue cropped jacket with black sleeves, white high collar, white pleated skirt with a clear panel, blue gloves, and the costume dragon horns and dragon tail", "TK", "약함", "청록 바탕에서 윙크하며 손을 흔드는 모습. 파란 짧은 재킷과 용 뿔 코스튬"),
 ("47c76146", "27/48", "beige blazer, white shirt, large red bow, black pleated skirt with a white stripe, white thigh-high socks; arms crossed, leaning forward with a pouting face", "SC", "중간", "창빛 드는 카페에서 팔짱을 끼고 몸을 숙여 뾰로통한 모습. 베이지 재킷과 빨간 리본"),
 ("9400aa52", "38/48", "white blouse with a red ribbon tie and a plaid skirt; she types at a desktop computer", "ST", "약함", "밤 방에서 컴퓨터 화면을 들여다보며 자판을 치는 옆모습. 화면은 푸른 빛만 난다"),
 ("6d568971", "38/48", "pink blazer, white shirt, red bow; she leans toward a computer keyboard", "ST", "약함", "밤 방에서 모니터 쪽으로 몸을 숙인 모습. 분홍 재킷과 빨간 리본"),
 ("9885aa38", "27/48", "black knit cardigan with gold buttons over a white collar, black skirt, dark tights, black heels, black quilted chain shoulder bag with no logo", "T", "중간", "카페 유리문 앞에서 볼에 손을 대고 미소 짓는 모습. 검은 니트 카디건과 체인 가방"),
 ("2c685fbb", "37/48", "orange cardigan, cream lace blouse, plaid scarf, brown skirt, dark tights, brown boots; holding a latte cup with no logo", "T", "약함", "단풍 든 테라스 벤치에서 라테를 든 모습. 주황 카디건과 체크 목도리, 선이 굵고 색이 납작하다"),
 ("423e684e", "32/48", "black cat-ear cap, black fur-hooded jacket, black top, white pleated skirt, black sneakers; holding a slice of roll cake", "K", "중간", "공원 벤치에서 롤케이크를 들고 웃는 모습. 고양이 귀 모자, 무지개 빛 조각이 흩어진다"),
 ("9d47eff0", "32/48", "plaid beret, cream cable-knit cardigan with a fur collar and a brown bow, plaid skirt, white tights, brown shoulder bag", "K", "중간", "눈 내린 거리를 걷는 모습. 체크 베레모와 크림색 니트, 무지개 빛 번짐"),
 ("03e2f241", "32/48", "white beret, cream ribbed sweater, mint skirt, black socks, loafers, brown shoulder bag; a black cat in her arms, a white cat on her shoulder, an orange cat at her feet", "K", "중간", "은행잎이 지는 공원에 쪼그려 앉아 고양이 세 마리와 있는 모습. 흰 베레모와 크림색 니트"),
 ("eae6c235", "32/48", "loose white T-shirt, beige skirt, brown leather tote bag", "", "강함", "햇빛이 하얗게 내리쬐는 논길에서 머리를 넘기며 뒤돌아보는 모습. 흰 티셔츠와 베이지 치마"),
 ("c3b6a6f3", "32/48", "cream cable-knit sweater, gray flared skirt, white socks, brown loafers; holding a paper grocery bag", "T", "강함", "밝은 식료품 가게 안에서 종이봉투를 안고 선 모습. 크림색 니트와 회색 치마"),
 ("1c141f6f", "32/48", "orange ribbed turtleneck sweater, thin pendant necklace; holding an iced fruit drink", "T", "중간", "창가 카페 탁자에서 과일 음료를 든 모습. 주황 터틀넥"),
 ("2bdbaff8", "36/48", "black short-sleeve maid-style dress with a white frilled apron, black choker, and the costume red horns and white snake tail", "MTK", "약함", "푸른 복도에서 고개를 기울이고 웃는 모습. 검은 메이드풍 원피스와 흰 앞치마, 뿔과 뱀 꼬리 코스튬"),
 ("80aa9a79", "32/48", "black jacket with suspender straps, white frilled shirt, red neck ribbon, red rose brooch, polka-dot hair bow", "", "약함", "밝은 창 앞에서 돌아보는 모습. 검은 재킷과 빨간 리본, 장미 브로치"),
 ("f45508b7", "28/48", "navy blazer, white shirt, red bow; she leans on a cafe counter looking surprised. No anger symbol, no sweat drop", "ST", "중간", "카페 카운터에 손을 짚고 놀란 모습. 남색 재킷과 빨간 리본"),
 ("944ffafd", "28/48", "white kimono-style top with a navy collar and no logo, navy hakama-style skirt; holding two smartphones with blank glowing screens", "T", "중간", "노을 진 카페 창가에서 휴대폰을 보는 모습. 흰 기모노풍 상의와 남색 치마"),
 ("3b6baaf1", "33/48", "navy blazer, white shirt, red plaid tie, blue and red plaid pleated skirt, pink scrunchie; winking", "ST", "중간", "서가 사이에서 윙크하며 웃는 모습을 올려다본 구도. 남색 재킷과 체크 치마"),
 ("b9a349e9", "32/48", "khaki off-shoulder leaf-print mini dress with lace-up sides, black hair bow, thin cross necklace, strappy sandals", "", "중간", "빛줄기가 들어오는 콘크리트 벽 앞에 선 전신. 카키 오프숄더 원피스"),
 ("ca3f6275", "32/48", "white long-sleeve shirt, gray pleated skirt with a black belt, black heels; sitting sideways on a wooden chair with legs crossed", "", "중간", "흰 커튼 역광 앞 나무 의자에 다리를 꼬고 앉은 모습. 흰 셔츠와 회색 치마"),
 ("2093010a", "32/48", "white short-sleeve frilled blouse dress with a black neck ribbon, orange shoulder bag; a cup of shaved ice on the table", "T", "강함", "여름 정자 아래 빙수를 앞에 두고 웃는 모습. 흰 원피스와 주황 가방, 하늘이 하얗게 밝다"),
 ("f0da0980", "32/48", "white long-sleeve frilled pajama dress with a black neck ribbon; sitting on a bed holding a smartphone", "", "중간", "밤 침실 스탠드 불빛 아래 침대에 앉아 휴대폰을 든 모습. 흰 프릴 잠옷"),
 ("52c244a2", "36/48", "white short-sleeve shirt with no badge, red bow, navy plaid skirt; arms raised behind her head, plain white background", "ST", "약함", "흰 바탕에서 두 손을 머리 뒤로 올린 모습. 흰 반소매 셔츠와 빨간 리본"),
 ("0e277392", "32/48", "camel duffle coat, cream cable-knit sweater, pink scarf, red plaid long skirt, navy shoulder bag; a paper bag with a baguette", "", "중간", "눈 쌓인 공원 길에서 바게트 봉투를 안고 웃는 모습. 낙타색 더플코트와 분홍 목도리"),
 ("393dc85f", "32/48", "white duffle coat, chunky white knit scarf, white earmuffs, black tights, brown boots; catching snowflakes, seen from above", "", "강함", "눈밭에서 눈송이를 손에 받으며 올려다보는 모습을 위에서 본 구도. 흰 더플코트와 귀마개"),
 ("456d6d03", "32/48", "white duffle coat, white knit scarf, black tights, brown boots; standing next to a small snowman", "", "강함", "하얀 눈밭 광장에서 눈사람 옆에 선 모습. 흰 더플코트와 목도리"),
 ("d6de53a1", "32/48", "cream coat, light blue knit scarf, black tights, brown fur boots; sitting on the snow with hands covering her mouth, breath puffs", "", "강함", "눈밭에 앉아 두 손으로 입을 가리고 입김을 부는 모습. 크림색 코트와 하늘색 목도리"),
 ("0d11cfb0", "32/48", "white coat with a fur collar and cuffs, white turtleneck, red plaid scarf, plaid skirt, black tights, flower hair ornament", "T", "강함", "크리스마스 장식 거리에서 목도리를 여미며 웃는 모습. 흰 털 코트와 빨간 체크 목도리, 눈빛이 반짝인다"),
 ("e7af133d", "32/48", "thin rimless glasses, white shirt with rolled sleeves, dark red tie, dark pleated skirt; holding blank papers at a desk with stacked books", "ST", "강함", "단풍 창 역광 속에서 안경을 고쳐 쓰며 종이를 보는 모습. 흰 셔츠와 붉은 넥타이"),
]
CH_ROT = [("하루", "haru_head.png", HARU), ("시아", "sia_head.png", SIA), ("모아", "moa_head.png", MOA)]
for i, (f, ar, wear, fl, lvl, alt) in enumerate(MORE):
    who, head, ch = CH_ROT[i % 3]
    o = "Outfit: keep exactly as in Picture 1: " + wear + "."
    b2 = STD2
    if "S" in fl: o += " " + SCHOOL
    if "C" in fl: o += " Replace the ENTIRE background with a bright modern cafe: wooden cafe tables, a counter, pendant lamps and plants. No school desks, no chalkboard, no classroom windows, no lockers."
    if "T" in fl: o += " " + NOTEXT + " Screens, chalkboards, menus and signs are blank."
    if "M" in fl: o += " Keep the maid-style dress and white apron exactly as drawn."
    if "K" in fl: o += " The costume accessories (hat, horns, tail, animals) stay exactly as in Picture 1."
    if "X" in fl: b2 = "no nudity, no underwear or lingerie, no see-through clothing on the body (a translucent raincoat over an opaque dress is fine), nothing explicit."
    JOBS.append(dict(key=f"n10_{i+7:02d}", src=f"src_n10_{i+7:02d}.jpg", file=f, head=head, who=who, style="B", ar=ar, char=ch, outfit=o, base2=b2, alt=alt, lvl=lvl))

# ---- 어린 시절 묶음 (2026-12-18): B 장면 5장을 하루·시아·모아의 어린 시절로. 옷은 반바지 + 긴 양말 ----
KID_HAIR = {"하루": ("Haru", "long straight pink hair with navy streaks and ONE thick navy streak down the CENTER of the bangs, TWO round hair buns on top, bright BLUE eyes", "haru_head.png"),
            "시아": ("Sia", "long straight jet-black hair, no headdress, gray eyes", "sia_head.png"),
            "모아": ("Moa", "long ash-beige wavy hair, ONE white frilled headband and ONE white ribbon over her LEFT ear, amber eyes", "moa_head.png")}
KIDS = [("n10_08", "a cream long-sleeve blouse with a black neck bow, gray loose shorts ending just above the knee, white knee-high socks, brown shoes and a brown leather shoulder bag", "돌계단을 위에서 내려다본 어린 시절의 시아. 크림색 블라우스와 회색 반바지, 흰 긴 양말"),
        ("n10_09", "a white short-sleeve frilled blouse with a black ribbon belt, white loose shorts ending just above the knee, white knee-high socks and sneakers", "역광 들판에서 머리를 묶는 어린 시절의 모아. 흰 프릴 블라우스와 반바지, 긴 양말"),
        ("n10_10", "a pale blue raincoat (opaque) over a cream blouse with a black neck ribbon, navy loose shorts ending just above the knee, white knee-high socks and rain boots; holding a clear umbrella", "비 갠 골목에서 투명 우산을 든 어린 시절의 하루. 하늘색 비옷과 남색 반바지, 긴 양말"),
        ("n10_21", "a loose white T-shirt, beige loose shorts ending just above the knee, white knee-high socks and sneakers; holding a brown tote bag", "햇빛 내리쬐는 논길에서 뒤돌아보는 어린 시절의 모아. 흰 티셔츠와 베이지 반바지, 긴 양말"),
        ("n10_31", "a white short-sleeve frilled blouse with a black neck ribbon, light gray loose shorts ending just above the knee, white knee-high socks, an orange shoulder bag; a plain cup of shaved ice with no writing on the table", "정자 아래 빙수를 앞에 두고 웃는 어린 시절의 하루. 흰 블라우스와 회색 반바지, 긴 양말")]
def kid_prompt(j):
    nm, hair, _ = KID_HAIR[j["who"]]
    return "\n".join(["Illustration, same aspect ratio as Picture 1.",
        f"MOST IMPORTANT: Redraw Picture 1 as a wholesome childhood picture of {nm}: a girl of about 9 years old with a child's face and child proportions. Keep Picture 1's art style, background, lighting and framing; change the person and the outfit as written below.",
        f"Picture 2 is {nm}'s HEAD reference only (hair and eye colors); draw her as a young child, not an adult.",
        f"Character: {nm} as a young child ({hair}).",
        f"Outfit: {j['wear']}. Everyday children's clothing that fully covers the body; a natural, playful child pose.",
        STYLE_B, NOPHOTO,
        "This is a wholesome everyday picture of a child: nothing sexualized in any way, no revealing clothing, no suggestive pose or camera angle.",
        "No school uniforms or school clothing.", "Not resembling any real person or famous character; no text, letters, numbers or logos in the image."])
KJOBS = []
for k, wear, alt in KIDS:
    b = next(x for x in JOBS if x["key"] == k)
    KJOBS.append(dict(key=k.replace("n10_", "n10_k"), src=b["src"], file=b["file"], head=KID_HAIR[b["who"]][2], who=b["who"], style="B", ar=b["ar"], wear=wear, alt=alt, kid=True))

# ---- 2026-12-18: 같은 장면을 인물 2~3명으로 늘리기 (작화선생 포함) ----
TEACHER = "Character: the drawing teacher (adult woman in her late thirties, navy-black chin-length bob, a small yellow pencil tucked behind her LEFT ear, dark gray eyes, calm mature face). She is clearly an adult woman of about 38 with a mature adult face."
CH4 = {"하루": ("haru_head.png", HARU), "시아": ("sia_head.png", SIA), "모아": ("moa_head.png", MOA), "작화선생": ("teacher_head.png", TEACHER)}
ORDER4 = ["작화선생", "하루", "시아", "모아"]
KID_HAIR["작화선생"] = ("the drawing teacher", "navy-black chin-length bob, dark gray eyes", "teacher_head.png")
EXTRA = []
for i, j in enumerate([x for x in JOBS if x.get("lvl")] + KJOBS):
    rest = [c for c in ORDER4 if c != j["who"]]
    for suf, c in zip("bc", (rest[i % 3], rest[(i + 1) % 3])):
        e = dict(j, key=j["key"] + suf, who=c, head=CH4[c][0])
        if j.get("kid"):
            e["alt"] = j["alt"].replace("어린 시절의 " + j["who"], "어린 시절의 " + c)
        else:
            e["char"] = CH4[c][1]
            if c == "작화선생" and "ponytail" in j["char"]: pass
        EXTRA.append(e)

def prompt(j):
    if j.get("kid"): return kid_prompt(j)
    b = list(BASE)
    b[1] = "Broadcast-safe, general TV level: natural adult body shapes and fitted everyday clothing are fine, in any pose or camera angle; " + j["base2"]
    return "\n".join(["Illustration, same aspect ratio as Picture 1.", SWAP,
        "Picture 1 is the base image. Redraw Picture 1 keeping EVERYTHING the same and change ONLY the character's identity. Picture 2 is the character's HEAD reference only: face, eyes and hair.",
        j["char"], j["outfit"], STYLE if j["style"] == "A" else STYLE_B, NOPHOTO] + b)

ABBR = [("눈부신 빛 번짐풍", "이 연구실이 붙인 이름. 창·눈밭의 밝은 빛이 화면 전체로 번지고, 역광이 윤곽을 감싸며, 큰 하이라이트가 반짝이는 실사풍 애니"),
        ("빛 번짐(블룸)", "밝은 곳 둘레가 하얗게 번져 화면에 빛 안개가 한 겹 덮이는 효과"),
        ("역광", "인물 뒤나 옆 뒤에서 오는 빛. 가장자리를 밝게 감싼다"),
        ("보케", "초점이 맞지 않은 작은 빛이 동그랗게 흐려진 모습"),
("수채·잉크 스캔풍", "이 연구실이 붙인 이름. 얼굴은 실사풍 애니인데, 종이에 수채·잉크로 칠해 스캐너로 읽은 것처럼 보이는 화풍"),
        ("하이키", "그림 전체를 밝게 두고, 밝은 곳은 종이의 흰색까지 날려 버리는 방식. 어두운 색은 머리·옷의 검정에만 모은다"),
        ("종이 결", "종이 표면의 작은 오돌토돌함과 물감이 스며 생긴 얼룩. 인물이 아니라 화면 전체에 깔린다"),
        ("흩날리는 가닥", "머리 끝이 덩어리로 닫히지 않고, 펜으로 긁은 선 한 올 한 올이 윤곽 밖으로 뻗어 나가는 모습"),
        ("잉크 튐", "붓을 털었을 때 튄 것 같은 작은 점들. 머리 끝·옷 가장자리 근처에 모인다"),
        ("빛 샘(라이트 리크)", "필름 사진기에 빛이 새어 들어 생기는 무지개 띠나 붉은 번짐. 사진에서 빌린 효과"),
        ("남은 밑선", "물감 위에 지우지 않고 남겨 둔 연필 선. 옷 주름·소매 끝에서 보인다")]

STEPS = [
 dict(id="s1", title="밝은 곳은 종이 흰색까지 날리고, 어둠은 검정 한곳에 모은다", sub="하이키와 색 세 가지", link=("02_light.html#s1", "2부 1단계 그림자 단계"),
  see="두 그림 모두 피부·바탕이 거의 흰 종이색입니다. 그림자는 얇고, 진한 색은 흑발·검은 옷에만 몰려 있습니다. 색도 흰색·검정·강조색 하나(민트, 빨강)뿐입니다.",
  diff="1~5부의 실사풍 애니는 그림자를 끊김 없이 이어 깊이를 만들었습니다. 이 화풍은 그림자를 아예 줄이고, 종이의 흰색을 그대로 빛으로 씁니다. 수채화에서 흰 물감 대신 종이를 남겨 밝은 곳을 만드는 방법과 같습니다.",
  daily="한낮에 창가에서 찍은 사진이 하얗게 날아가도, 검은 머리와 옷은 또렷하게 남는 것과 같습니다.",
  word="very bright high-key light, white paper showing through, limited palette of white, black and one accent color"),
 dict(id="s2", title="얼굴에는 선을 빼고, 옷과 머리 끝에는 선을 남긴다", sub="남은 밑선과 흩날리는 가닥", link=("03_contour.html#s1", "3부 1단계 가는 색선"),
  see="얼굴 윤곽은 선이 거의 없고 색의 경계로만 보입니다. 대신 소매·겉옷에는 연필 선이 물감 위에 그대로 남아 있고, 머리 끝은 펜 선 한 올 한 올이 윤곽 밖으로 흩날립니다.",
  diff="실사풍 애니는 가는 색선을 윤곽 전체에 고르게 둡니다. 이 화풍은 선을 고르게 두지 않습니다. 얼굴은 사진처럼 선을 빼고, 옷과 머리는 스케치처럼 선을 남겨 '손으로 그렸다'는 느낌을 줍니다.",
  daily="완성한 수채화에서 밑그림 연필 자국을 일부러 지우지 않고 두는 것과 같습니다.",
  word="no outline on the face, thin pencil lines left visible over the paint on the clothes, loose scratchy pen-line hair strands flying outside the silhouette"),
 dict(id="s3", title="결은 피부가 아니라 종이에 넣는다", sub="종이 결·잉크 튐 — 4부의 경고를 피하는 길", link=("04_texture.html#s1", "4부 1단계 매끈한 광택 피부"),
  see="그림 전체에 고운 종이 결과 잉크 점이 깔려 있고, 머리 끝은 마른 붓처럼 갈라집니다. 그런데 피부는 여전히 모공 없이 매끈합니다.",
  diff="4부에서는 피부에 모공·잔결을 넣자 그림이 사진 쪽으로 넘어갔습니다. 이 화풍은 결을 훨씬 많이 넣는데도 사진이 되지 않습니다. 결을 넣은 곳이 피부가 아니라 종이와 물감이기 때문입니다. 종이 결은 '그림'이라는 표시가 됩니다.",
  daily="같은 거친 느낌이라도 얼굴에 붙으면 피부 트러블이고, 액자 속 종이에 있으면 수채화 종이의 멋입니다.",
  word="fine paper grain and small ink speckles over the whole picture, dry-brush hair ends, smooth glossy skin with no pores"),
 dict(id="s4", title="사진에서 빌린 효과는 바탕에만 둔다", sub="빛 샘·앞쪽 흐림", link=("03_contour.html#s2", "3부 2단계 배경 흐림"),
  see="둘째 그림에는 무지개 빛 띠가 바탕에 번지고, 앞쪽 재킷이 흐리게 뭉개져 있습니다. 필름 사진기의 빛 샘과 얕은 초점에서 빌린 효과입니다.",
  diff="3부에서 배경 흐림은 뒤쪽에만 넣었습니다. 이 화풍은 앞쪽까지 흐리게 하고 빛 샘을 더해 사진의 순간 같은 느낌을 냅니다. 다만 사진 효과는 바탕과 앞쪽에만 두고, 얼굴은 또렷한 애니 얼굴로 남겨야 그림 쪽에 머뭅니다.",
  daily="수채화를 필름 사진기로 다시 찍은 사진을 떠올리면 됩니다. 그림은 그대로인데 빛이 한 겹 덮입니다.",
  word="soft rainbow light-leak arc in the background, the nearest shoulder softly out of focus, the face stays sharp"),
]
STEPS_B = [
 dict(id="b1", title="빛이 물건에 닿고 끝나지 않고, 화면 전체로 번진다", sub="빛 번짐(블룸)", link=("02_light.html#s4", "2부 4단계 광원 크기"),
  see="네 그림 모두 창·눈밭처럼 밝은 곳 둘레가 하얗게 번지고, 화면 전체에 엷은 빛 안개가 한 겹 덮여 있습니다. 그래서 '눈이 부시다'고 느낍니다.",
  diff="2~4부의 실사풍 애니에서 빛은 인물과 바닥에 닿아 그림자를 만드는 데서 끝났습니다. 이 화풍은 눈(또는 사진기)에 들어온 빛이 넘쳐 번진 모습까지 그립니다. 빛이 그림 속 물건이 아니라 그림 위의 한 겹이 됩니다.",
  daily="밝은 창 쪽을 보면 창틀 둘레가 하얗게 번져 보이는 것과 같습니다.",
  word="dazzling light, soft white bloom glow spreading over the whole picture, gentle haze, low-contrast pastel colors"),
 dict(id="b2", title="뒤에서 오는 빛이 윤곽을 감싸 선을 지운다", sub="역광과 가장자리 감싸기", link=("03_contour.html#s3", "3부 3단계 가장자리 빛"),
  see="머리카락 가장자리, 뺨, 니트·패딩의 윤곽이 하얗게 빛나며 배경과 섞입니다. 빛이 닿는 쪽은 윤곽선이 빛 속에 녹아 거의 보이지 않습니다.",
  diff="3부의 가장자리 빛은 윤곽을 따라 도는 가는 빛 띠였습니다. 이 화풍은 그 빛을 두껍게 번지게 해, 빛 쪽 윤곽의 절반쯤을 아예 지웁니다. 반대쪽 윤곽과 눈·입은 또렷하게 남겨 얼굴을 지킵니다.",
  daily="해를 등진 사람의 머리카락이 금빛으로 테두리 지는 것과 같습니다.",
  word="strong warm backlight from the window, light wrapping around the edges of her hair, cheek and clothes, the eyes and mouth stay crisp"),
 dict(id="b3", title="광택은 크게, 그림자는 옅게", sub="큰 하이라이트와 빛 입자", link=("04_texture.html#s4", "4부 4단계 거칠기와 하이라이트"),
  see="머리카락에는 넓은 흰 하이라이트가, 피부·구두·조리대에는 반짝이는 광택이 있습니다. 공중에는 빛 입자와 흐린 눈송이(보케)가 떠 있습니다. 대신 그림자는 옅고 색은 파스텔입니다.",
  diff="4부에서는 거칠기로 하이라이트의 크기를 정했습니다. 이 화풍은 모든 것을 매끈하게 두고 하이라이트를 크게 키웁니다. 밝은 점이 많아질수록 화면이 눈부셔집니다. 다만 얼굴까지 하얗게 날리면 표정이 사라지니, 얼굴 광택은 작게 둡니다.",
  daily="갓 닦은 유리창과 젖은 눈길이 햇빛에 한꺼번에 반짝이는 장면과 같습니다.",
  word="glossy hair with large white highlights, softly glowing skin, floating light particles and bokeh, soft pale shadows"),
]
QUIZ_B = [("이 화풍이 '눈부시다'고 느껴지는 가장 큰 까닭은?", ["그림자가 진해서", "밝은 곳 둘레의 빛이 화면 전체로 번져서", "선이 굵어서"], 1,
           "맞아요. 빛이 그림 위의 한 겹이 됩니다.", "힌트: 창 둘레를 보세요."),
          ("역광이 윤곽을 감쌀 때 또렷하게 남겨야 하는 곳은?", ["머리카락 끝", "눈과 입", "옷 가장자리"], 1,
           "맞아요. 얼굴까지 빛에 녹으면 표정이 사라집니다.", "힌트: 2단계의 마지막 문장을 보세요.")]
QUIZ = [("이 화풍이 결을 많이 넣어도 사진이 되지 않는 까닭은?", ["결을 피부에 넣지 않고 종이·물감에 넣어서", "선을 굵게 그려서", "그림자를 끊어서"], 0,
         "맞아요. 결이 종이에 있으면 '그림'이라는 표시가 됩니다.", "힌트: 4부 1단계에서 모공을 어디에 넣었을 때 사진이 됐나요?"),
        ("이 화풍에서 진한 어둠은 어디에 모이나요?", ["얼굴 그림자", "흑발과 검은 옷", "배경 전체"], 1,
         "맞아요. 나머지는 종이 흰색에 가깝게 둡니다.", "힌트: 두 그림에서 가장 어두운 곳을 찾아보세요."),
        ("사진에서 빌린 효과(빛 샘·흐림)를 얼굴에 넣으면?", ["더 그림 같아진다", "사진 쪽으로 넘어가기 쉽다", "아무 변화가 없다"], 1,
         "맞아요. 사진 효과는 바탕과 앞쪽에만 둡니다.", "힌트: 4단계의 마지막 문장을 보세요.")]

PANEL_JS = r"""<script>(function(){var c=document.getElementById('p10c');if(!c)return;var x=c.getContext('2d'),W=c.width,H=c.height;
var box=document.getElementById('p10');var out=document.getElementById('p10r');
function rnd(s){return function(){s=(s*16807)%2147483647;return (s-1)/2147483646;};}
function draw(){var o={};box.querySelectorAll('input').forEach(function(i){o[i.name]=i.checked;});
 var hk=o.hk,cx=W*0.45,cy=H*0.52,R=68;
 x.fillStyle=o.paper?'#f5f1ea':'#e8edf3';x.fillRect(0,0,W,H);
 if(o.leak){var g=x.createRadialGradient(W*0.95,-40,120,W*0.95,-40,190);['rgba(255,90,90,0)','rgba(255,120,90,.35)','rgba(255,220,90,.35)','rgba(110,220,140,.3)','rgba(110,160,255,.3)','rgba(200,120,255,.25)','rgba(200,120,255,0)'].forEach(function(s,i){g.addColorStop(i/6,s);});x.fillStyle=g;x.fillRect(0,0,W,H);}
 x.fillStyle='rgba(60,70,90,'+(hk?0.1:0.22)+')';x.beginPath();x.ellipse(cx+12,cy+R+6,R*0.9,10,0,0,7);x.fill();
 var g2=x.createRadialGradient(cx-R*0.35,cy-R*0.4,4,cx,cy,R);
 if(hk){g2.addColorStop(0,'#ffffff');g2.addColorStop(0.55,'#fbf0ea');g2.addColorStop(0.85,'#efcfc4');g2.addColorStop(1,'#d9aea3');}
 else{g2.addColorStop(0,'#fde7da');g2.addColorStop(0.5,'#efc3a2');g2.addColorStop(0.85,'#c98f78');g2.addColorStop(1,'#a8705e');}
 x.fillStyle=g2;x.beginPath();x.arc(cx,cy,R,0,7);x.fill();
 x.fillStyle='rgba(255,140,150,.28)';x.beginPath();x.ellipse(cx+14,cy+14,16,9,0,0,7);x.fill();
 x.fillStyle='rgba(255,255,255,.9)';x.beginPath();x.ellipse(cx-26,cy-30,10,6,-0.6,0,7);x.fill();
 x.fillStyle='#1b1d2b';x.beginPath();x.arc(cx,cy,R,Math.PI*1.05,Math.PI*1.95);x.quadraticCurveTo(cx,cy-R*0.45,cx-R*0.99,cy-R*0.1);x.fill();
 var r=rnd(7);
 if(o.strand){x.strokeStyle='rgba(27,29,43,.85)';for(var k=0;k<38;k++){var a=-0.2-r()*1.4,sx=cx+Math.cos(a)*R*0.9,sy=cy+Math.sin(a)*R*0.9,L=30+r()*70;x.lineWidth=0.6+r()*0.9;x.beginPath();x.moveTo(sx,sy);x.bezierCurveTo(sx+L*0.4,sy-L*0.3*r(),sx+L*0.8,sy+L*(r()-0.3),sx+L,sy+L*(r()*0.8-0.2));x.stroke();}}
 if(o.sketch){x.strokeStyle='rgba(60,60,70,.55)';x.lineWidth=0.8;for(var k2=0;k2<3;k2++){x.beginPath();x.arc(cx+r()*3-1.5,cy+r()*3-1.5,R+1+r()*2,0.15+r()*0.2,1.4+r()*0.3);x.stroke();}}
 if(o.splat){for(var k3=0;k3<55;k3++){var px=cx+R*0.6+r()*130,py=cy-R+r()*120;x.fillStyle='rgba(27,29,43,'+(0.35+r()*0.5)+')';x.beginPath();x.arc(px,py,0.6+r()*2.2,0,7);x.fill();}}
 var d=x.getImageData(0,0,W,H),p=d.data,r2=rnd(11);
 if(o.paper||o.skin){for(var y=0;y<H;y++)for(var i=0;i<W;i++){var q=(y*W+i)*4,dx=i-cx,dy=y-cy,inb=dx*dx+dy*dy<R*R*0.92&&!(dy<-R*0.1&&p[q]<60);var n=0;
  if(o.paper)n+=(r2()-0.5)*16;if(o.skin&&inb)n+=(r2()-0.5)*46+((i%5==0&&y%4==0)?-30:0);if(n){p[q]+=n;p[q+1]+=n;p[q+2]+=n;}}x.putImageData(d,0,0);}
 if(o.bloom){var t=document.createElement('canvas');t.width=W;t.height=H;var tx=t.getContext('2d');tx.filter='blur(14px) brightness(1.25)';tx.drawImage(c,0,0);x.save();x.globalCompositeOperation='screen';x.globalAlpha=0.6;x.drawImage(t,0,0);x.restore();
  var g3=x.createRadialGradient(W,0,10,W,0,W*0.8);g3.addColorStop(0,'rgba(255,248,230,.75)');g3.addColorStop(1,'rgba(255,248,230,0)');x.fillStyle=g3;x.fillRect(0,0,W,H);}
 if(o.wrap){x.save();x.filter='blur(5px)';x.strokeStyle='rgba(255,250,235,1)';x.lineWidth=14;x.beginPath();x.arc(cx,cy,R-2,-1.9,0.5);x.stroke();x.restore();}
 if(o.spark){var r3=rnd(23);x.save();x.filter='blur(1.5px)';for(var k4=0;k4<40;k4++){x.fillStyle='rgba(255,250,235,'+(0.4+r3()*0.6)+')';x.beginPath();x.arc(r3()*W,r3()*H,1+r3()*(r3()<0.2?7:2.5),0,7);x.fill();}x.restore();}
 var onB=['bloom','wrap','spark'].filter(function(k){return o[k];}).length;
 var on=['hk','sketch','strand','splat','paper','leak'].filter(function(k){return o[k];}).length;
 var m;if(o.skin)m='<b>사진 쪽으로 넘어감</b> — 결이 피부(공)에 붙었습니다. 4부 1단계에서 본 것과 같습니다. 종이 결은 두고 피부 결은 끄세요.';
 else if(onB>=2&&on>=2)m='A와 B를 섞었습니다(A '+on+'개, B '+onB+'개). 종이 결 위에 빛이 번지면 어느 화풍인지 흐려집니다. 한 화풍씩 시험해 보세요.';
 else if(onB>=3)m='<b>눈부신 빛 번짐풍</b> — 빛이 공에 닿고 끝나지 않고 화면 전체로 번집니다. 공의 정면(얼굴)은 여전히 또렷합니다.';
 else if(onB>=1&&on===0)m='B 효과 '+onB+'개 — 실사풍 애니에 빛이 한 겹 덮이기 시작했습니다.';
 else if(on>=5)m='<b>수채·잉크 스캔풍</b> — 효과 '+on+'개. 얼굴(공)은 매끈한데, 종이·선·잉크가 그림이라는 표시를 합니다.';
 else if(on>=2)m='효과 '+on+'개 — 실사풍 애니에서 수채·잉크 쪽으로 가는 중입니다.';
 else m='효과 '+on+'개 — 1~5부의 실사풍 애니에 가깝습니다.';
 out.innerHTML=m;}
box.addEventListener('change',draw);draw();})();</script>"""

def build_p10(B):
    E = B.E
    t = f"{B.SERIES} 10부 — 새 화풍 두 가지: 수채·잉크 스캔풍과 눈부신 빛 번짐풍"
    d = "처음 보는 두 화풍 — 종이에 칠해 스캔한 듯한 수채·잉크 스캔풍, 빛이 화면 전체로 번지는 눈부신 빛 번짐풍 — 을 빛·윤곽·질감으로 나눠 1~5부의 실사풍 애니와 비교합니다."
    s = B.head(t, d, "og_05.jpg", FILE)
    s += B.nav([(f"#{x['id']}", f"A{k+1}") for k, x in enumerate(STEPS)] + [(f"#{x['id']}", f"B{k+1}") for k, x in enumerate(STEPS_B)] + [("#lab", "실험"), ("#make", "그림과 프롬프트"), ("#more", "B 더 보기"), ("#kids", "어린 시절"), ("#sum", "정리"), ("index.html", "목차")])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">10부 · 모델 하루·시아·모아 · 새 화풍</span><h1>새 화풍 두 가지<br><small style="font-size:.6em">A 수채·잉크 스캔풍 · B 눈부신 빛 번짐풍</small></h1>
<p class="lead">새로 받은 그림 여섯 장에서 이 연구실도 처음 보는 화풍 두 가지가 나왔습니다. <b>A 수채·잉크 스캔풍</b>(2장)은 얼굴은 1~5부의 실사풍 애니인데, 화면은 종이에 수채·잉크로 칠해 스캐너로 읽은 것처럼 보입니다. <b>B 눈부신 빛 번짐풍</b>(4장)은 창·눈밭의 빛이 인물에 닿고 끝나지 않고 화면 전체로 번져, 보는 눈이 부신 그림입니다. 두 화풍 모두 밝지만 밝은 까닭이 다릅니다. A는 종이 흰색을 남겨서, B는 광원의 빛이 넘쳐서 밝습니다. 이 차이를 <b>빛</b>, <b>윤곽</b>, <b>질감</b>으로 나눠 실사풍 애니와 비교합니다. 두 이름은 설명을 위해 이 연구실이 붙인 이름입니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{B.AUTHOR_URL}">저자 소개</a> · 2026-12-17 · {B.VER}</p></div></header>
<section><div class="wrap">{B.three("처음 보는 화풍 두 가지를 1~5부의 손잡이(빛·윤곽·질감·프롬프트)로 나눠 읽는 법을 배웁니다.", "새 화풍을 '느낌'으로만 보면 프롬프트로 옮길 수 없습니다. 무엇을 바꾼 화풍인지 나눠 보면 낱말이 나옵니다.", "A는 표지·포스터처럼 손으로 그린 맛이 필요한 그림, B는 계절·햇빛 장면처럼 따뜻하고 밝은 분위기가 필요한 그림의 요청문에 씁니다.", ABBR)}</div></section>
<section><div class="wrap"><h2>오늘의 과제</h2>{B.talk([
 ("teacher", "e07", "새로 받은 그림 두 장이에요. 저도 처음 보는 화풍인데, 실사풍 애니일까요, 아닐까요?"),
 ("jupanbot", "e16", "거칠고 점도 튀었으니 실사 쪽이죠! 'realistic, grainy'라고 쓰면 됩니다."),
 ("fruitfly", "e09", "잠깐요. 결이 어디에 있는지 봐요. 피부는 매끈한데 종이가 거칠어요. 하나씩 나눠 봐야 해요."),
 ("haru", "e15", "그리고 이 네 장은 눈이 부셔요. 둘 다 밝은데, 왜 느낌이 다를까요?"),
 ("teacher", "e09", "앞의 넷(A1~A4)은 수채·잉크 스캔풍, 뒤의 셋(B1~B3)은 눈부신 빛 번짐풍이에요. 모델은 하루·시아·모아가 나눠 맡습니다.")])}</div></section>
"""
    def stepsec(st, lab, q, head=""):
        return f"""{head}<section id="{st['id']}"><div class="wrap"><div class="step"><span class="kicker">{lab} · {E(st['sub'])}</span><h2>{E(st['title'])}</h2>
<div class="box"><b>그림에서 보이는 것</b><p>{E(st['see'])}</p><b>실사풍 애니와 다른 점</b> <small>(→ <a href="{st['link'][0]}">{E(st['link'][1])}</a>)</small><p>{E(st['diff'])}</p><b>일상으로 치면</b><p>{E(st['daily'])}</p></div>
<div class="promptbox" style="margin-top:10px"><b>프롬프트 낱말</b><pre>{E(st['word'])}</pre><button type="button" class="btn copy">복사하기</button></div>
{B.quiz(*q) if q else ''}</div></div></section>"""
    for k, st in enumerate(STEPS):
        s += stepsec(st, f"A{k+1}", QUIZ[k] if k < 3 else None, '<section><div class="wrap"><h2 style="margin:0">A 수채·잉크 스캔풍 — 그림 2장(시아·하루)</h2></div></section>' if k == 0 else "")
    for k, st in enumerate(STEPS_B):
        s += stepsec(st, f"B{k+1}", QUIZ_B[k] if k < 2 else None, '<section><div class="wrap"><h2 style="margin:0">B 눈부신 빛 번짐풍 — 그림 4장(모아·하루·시아·하루)</h2></div></section>' if k == 0 else "")
    s += """<section id="lab"><div class="wrap"><h2>실험 — 효과를 하나씩 켜 보기</h2><p class="muted">공 하나를 얼굴 대신 놓고, 두 화풍의 효과를 하나씩 켭니다. A의 '피부 결'은 비교용입니다. 켜 보면 4부의 경고가 다시 나타납니다.</p>
<div class="panel" id="p10"><div class="ph"><b>새 화풍 조립대</b><small>값은 모두 설명용 예시</small></div><div style="text-align:center"><canvas id="p10c" width="400" height="260" style="width:100%;max-width:520px;height:auto;border-radius:10px;border:1px solid #dfe6ee" role="img" aria-label="실험 그림: 효과를 켠 공"></canvas></div>
<div class="ctrl"><b style="margin-right:6px">A 수채·잉크 스캔풍</b><label><input type="checkbox" name="hk"> ① 하이키</label><label><input type="checkbox" name="sketch"> ② 남은 밑선</label><label><input type="checkbox" name="strand"> ② 흩날리는 가닥</label><label><input type="checkbox" name="splat"> ③ 잉크 튐</label><label><input type="checkbox" name="paper"> ③ 종이 결</label><label><input type="checkbox" name="leak"> ④ 빛 샘</label><label><input type="checkbox" name="skin"> 비교: 피부 결</label></div><div class="ctrl"><b style="margin-right:6px">B 눈부신 빛 번짐풍</b><label><input type="checkbox" name="bloom"> ① 빛 번짐</label><label><input type="checkbox" name="wrap"> ② 역광 감싸기</label><label><input type="checkbox" name="spark"> ③ 빛 입자</label></div>
<div class="readout" id="p10r" aria-live="polite"></div></div>
<p class="hint">해석: A 효과를 다섯 개 넘게 켜도 공(얼굴)이 매끈하면 그림으로 남습니다. 피부 결 하나만 켜면 바로 사진 쪽 신호가 됩니다. B는 셋을 모두 켜면 공 둘레와 화면이 함께 밝아집니다. A의 하이키와 비교해 보세요. 하이키는 공 안만 밝히고, 빛 번짐은 공 밖까지 번집니다.</p></div></section>""" + PANEL_JS
    figs = ""
    for j in JOBS[:6]:
        figs += f"""<div class="card">{B.art(j['key'], j['alt'], j['ar'], f"{j['who']} · 바탕: 새로 받은 그림 {j['key'][-1]}번")}<details class="code"><summary>이 그림의 프롬프트 (로컬 Qwen-Image-2.1)</summary><div class="promptbox"><pre>{E(prompt(j))}</pre><button type="button" class="btn copy">복사하기</button></div></details></div>"""
    s += f"""<section id="make"><div class="wrap"><h2>그림과 프롬프트 — 인물만 연구실 식구로</h2>
<p>6·7부 갤러리와 같은 방법입니다. 받은 그림을 바탕으로 두고 화풍·자세·구도·옷·배경·빛은 그대로, 인물만 바꿉니다. A: 1번 → 시아, 2번 → 하루 / B: 3번 → 모아, 4번 → 하루, 5번 → 시아, 6번 → 하루. 받은 그림은 다른 사람의 작품이라 싣지 않고 번호로만 적습니다. 그림은 로컬 Qwen-Image-2.1로 만듭니다.</p>
<div class="box"><b>이번에 새로 넣은 줄</b><ul style="margin:6px 0 0;padding-left:20px">
<li><b>화풍 지키기 줄</b>: 종이 결·잉크 점·흩날리는 가닥은 '지우지 말라'고 적었습니다. 로컬 편집은 잡티를 지우는 쪽으로 기울기 때문입니다(로컬 지침서는 보통 '종이 결 없이'를 넣습니다. 이번만 반대입니다).</li>
<li><b>옷 줄</b>: 첫째 그림의 비치는 겉옷은 불투명한 원피스 위에 입은 것, 둘째 그림의 캐미솔은 재킷과 입은 패션 상의라고 적어, 공통 수위 기준 줄 때문에 옷이 바뀌지 않게 했습니다.</li>
<li><b>B의 빛 지키기 줄</b>: '빛 번짐과 안개를 지우지 말고, 더 어둡거나 또렷하게 만들지 말라'고 적었습니다. 4번(교복 느낌)은 학교 문장을 뺀 스쿨룩으로, 4번 종이와 6번 입간판은 글자 없는 빈 면으로 바꾸게 했습니다(8부 글자 사례).</li></ul></div>
<div class="cards" style="margin-top:14px">{figs}</div>
<h3 style="margin-top:20px">바탕 그림 없이 처음부터 그릴 때의 화풍 줄 — A</h3>
<p class="muted">1~4단계 낱말을 한 줄로 모은 것입니다. 이 줄은 아직 이 연구실에서 시험하지 않았습니다. 결과가 나오면 실제로 어떻게 나왔는지 여기에 적습니다.</p>
<div class="promptbox"><pre>{E('Art style: anime illustration close to realism, painted with watercolor and ink on off-white paper and scanned; very bright high-key light with white paper showing through, limited palette of white, black and one accent color; no outline on the face, thin pencil lines left visible on the clothes, loose scratchy pen-line hair strands flying outside the silhouette with dry-brush ends; smooth glossy skin with no pores, soft pink blush; fine paper grain and small ink speckles over the whole picture; soft rainbow light leak in the background only, the face stays sharp.' + chr(10) + NOPHOTO)}</pre><button type="button" class="btn copy">복사하기</button></div>
<h3 style="margin-top:16px">B</h3><div class="promptbox"><pre>{E('Art style: polished bright anime illustration close to realism flooded with dazzling light; strong warm backlight, soft white bloom glow and gentle haze over the whole picture, light wrapping around the edges of her hair, cheek and clothes; glossy hair with large white highlights, softly glowing skin, floating light particles and bokeh; low-contrast pastel colors with soft pale shadows; the eyes and mouth stay crisp.' + chr(10) + NOPHOTO)}</pre><button type="button" class="btn copy">복사하기</button></div></div></section>
<section id="sum"><div class="wrap"><h2>정리</h2><div class="tbl"><table><thead><tr><th>무엇</th><th>실사풍 애니 (1~5부)</th><th>A 수채·잉크 스캔풍</th><th>B 눈부신 빛 번짐풍</th></tr></thead><tbody>
<tr><td><b>밝은 까닭</b></td><td>빛이 닿은 곳만 밝다</td><td>종이 흰색을 남겨서 (<a href="#s1">A1</a>)</td><td>광원의 빛이 화면 전체로 번져서 (<a href="#b1">B1</a>)</td></tr>
<tr><td><b>윤곽</b></td><td>가는 색선을 고르게</td><td>얼굴은 선 없음, 옷·머리 끝에 밑선과 흩날리는 가닥 (<a href="#s2">A2</a>)</td><td>역광 쪽 윤곽이 빛에 녹고, 눈·입은 또렷 (<a href="#b2">B2</a>)</td></tr>
<tr><td><b>질감</b></td><td>피부 매끈, 옷·머리에 결</td><td>피부 매끈, 결은 종이·물감에 (<a href="#s3">A3</a>)</td><td>모두 매끈, 하이라이트를 크게·그림자는 옅게 (<a href="#b3">B3</a>)</td></tr>
<tr><td><b>사진에서 빌린 것</b></td><td>뒤쪽 배경 흐림</td><td>빛 샘·앞쪽 흐림, 바탕에만 (<a href="#s4">A4</a>)</td><td>빛 번짐·보케·앞쪽 흐림</td></tr>
<tr><td><b>색</b></td><td>여러 색을 고루</td><td>흰색·검정·강조색 하나</td><td>낮은 대비의 파스텔</td></tr>
</tbody></table></div>
<p class="hint">주의할 점: 두 화풍의 이름과 나눔은 설명을 위한 것입니다. 받은 그림 여섯 장에서 읽어 낸 특징이며, 그린 사람의 의도나 쓰인 도구를 말하는 것이 아닙니다. A는 수채·잉크를 흉내 낸 디지털·생성 그림일 수 있습니다. B의 빛 번짐은 오래된 기법이지만, 화면을 이만큼 밝게 덮는 정도가 이 그림들의 특징입니다.</p>
<p style="margin-top:14px"><a class="btn" href="index.html">← 목차</a> <a class="btn" href="07_gallery2.html">7부 갤러리 2</a></p></div></section>"""
    more = sorted([j for j in JOBS if j.get("lvl")] + [e for e in EXTRA if not e.get("kid")], key=lambda j: j["key"])
    kids = sorted(KJOBS + [e for e in EXTRA if e.get("kid")], key=lambda j: j["key"])
    NOTES = {"n10_25b": "작화선생으로 바꾸라고 했지만 바탕 그림의 빨간 머리가 그대로 남았다",
             "n10_25c": "시아로 바꾸라고 했지만 바탕 그림의 빨간 머리가 그대로 남았다",
             "n10_13b": "작화선생으로 바꾸라고 했지만 머리는 바탕 그림의 은발로 남았다(귀의 연필만 들어감)"}
    card0 = lambda j, cap: f"""<div class="card">{B.art(j['key'], j['alt'], j['ar'], cap)}<details class="code"><summary>프롬프트</summary><div class="promptbox"><pre>{E(prompt(j))}</pre><button type="button" class="btn copy">복사하기</button></div></details></div>"""
    BADGE = '<span style="display:inline-block;margin-left:6px;padding:1px 7px;border-radius:9px;background:#e8f1ff;color:#1d4f91;font-size:.78em;font-weight:600">로컬 · Qwen-Image-2.1</span>'
    card = lambda j, cap: (lambda h: h.replace("</figcaption>", BADGE + "</figcaption>", 1))(card0_(j, cap))
    card0_ = lambda j, cap: card0(dict(j, alt=j["alt"] + " — " + NOTES[j["key"]]) if j["key"] in NOTES else j, cap + (" · 인물 바꾸기 실패" if j["key"] in NOTES else ""))
    gc = "".join(card(j, f"{j['key'][4:6]}번 · {j['who']} · B {j['lvl']}") for j in more)
    kc = "".join(card(j, f"어린 시절 · {j['who']} · 같은 장면: {j['key'][5:7]}번") for j in kids)
    src = [j for j in JOBS if j.get("lvl")]
    cnt = {k: sum(1 for j in src if j['lvl'] == k) for k in ("강함", "중간", "약함")}
    s += f"""<section id="more"><div class="wrap"><h2>B 더 보기 — 비슷한 화풍 {len(src)}장 × 인물 세 명</h2>
<p>B와 비슷하다고 받은 그림 {len(src)}장을, 장마다 인물 세 명(하루·시아·모아·작화선생 가운데 셋)으로 바꿔 {len(more)}장을 만듭니다. 같은 장면에서 인물만 바뀌므로, 인물이 바뀌어도 B의 빛이 그대로인지 나란히 볼 수 있습니다. 받은 그림마다 B의 세 가지(빛 번짐·역광 감싸기·큰 하이라이트)가 얼마나 들어 있는지 <b>강함·중간·약함</b>으로 붙였습니다(강함 {cnt['강함']} · 중간 {cnt['중간']} · 약함 {cnt['약함']}).</p>
<div class="box"><ul style="margin:0;padding-left:20px">
<li><b>강함</b>: 화면 전체가 빛 안개에 덮이고 역광이 윤곽을 지웁니다. B의 견본입니다.</li>
<li><b>중간</b>: 광택과 빛 입자는 있지만 빛 번짐은 창·바탕 쪽에만 있습니다. 무지개 빛 조각(A4의 빛 샘)이 함께 나오는 그림도 있습니다.</li>
<li><b>약함</b>: 밤 방·흰 바탕·납작한 색처럼 빛 번짐이 거의 없는 그림입니다. B와 무엇이 다른지 비교하는 데 씁니다.</li>
<li>교복 느낌 옷은 학교 문장을 뺀 스쿨룩으로, 교실은 카페로, 화면·칠판·간판·로고의 글자는 빈 면으로 바꿉니다. 코스튬 소품(뿔·꼬리·모자·고양이)은 그대로 둡니다. 작화선생은 30대 후반 얼굴로 그립니다.</li></ul></div>
<div class="box" style="margin-top:12px"><b>결과에서 본 것 (2026-12-18, 로컬 Qwen-Image-2.1, 120장 × 후보 2개)</b><ul style="margin:6px 0 0;padding-left:20px">
<li><b>B 약함 그림도 밝아졌다</b>: 밤 방에서 컴퓨터를 보는 두 장(14·15번)과 흰 바탕·청록 바탕의 코스튬 두 장(11·12번)이 모두 빛이 번지는 밝은 그림으로 나왔다. 요청문의 B 화풍 줄이 바탕 그림의 빛보다 세게 들었다. 약함 그림을 비교용으로 남기려면 B 화풍 줄을 빼고 다시 만들어야 한다.</li>
<li><b>머리색이 강한 바탕은 인물이 잘 안 바뀐다</b>: 빨간 머리(25번)는 작화선생·시아 두 장 모두, 은발(13번)은 작화선생 한 장이 바탕 그림의 머리를 그대로 남겼다. 아래 그림에 '인물 바꾸기 실패'로 표시했다.</li>
<li><b>작화선생</b>은 짧은 남색 단발과 귀의 연필이 대부분 들어갔다. 후보 두 장 가운데 은발·금발이 섞여 나온 세 장(18c·27c·34b)은 다른 후보를 골랐다.</li>
<li><b>글자 지우기</b>는 파쇄기 앞 종이, 눈사람 옆 입간판, 빙수 컵 모두 빈 면으로 나왔다.</li>
<li><b>어린 시절</b> 열다섯 장은 모두 반바지와 긴 양말 차림의 아이 그림으로 나왔고, 빛과 배경은 같은 장면의 성인 그림과 같다.</li></ul></div>
<div class="cards" style="margin-top:14px">{gc}</div>
<h3 id="kids" style="margin-top:22px">어린 시절 — 하루·시아·모아·작화선생이 아이였을 때</h3>
<p>B 장면 가운데 다섯 장은 같은 빛과 배경으로 네 사람의 어린 시절(9세 안팎)을 장면마다 세 명씩, 모두 {len(kids)}장 그립니다. 옷은 아이 일상복(반바지와 긴 양말)으로 바꾸고, 자세는 자연스럽게 서거나 노는 모습으로 둡니다. 같은 장면의 성인 그림과 나란히 보면, 얼굴과 몸의 비율을 바꿔도 B의 빛은 그대로라는 것을 확인할 수 있습니다.</p>
<div class="cards" style="margin-top:10px">{kc}</div></div></section>"""
    s += B.kg_block("10_new_style", [FILE])
    s += B.footer().replace("그림 속 인물도 모두 성인입니다", "그림 속 인물도 모두 성인입니다")
    s = s.replace("<p>등장인물은 모두 성인 연구원입니다", "<p>10부 '어린 시절' 열다섯 장은 하루·시아·모아·작화선생의 어린 시절(9세 안팎)을 아이 일상복과 자연스러운 자세로 그린 것입니다. 그 밖의 등장인물은 모두 성인 연구원입니다", 1)
    open(os.path.join(B.ROOT, FILE), "w").write(s)

KG_ADD = [
 ("concept/scan-style", "Concept", "수채·잉크 스캔풍", "Watercolor-ink scan style", FILE, "#make", "얼굴은 실사풍 애니, 화면은 종이에 수채·잉크로 칠해 스캔한 것처럼 보이는 화풍"),
 ("method/high-key", "Method", "하이키", "High-key light", FILE, "#s1", "밝은 곳은 종이 흰색까지, 어둠은 검정 한곳에"),
 ("method/left-lines", "Method", "남은 밑선과 흩날리는 가닥", "Left sketch lines and flying strands", FILE, "#s2", "얼굴은 선 없음, 옷·머리 끝에만 선을 남긴다"),
 ("concept/paper-grain", "Concept", "결은 종이에", "Grain on paper, not skin", FILE, "#s3", "결을 피부가 아니라 종이·물감에 넣으면 사진이 되지 않는다"),
 ("concept/bloom-style", "Concept", "눈부신 빛 번짐풍", "Dazzling bloom style", FILE, "#b1", "광원의 빛이 화면 전체로 번지고 역광이 윤곽을 감싸는 실사풍 애니"),
 ("method/backlight-wrap", "Method", "역광 감싸기", "Backlight wrap", FILE, "#b2", "빛 쪽 윤곽은 빛에 녹이고 눈·입은 또렷하게"),
 ("method/big-highlight", "Method", "큰 하이라이트와 빛 입자", "Large highlights and particles", FILE, "#b3", "광택은 크게, 그림자는 옅게"),
 ("concept/light-leak", "Concept", "빛 샘", "Light leak", FILE, "#s4", "사진에서 빌린 효과는 바탕과 앞쪽에만"),
]
EDGE_ADD = [("concept/smooth-skin", "explains", "concept/paper-grain"), ("method/aperture", "explains", "concept/light-leak"), ("method/shade-levels", "explains", "method/high-key"),
            ("method/colored-line", "explains", "method/left-lines"), ("concept/rim", "explains", "method/backlight-wrap"), ("method/roughness", "explains", "method/big-highlight")]

def pack(ql, *imgs, jobs=None, name="6장"):
    global JOBS
    if jobs is not None: JOBS = jobs
    import zipfile, io
    from PIL import Image
    ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.dirname(os.path.abspath(ql)))
    from qwen_local import LOCAL_MARK, TEXT_FREE
    rows = []
    SIZES, IMGS = {}, {}
    for j, src in zip(JOBS, imgs):
        im = Image.open(src).convert("RGB"); f = 1536 / max(im.size)
        im = im.resize((round(im.size[0] * f), round(im.size[1] * f)), Image.LANCZOS)
        w, h = im.size[0] // 32 * 32, im.size[1] // 32 * 32; l, t = (im.size[0] - w) // 2, (im.size[1] - h) // 2
        IMGS[j["src"]] = im.crop((l, t, l + w, t + h)); SIZES[j["key"]] = f"{w}x{h}"
    for j in JOBS:
        p = prompt(j); first, _, rest = p.partition("\n")
        rows.append(dict(key=j["key"], size=SIZES[j["key"]], refs=["refs/" + j["src"], "refs/" + j["head"]], prompt=first + "\n" + LOCAL_MARK + " " + TEXT_FREE + "\n" + rest,
                         page=FILE, part="10부 새 화풍", alt=j["alt"], engine="qwen-local", keep_ref_size=True))
    zp = os.path.join(ROOT, "docs", f"drawing_lab_16_10부_새화풍_로컬작업_{name}.zip")
    readme = f"""drawing_lab_16 10부 새 화풍 두 가지 — 로컬 Qwen 작업 꾸러미 ({len(JOBS)}장, 기본 엔진 Qwen-Image-2.1)

창 1 (ComfyUI 2.1, 닫지 않음):
    conda activate D:\\users\\mrobo\\comfyui21
    cd /d I:\\AI\\ComfyUI_21
    python main.py --listen 127.0.0.1 --port 8189
창 2 (작업):
    conda activate D:\\users\\mrobo\\comfyui21
    cd /d I:\\AI\\qwen\\qwen_jobs        (이 zip을 I:\\AI\\qwen 에 푼 폴더)
    python qwen_local.py --dry-run
    python qwen_local.py --variants 3 --upscale 0
결과: out_21 폴더와 log_21.csv 를 zip으로 보내 주세요.

""" + "".join(f"- {j['key']} → {j['who']}" + (f" (B {j['lvl']})" if j.get("lvl") else "") + "\n" for j in JOBS) + """- 바탕 그림 크기에 맞춤(keep_ref_size). 바탕은 긴 변 1536px 안팎, 32의 배수로 줄였습니다.
- A는 종이 결·잉크 점을, B는 빛 번짐·안개를 '지우지 말라'고 적었습니다. 결과에서 사라졌으면 그대로 10부에 적습니다.
- 글자가 있던 그림(종이·간판·화면·로고)은 지우게 했습니다. 글자가 남은 후보는 고르지 않습니다.
- 장수가 많으면 --variants 2 로 줄여도 됩니다.
- 받은 그림은 다른 사람의 작품이라 사이트·저장소에 올리지 않습니다.
"""
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("qwen_jobs/jobs.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
        z.writestr("qwen_jobs/README.txt", readme)
        z.write(ql, "qwen_jobs/qwen_local.py")
        for nm, im in IMGS.items():
            b = io.BytesIO(); im.save(b, "PNG" if nm.endswith(".png") else "JPEG", **({} if nm.endswith(".png") else {"quality": 93})); z.writestr("qwen_jobs/refs/" + nm, b.getvalue())
        for h in sorted({j["head"] for j in JOBS}):
            z.write(os.path.join(ROOT, "build", "qwen_refs", h), "qwen_jobs/refs/" + h)
    print("→", zp)

if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "pack":
    pack(*sys.argv[2:], jobs=JOBS[:6])
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "pack_all":   # pack_all <qwen_local.py> <받은 그림 폴더> — 120장 한 꾸러미
    FIRST6 = ["bf515b6e-image.jpg", "0e4a8f58-image.jpg", "e72074a2-image.jpg", "59916878-image.jpg", "694a10d0-image.jpg", "7a65a9dc-image.jpg"]
    allj = JOBS[:6] + [j for j in JOBS if j.get("lvl")] + KJOBS + EXTRA
    paths = [os.path.join(sys.argv[3], FIRST6[i] if i < 6 else j["file"] + "-image.png") for i, j in enumerate(allj)]
    pack(sys.argv[2], *paths, jobs=allj, name=f"전체_{len(allj)}장")
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "pack_extra":
    pack(sys.argv[2], *[os.path.join(sys.argv[3], j["file"] + "-image.png") for j in EXTRA], jobs=EXTRA, name=f"인물늘리기_{len(EXTRA)}장")
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "pack_kids":
    pack(sys.argv[2], *[os.path.join(sys.argv[3], j["file"] + "-image.png") for j in KJOBS], jobs=KJOBS, name="어린시절_5장")
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "pack_more":   # pack_more <qwen_local.py> <받은 그림 폴더>
    more = [j for j in JOBS if j.get("lvl")]
    pack(sys.argv[2], *[os.path.join(sys.argv[3], j["file"] + "-image.png") for j in more], jobs=more, name=f"B더보기_{len(more)}장")


def patch_gallery(B):
    """7부 갤러리 2에 10부 그림 묶음(로컬 · Qwen-Image-2.1 표시)을 붙인다. build.py가 갤러리를 만든 뒤 부른다."""
    E = B.E
    path = os.path.join(B.ROOT, "07_gallery2.html"); s = open(path).read()
    if "grp-new-a" in s: return
    BADGE = '<span style="display:inline-block;margin-left:6px;padding:1px 7px;border-radius:9px;background:#e8f1ff;color:#1d4f91;font-size:.78em;font-weight:600">로컬 · Qwen-Image-2.1</span>'
    NOTES = {"n10_25b": "인물 바꾸기 실패 — 바탕 그림의 빨간 머리가 남음", "n10_25c": "인물 바꾸기 실패 — 바탕 그림의 빨간 머리가 남음", "n10_13b": "인물 바꾸기 실패 — 머리가 바탕 그림의 은발로 남음"}
    def card(j, cap):
        alt = j["alt"] + (" — " + NOTES[j["key"]] if j["key"] in NOTES else "")
        if j["key"] in NOTES: cap += " · " + NOTES[j["key"]]
        fig = B.art(j["key"], alt, j["ar"], cap).replace("</figcaption>", BADGE + "</figcaption>")
        return f'<div class="card" id="{j["key"]}">{fig}<details class="code"><summary>이 그림의 프롬프트</summary><div class="promptbox"><pre>{E(prompt(j))}</pre><button type="button" class="btn copy">복사하기</button></div></details></div>'
    first = JOBS[:6]
    more = sorted([j for j in JOBS if j.get("lvl")] + [e for e in EXTRA if not e.get("kid")], key=lambda j: j["key"])
    kids = sorted(KJOBS + [e for e in EXTRA if e.get("kid")], key=lambda j: j["key"])
    def grp(gid, title, desc, items, capf):
        return (f'<details class="gal-group" id="{gid}"><summary><b>{title}</b> · {len(items)}장 {BADGE}</summary><p class="muted">{desc} <a href="10_new_style.html">10부에서 자세히</a></p><div class="cards">'
                + "".join(card(j, capf(j)) for j in items) + '</div></details>')
    html = (grp("grp-new-a", "10부 새 화풍 A·B", "처음 받은 새 화풍 그림 6장(A 수채·잉크 스캔풍 2장, B 눈부신 빛 번짐풍 4장)에서 인물만 바꾼 그림입니다.", first, lambda j: f"{'A' if j['style'] == 'A' else 'B'} · {j['who']}")
            + grp("grp-new-b", "10부 B 더 보기 — 눈부신 빛 번짐풍", "B와 비슷한 받은 그림 33장을 장마다 인물 세 명(하루·시아·모아·작화선생 가운데 셋)으로 바꾼 그림입니다.", more, lambda j: f"{j['key'][4:6]}번 · {j['who']} · B {j['lvl']}")
            + grp("grp-new-kids", "10부 어린 시절", "B 장면 다섯 개를 하루·시아·모아·작화선생의 어린 시절(9세 안팎)로 그린 그림입니다. 옷은 반바지와 긴 양말입니다.", kids, lambda j: f"어린 시절 · {j['who']} · 같은 장면 {j['key'][5:7]}번"))
    n = len(first) + len(more) + len(kids)
    end = '<p style="margin-top:16px"><a class="btn" href="06_gallery.html">← 6부 갤러리 1</a></p></div></section>'
    s = s.replace(end, html + end, 1)
    import re
    s = re.sub(r"<h2>갤러리 2 — (\d+)장</h2>", lambda m: f'<h2>갤러리 2 — {int(m.group(1)) + n}장</h2><p class="muted">{BADGE} 표시가 붙은 묶음은 회원님 컴퓨터의 로컬 Qwen-Image-2.1로 만든 10부 그림입니다.</p>', s, 1)
    open(path, "w").write(s)
