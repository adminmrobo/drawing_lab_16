# -*- coding: utf-8 -*-
"""구조 분해 페이지의 자료. 좌표는 600×900 그림에서 눈으로 짚은 위치이고, 비율과 각도는 이 좌표로 계산한다."""
import math
def D(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
def tilt(a, b):
    t = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])); return "거의 수평" if abs(t) < 1.5 else f"{abs(t):.0f}°, 화면 {'오른쪽' if t > 0 else '왼쪽'}이 낮음"
HARU = "Haru, an adult woman in her twenties, long straight pink hair with navy streaks, one thick navy streak down the center of the bangs, two round hair buns, blue eyes"
SIA = "Sia, an adult woman in her twenties, long straight jet-black hair, gray eyes, small silver drop earrings"
MOA = "Moa, an adult woman in her twenties, long wavy ash-beige hair, white frilled headband, white ribbon over her LEFT ear (viewer's right), amber eyes"
DOC = "the Professor, an adult man in his thirties, spiky charcoal hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses"
TEA = "the Art Teacher, an adult woman in her late thirties, chin-length dark navy bob, a small yellow pencil-shaped hairpin on the viewer's right, calm narrow eyes"
def P(c,*d,w=5): return [("path",q,c,w) for q in d]
def L(c,*p,w=3): return [("line",list(q),c,w) for q in p]
def dots(c,r,*p): return [("dot",q,c,r) for q in p]
def cir(cx,cy,r,c="T"): return P(c,f"M{cx-r},{cy} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0")
def ew(p): return max(x for x,_ in p)-min(x for x,_ in p)
def eh(p): return max(y for _,y in p)-min(y for _,y in p)
def face_o(cx,top,eye,hw,chin,cc=None):
    k=cx if cc is None else cc
    return P("out",f"M{cx},{top} C{cx-hw*.8:g},{top} {cx-hw-8},{eye-90} {cx-hw},{eye} C{cx-hw+3},{eye+(chin-eye)*.5:g} {k-hw*.6:g},{chin-28} {k},{chin} C{k+hw*.6:g},{chin-28} {cx+hw-3},{eye+(chin-eye)*.5:g} {cx+hw},{eye} C{cx+hw+8},{eye-90} {cx+hw*.8:g},{top} {cx},{top}Z",w=3)
FT="구조 분해 방식은 18편 포즈 구조도에서 이어졌습니다. 자리는 자동 추출이 아니라 그림을 보고 직접 짚었습니다."
APR=", wearing a black dress with a white frilled apron and a gray bow";HOOD=", wearing a lavender hoodie and a white lab coat";CARD=", wearing a camel cardigan over a white blouse with a plaid bow"
def wig(who,style,eyes): return who.split(", an adult")[0]+", an adult woman in her twenties; HAIRSTYLE CHANGE (a wig, ignore the hairstyle of the reference): "+style+"; "+eyes+" eyes"
def hx(*ps): return [("poly",p,"eye",.16) for p in ps]
def br(a,b): return f"{abs(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))):.0f}°"
CLOSE="Framing: close-up portrait, the head fills most of the picture, cropped at the upper chest; not a full-body picture."
UP="Framing: upper body from the top of the head to the waist, the figure fills the picture; not a full-body picture."
FULL="Framing: full body, head to toe inside the frame, front view."
FACE_EN="It is a facial expression map: red lines = eyebrows, blue shapes = eyes with filled blue irises, orange shape = mouth, golden dots = sweat drops, golden lines = tears, magenta lines = symbols such as blush, gloom or trembling, golden arrow = gaze direction, green = glasses, yellow = the character's right arm and hand, red limb with dots = left arm and hand, teal = face center and eye level, gray = outlines."

def pol(c,o,*ps): return [("poly",list(p),c,o) for p in ps]
def tube(a,b,r1,r2,c):
    t=math.atan2(b[1]-a[1],b[0]-a[0])+math.pi/2; x,y=math.cos(t),math.sin(t)
    return [("poly",[(a[0]+x*r1,a[1]+y*r1),(b[0]+x*r2,b[1]+y*r2),(b[0]-x*r2,b[1]-y*r2),(a[0]-x*r1,a[1]-y*r1)],c,.16)]
def ov(cx,cy,rx,ry,c,w=5): return P(c,f"M{cx-rx},{cy} a{rx},{ry} 0 1,0 {2*rx},0 a{rx},{ry} 0 1,0 {-2*rx},0",w=w)
def ar(a,b): return [("line",[a,b],"sun",7,"",True)]
CREDIT="구조 분해 방식은 18편 포즈 구조도에서 이어졌습니다. 자리는 그림을 보고 직접 짚었습니다."

ART='''polished high-detail anime illustration close to realism, anime key-visual quality: thin dark-brown lineart with varied line weight, soft smooth gradient shading with strong contrast and deep dark accents in the hair and eyes, large glossy anime eyes with gradient irises and multiple sparkling highlights, glossy hair with many fine translucent strands and flyaways lit by a glowing rim light, smooth skin with soft blush on the cheeks and nose and a soft glossy sheen, vivid saturated colors with a neutral-to-cool color balance (not sepia, not yellowed, not washed out), bright directional sunlight or window light, a fully detailed background scenery softly blurred with depth of field, bokeh and floating light particles. This is an anime illustration, NOT a photograph, NOT a 3D render, NOT a cosplay photo: keep the anime face with large expressive anime eyes.'''
META = dict(repo="drawing_lab_16", art=ART, series="구조 먼저 그리기 연구실 16 · 실사에 가까운 애니 특강", short="실사풍 애니 특강", h1="구조 분해 — 완성된 그림에서 빛의 지도를 꺼낸다",
 desc="실사풍 애니 6장에서 빛의 방향, 그늘의 자리, 가장자리 빛과 결을 꺼내고 실제 밝기를 재어 다시 만듭니다.",
 lead="실사풍 애니는 선보다 빛으로 그립니다. 빛이 들어온 곳과 막힌 곳을 지도로 그려 보면, 같은 인물이 왜 다르게 보이는지 알 수 있습니다.",
 how="그림마다 완성 그림, 구조만, 겹쳐 보기를 나란히 놓았습니다. 금색은 빛, 짙은 회색은 그늘, 자주색은 옷감의 결입니다. 몸의 자리는 옅은 관절 선으로 표시했습니다.",
 note="밝기는 컴퓨터로 그 자리의 색을 읽은 값입니다. 0이 검정, 100이 흰색입니다. 그림을 만든 AI는 로컬 모델이고, 다시 만든 그림은 GPT로 만들었습니다.",
 key=[("sun","빛의 방향과 밝은 곳"),("sh","그늘"),("add","옷감의 결"),("T","어깨와 골반·반사광"),("RA","오른팔"),("LA","왼팔"),("RL","오른다리"),("LL","왼다리")],
 guide_en="It is a light map on a simple pose: golden arrows = direction of the light, golden shapes and golden lines = brightly lit areas and rim light, dark gray shapes = shadow areas, magenta lines = direction of the fabric texture, green arrows and lines = shoulders, hips and light bouncing up from the floor, gray oval = head, yellow and red limbs = right and left arms, purple and blue limbs = right and left legs.",foot=CREDIT)
def B(**k): return k
w1=pol("sun",.16,[(95,735),(395,735),(545,898),(255,898)],[(200,120),(235,160),(245,640),(195,560)])+pol("sh",.2,[(372,240),(415,310),(418,425),(425,605),(355,625),(365,430)],[(310,640),(385,640),(385,770),(345,770)])+[("body",B(neck=(305,205),Rs=(248,240),Ls=(368,240),Re=(215,350),Rw=(228,440),Le=(405,350),Lw=(393,445),Rh=(275,470),Lh=(345,470),Rk=(270,630),Ra=(268,785),Lk=(362,640),La=(358,790)),(305,115,52,72),0)]+ar((40,90),(190,235))
w2=pol("sh",.28,[(410,11),(600,11),(600,888),(480,888),(380,770),(345,620),(300,455),(305,210),(330,190),(362,120)])+pol("sun",.14,[(130,11),(240,120),(215,260),(205,600),(240,640),(200,740),(135,700)])+[("body",B(neck=(308,205),Rs=(250,240),Ls=(368,240),Re=(215,350),Rw=(222,430),Le=(400,350),Lw=(390,430),Rh=(275,470),Lh=(345,470),Rk=(265,630),Ra=(258,780),Lk=(360,630),La=(357,785)),(307,118,52,70),0)]+ar((20,250),(185,330))
w3=pol("sh",.5,[(200,845),(250,858),(290,835),(285,862),(230,870)],[(305,865),(345,880),(385,850),(480,885),(330,887)])+[("body",B(neck=(308,205),Rs=(248,245),Ls=(358,245),Re=(178,305),Rw=(240,385),Le=(398,335),Lw=(388,430),Rh=(265,445),Lh=(335,445),Rk=(262,640),Ra=(272,775),Lk=(350,650),La=(357,790)),(307,120,48,66),0)]+ar((590,70),(445,220))+L("T",[(130,850),(165,730)],[(150,735),(165,730),(172,750)],[(480,850),(455,730)],[(440,748),(455,730),(470,745)],w=6)
w4=P("sun","M300,28 C240,32 232,80 231,125 C222,210 205,270 186,350","M300,28 C362,34 368,80 368,125 C380,210 400,250 433,320","M225,215 Q195,340 172,455","M365,210 Q400,330 412,455","M243,345 L145,712","M345,345 Q400,500 440,715",w=6)+[("body",B(neck=(300,190),Rs=(235,215),Ls=(362,215),Re=(208,350),Rw=(180,480),Le=(395,345),Lw=(405,480),Rh=(262,370),Lh=(338,370),Rk=(270,620),Ra=(265,800),Lk=(325,620),La=(322,805)),(298,105,52,72),0)]+ar((520,40),(410,130))+ar((80,40),(190,130))
w5=[("ell",300,170,88,130)]+L("T",[(200,370),(440,385)],w=8)+L("LA",[(440,385),(420,660),(170,555)],w=9)+L("RA",[(200,370),(150,540),(150,620),(260,650)],w=9)+P("add","M390,400 L380,620 M415,400 L405,640 M440,410 L435,650 M400,650 Q300,640 200,560 M395,690 Q290,670 190,590 M180,390 L160,500 M205,400 L185,505 M320,470 L330,560 M285,490 L290,560",w=4)+pol("sh",.24,[(470,400),(480,640),(465,760),(430,790),(445,640),(445,420)],[(250,665),(395,700),(330,740),(215,690)])+ar((30,60),(170,200))
w6=[("ell",302,150,88,122)]+L("T",[(195,330),(415,330)],w=8)+L("RA",[(195,330),(150,520),(125,730)],w=9)+L("LA",[(415,330),(455,520),(475,730)],w=9)+P("sun","M228,112 Q250,95 275,118 Q300,95 330,115 Q350,95 375,120","M150,340 Q125,450 105,620",w=7)+dots("sun",6,(259,182),(272,197),(334,177),(347,192))+pol("sh",.22,[(425,340),(445,440),(485,610),(490,700),(440,690),(405,520),(395,400)])+P("add","M170,380 L145,560 M190,390 L170,590 M210,400 L200,600 M385,400 L390,600",w=4)+ar((60,60),(180,180))
SW="Background: "
def it(id,img,name,lead,frm,s,n,pr,fix,to,who,ref,why,bg,fr=FULL): return dict(id=id,key="st16_"+id,img=img,name=name,lead=lead,**{"from":frm},s=s,n=n,pr=pr,fix=fix,to=to,who=who,ref=ref,fr=fr,why=why,bg=SW+bg)
ITEMS=[
it("window","m1_1b","창가의 하루 — 밝기가 천천히 바뀐다","큰 창에서 온 빛은 그늘의 경계를 부드럽게 만듭니다.",("01_history.html","1부"),w1,
 [("왼쪽 소매의 밝기","83",""),("오른쪽 소매의 밝기","71","두 소매의 차이는 12입니다."),("바닥에 떨어진 빛","82","창 모양으로 퍼집니다.")],
 [("빛","왼쪽의 큰 창에서 옵니다.","Light: large window on the viewer's left, soft daylight, gentle gradient from the lit side to the shaded side."),("그늘","화면 오른쪽이 조금만 어둡습니다.","Shadow: the side of the body on the viewer's right is only slightly darker, no hard edge."),("바닥","창 모양의 빛이 발밑에 닿습니다.","Floor: a slanted patch of window light falls on the wooden floor around the feet.")],
 ("빛이 전체에 고르게 퍼져 옆면의 입체감이 약합니다.","The shaded sleeve is clearly darker than the lit sleeve, about one third darker."),
 "시아로 옮기기",SIA+", wearing a white blouse, a long gray cardigan, black trousers and white sneakers","sia_anime_base.png","검은 머리에서도 부드러운 빛의 변화가 보이는지 봅니다.","a bright room with a tall window on the left and pale walls."),
it("spot","m2_1b","스포트라이트의 하루 — 밝은 쪽과 어두운 쪽이 갈라진다","작고 센 빛은 그늘의 경계를 칼처럼 세웁니다.",("02_light.html","2부"),w2,
 [("벽의 밝은 곳 : 어두운 곳","95 : 15","여섯 배쯤 차이가 납니다."),("후드의 밝은 곳 : 어두운 곳","67 : 27","몸 한가운데에서 갈라집니다."),("그늘의 경계","또렷한 직선","벽에서 몸까지 이어집니다.")],
 [("빛","왼쪽에서 좁고 센 빛이 옵니다.","Light: one small hard spotlight from the viewer's left, sharp-edged shadows."),("경계","빛과 그늘이 몸 가운데에서 갈라집니다.","Boundary: the line between light and shadow runs vertically down the middle of the body and continues on the wall."),("벽","화면 오른쪽 벽은 거의 검습니다.","Wall: the wall on the viewer's right falls into almost black shadow.")],
 ("얼굴의 그늘은 옅어서 몸의 그늘과 세기가 다릅니다.","The shadow on the face is as dark as the shadow on the clothes, the eye on the shaded side still visible."),
 "모아로 옮기기",MOA+CARD+", a long brown skirt, white socks and brown loafers","moa_anime_base.png","얼굴과 몸의 그늘이 같은 세기로 맞춰지는지 봅니다.","a plain wall, bright on the left and almost black on the right, wooden floor."),
it("floor","m2_2a","마루에 선 하루 — 발밑의 그늘이 무게를 만든다","신발 바로 밑의 어두운 선이 없으면 몸이 떠 보입니다.",("02_light.html","2부"),w3,
 [("바닥의 밝은 곳","96",""),("신발 바로 밑","24","바닥보다 네 배쯤 어둡습니다."),("반사광","바닥에서 위로","바지 아랫부분이 따뜻한 색을 띱니다.")],
 [("닿은 곳","신발 밑에 가장 진한 그늘을 넣습니다.","Contact shadow: a narrow, very dark shadow directly under both shoes, darkest where the soles touch the floor."),("반사광","마루의 따뜻한 빛이 바지에 비칩니다.","Bounce light: warm light from the sunlit wooden floor softly tints the lower legs from below."),("자세","오른손을 허리에 올립니다.","Pose: right hand on the hip, left arm down, facing the viewer.")],
 ("바닥 그림자가 한쪽 발에서만 길게 이어집니다.","Both feet cast shadows in the same direction, toward the viewer's right."),
 "작화선생으로 옮기기",TEA+", wearing a gray button-up shirt, black trousers and black loafers","teacher_full.png","검은 구두에서도 발밑의 그늘이 구별되는지 봅니다.","a sunlit room with a wooden floor, glass walls and garden trees outside."),
it("rim","m3_2a","밤거리의 시아 — 가장자리 빛이 몸을 떼어 낸다","검은 옷과 검은 머리가 밤에 묻히지 않는 까닭은 얇은 빛 한 줄입니다.",("03_contour.html","3부"),w4,
 [("가장자리 빛의 밝기","75~87","머리카락과 소매에서 쟀습니다."),("머리카락 안쪽","13",""),("옷 안쪽","8","가장자리보다 열 배쯤 어둡습니다.")],
 [("빛","뒤쪽 양옆에서 옵니다.","Light: two back lights behind the figure, left and right; the front stays dark."),("가장자리","머리와 소매를 따라 얇게 빛납니다.","Rim light: a thin bright warm line follows the outline of the hair, shoulders, sleeves and the hem of the clothes."),("배경","불빛을 흐리게 둡니다.","Background lights are out of focus so the outline stays the sharpest part.")],
 ("치마의 오른쪽 가장자리에는 빛이 거의 없습니다.","The rim light is equally visible on both sides, from head to hem."),
 "하루로 옮기기",HARU+", wearing a long navy coat, black trousers and black boots","haru_anime_base.png","머리색이 밝은 인물에게도 가장자리 빛이 필요한지 봅니다.","a city street at night with blurred lights, dark blue sky."),
it("knit","m4_2a","팔짱 낀 모아 — 옆에서 온 빛이 짜임을 세운다","옷감의 결은 빛이 비스듬히 스칠 때 가장 잘 보입니다.",("04_texture.html","4부"),w5,
 [("결의 방향","소매를 따라감","팔이 굽으면 결도 함께 굽습니다."),("빛의 방향","화면 왼쪽 위","옷의 표면을 비스듬히 스칩니다."),("밝은 소매 : 그늘진 어깨","36 : 25","")],
 [("결","꼬임 무늬가 소매를 따라 흐릅니다.","Texture: cable-knit pattern runs along the length of each sleeve and bends with the elbow."),("빛","왼쪽 창에서 비스듬히 옵니다.","Light: raking light from a window at the upper left, so every knit ridge casts a tiny shadow."),("자세","두 팔을 가슴 앞에서 겹칩니다.","Pose: arms folded in front of the body, head turned toward the viewer's left.")],
 ("팔이 겹친 곳의 짜임이 흐려 어느 팔이 위인지 헷갈립니다.","A clear dark shadow separates the upper forearm from the lower one."),
 "시아로 옮기기",SIA+", wearing a light gray cable-knit cardigan over a white shirt and a long black skirt","sia_anime_base.png","밝은 회색 옷에서도 짜임이 살아나는지 봅니다.","a quiet room with a tall window on the left and green plants.",UP),
it("gloss","m4_1a","미소 짓는 모아 — 반짝임은 정해진 자리에만 둔다","머리의 띠, 눈동자, 옷 한쪽에만 빛이 모입니다.",("04_texture.html","4부"),w6,
 [("밝은 쪽 카디건 : 어두운 쪽","60 : 44",""),("머리의 빛 띠","정수리와 눈썹 사이","머리 둥근 면을 따라 놓입니다."),("눈동자의 빛","눈마다 두 점","왼쪽 위와 오른쪽 아래입니다.")],
 [("머리","둥근 띠 모양으로 빛납니다.","Hair: one soft glossy band of highlight curves around the head between the crown and the eyebrows."),("눈","빛을 두 점씩 넣습니다.","Eyes: two highlights in each iris, a large one at the upper left and a small one at the lower right."),("피부","매끈하게 두고 모공은 넣지 않습니다.","Skin: smooth with soft shading, no pores, no fine wrinkles.")],
 ("머리의 빛 띠가 여러 갈래로 나뉘어 약하게 보입니다.","The highlight band on the hair is continuous and clearly brighter than the hair around it."),
 "하루로 옮기기",HARU+HOOD,"haru_anime_base.png","분홍색과 남색 머리에서 빛 띠가 끊기지 않고 이어지는지 봅니다.","a sunlit room with a window on the left.",UP),
]

for _i in ITEMS:
    if _i["id"] in ("spot","rim"): _i["art"]=ART.replace("bright directional sunlight or window light, ","")

# 결과
_F={'window': ('B', '검은 머리에서도 빛이 창 쪽에서 천천히 줄어드는 모습이 보입니다. B는 빛을 받은 소매가 56, 그늘진 소매가 35로 요청한 3분의 1쯤 어두워졌습니다. A는 55와 22로 절반 아래까지 어두워져 부드러운 창빛보다 세게 느껴집니다.'), 'spot': ('=', '두 그림 모두 빛과 그늘이 몸 한가운데에서 갈라지고, 벽의 밝은 곳과 어두운 곳은 76과 5로 원래 그림보다 차이가 더 큽니다. 얼굴의 그늘도 옷만큼 짙어졌고, 그늘 쪽 눈도 보입니다.'), 'floor': ('=', '검은 구두에서도 발밑의 짙은 그늘이 구별됩니다. 바닥의 밝은 곳은 91, 발밑의 가장 어두운 곳은 9입니다. 적지 않은 이젤과 화구가 나온 것은 작화선생이라는 이름 때문으로 보입니다.'), 'rim': ('=', '머리부터 옷자락까지 양쪽에 얇은 빛이 이어졌습니다. 가장자리는 80~94, 옷 안쪽은 8~10입니다. 분홍 머리처럼 밝은 색에서는 머리보다 짙은 외투에서 가장자리 빛의 효과가 더 큽니다.'), 'knit': ('=', '밝은 회색 옷에서도 꼬임 무늬가 소매를 따라 흐르고, 겹친 두 팔 사이에 짙은 그늘이 생겨 위아래가 구별됩니다. A는 꼬임이 더 굵고, B는 가늘고 고릅니다.'), 'gloss': ('=', '머리의 빛 띠가 두 그림 모두 둥근 면을 따라 놓였습니다. 하지만 하나로 이어지지는 않고 여러 갈래로 나뉘었습니다. 문장과 구조도 모두 이 점은 바꾸지 못했습니다.')}
for _i in ITEMS: _i["res"]=_F[_i["id"]]
META["found"]=['여섯 가지 빛을 견주어 보니', '빛은 문장만으로도 잘 나왔습니다. 여섯 장 가운데 다섯 장에서 A와 B의 차이가 작았습니다. 부드러운 창빛의 세기만 구조도를 넣은 쪽이 요청에 가까웠습니다. 빛의 방향, 세기, 가장자리 빛은 이름이 분명한 말이라 AI가 잘 알아듣습니다.', '구조도에 그린 빛의 모양이 그대로 나오지는 않았습니다. 바닥에 떨어진 빛의 자리도 창문의 모양에 맞춰 바뀌었습니다. 빛의 지도는 AI에게 주는 틀보다 사람이 빛을 이해하는 도구로 쓰임이 큽니다.', '인물의 이름과 직업도 그림에 영향을 줍니다. 작화선생이라고 적자 화실이 되었습니다. 배경을 비우려면 물건이 없다고 적어야 합니다.', '한 문장에 한 번씩만 만들어 본 결과입니다. 다시 만들면 달라질 수 있습니다.']
