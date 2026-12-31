**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 구조 먼저 그리기 연구실 16 · 실사에 가까운 애니 특강

**얼굴은 애니, 빛과 질감은 사진 쪽으로.** 같은 공을 픽셀·셀 애니·실사에 가까운 애니로 그려 놓고, 빛·윤곽·질감이 어떻게 다른지 실험합니다. 셀에서 디지털 채색과 생성 AI까지의 흐름, 그리고 사진으로 넘어가지 않는 프롬프트(화풍·배경·빛·질감 낱말과 사진 막기 줄)까지 다룹니다.

- 사이트: https://adminmrobo.github.io/drawing_lab_16/
- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 캐릭터 디자인 지도: https://ahnboat.xyz/#/lab-server/rack03/character-design

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_16/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_16/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_16/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_16/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_16/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_16/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_16/index.vi.html) |
<!-- /i18n:langtable -->

## 구성

| 부 | 파일 | 모델 | 단계 |
|---|---|---|---|
| 목차 | `index.html` | 전원 | 네 화풍 한눈에(실험) · 차이 표 · 편 목록 · 전체 흐름 |
| 1부 흐름 | `01_history.html` | 하루 | 셀의 제약 · 디지털 효과 다섯 · 잡음 걷기 · 셀과 사진 사이의 자리 |
| 2부 빛 | `02_light.html` | 하루 | 그림자 단계 · 반사광과 접촉 그림자 · 경계 번짐 · 광원 크기 |
| 3부 윤곽 | `03_contour.html` | 시아 | 가는 색선 · 배경 흐림 · 가장자리 빛 · 픽셀 계단 |
| 4부 질감 | `04_texture.html` | 모아 | 매끈한 광택 피부 · 니트 짜임 · 머리카락 가닥 · 거칠기 |
| 5부 프롬프트 | `05_prompt.html` | 셋 모두 | 화풍 낱말 · 배경 낱말 · 빛과 질감 낱말 · 사진 막기 줄 |
| 6부 실사풍 애니 갤러리 | `06_gallery.html` | 셋 모두 | 받은 그림 53장의 자세·구도로 그린 실사풍 애니 53장 |

부마다 실험 4개, 프롬프트로 직접 만들어 보기 2개(A·B), 평가단 채점, 정리, 지식 색인과 온톨로지·서지 꾸러미가 있습니다.

## 그림 기준

- 표지 6장: 16비트 RPG 픽셀풍. 본문 그림: **실사에 가까운 애니**(애니 얼굴·가는 색선 + 그러데이션·광택·머리 가닥·배경 흐림). 사진이 아니며, 요청문마다 사진 막기 줄을 붙입니다.
- 작업 목록 `build/gemini/jobs.jsonl`(79장: 표지 6 · 직접 만들기 20 · 갤러리 53), 실행기 `build/gemini/gemini_images.py`(제미나이). 직접 만들기 B는 같은 번호 A 그림을 첫 참고로 붙여 한 가지만 바꿉니다.
- 갤러리의 받은 그림(`build/gemini/src/`)은 다른 사람의 작품이라 저장소에 올리지 않습니다(.gitignore). 그림은 `assets/img/{키}.webp`로 넣으면 빌드 때 자리에 들어갑니다.

## 출처

셀에서 디지털 채색으로의 전환 보도(Anime News Network 2013, AWN), 불쾌한 골짜기(Mori 1970), 피부 속 빛 모형(Jensen 외 2001), 확산 모델(Ho 외 2020; Rombach 외 2022), NovelAI(2022), Midjourney 5판 보도(2023). 실험 그림과 수식의 숫자는 모두 설명용 예시값입니다.

- 인형으로 직접 돌려 보기: 1부 끝에 그 부의 자세나 표정을 한 일곱 인형을 두고 [캐릭터 엔진](https://adminmrobo.github.io/drawing_lab_engine_part01/)의 같은 장면으로 연결합니다(한국어판과 여섯 외국어판). 자료 `build/dolls.json`, 그림 `assets/dolls/`, 넣는 코드 `build/add_dolls.py`

## 빌드와 점검

```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자 검산
python3 build/make_og.py          # 공유 미리보기
python3 build/make_requests.py    # 제미나이 작업 꾸러미(jobs.jsonl + zip)
python3 build/check_pages.py      # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
```

캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="en"></a>

# Structure-first drawing lab 16 · Anime close to realism special lecture

**The face is anime; light and texture lean toward photo.** The same sphere is drawn as pixel art, cel anime and near-realistic anime to test how light, outline and texture differ. It covers the flow from cel to digital coloring and generative AI, and prompts that do not slip into photos (style, background, light and texture words plus a no-photo line).

- Site: https://adminmrobo.github.io/drawing_lab_16/index.en.html
- Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Character design map: https://ahnboat.xyz/#/lab-server/rack03/character-design

## Language

This series is available in the Korean original and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. The chosen language is remembered in the browser.
- Auto switch: when you first open a Korean page and your browser language is supported, it switches to that language's edition. If you open a translated-edition address, it opens as is.
- Add `?lang=en` (or another code) to the end of the address to open that language directly.
- Translated file names have the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/drawing_lab_16/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/drawing_lab_16/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/drawing_lab_16/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/drawing_lab_16/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/drawing_lab_16/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/drawing_lab_16/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/drawing_lab_16/index.vi.html) |
<!-- /i18n:langtable -->

## Contents

| Part | Files | Model | Steps |
|---|---|---|---|
| Contents | `index.html` | Power | Four styles at a glance (experiment) · difference table · list of parts · overview |
| Part 1 Flow | `01_history.html` | Haru | Cel constraints · five digital effects · removing noise · the place between cel and photo |
| Part 2 Light | `02_light.html` | Haru | Shadow steps · bounce light and contact shadows · edge bloom · light-source size |
| Part 3 Outline | `03_contour.html` | Sia | Thin colored lines · background blur · edge light · pixel stairs |
| Part 4 Texture | `04_texture.html` | Moa | Smooth glossy skin · knit weave · hair strands · roughness |
| Part 5 Prompts | `05_prompt.html` | All three | Style words · background words · light and texture words · no-photo line |
| Part 6 Near-realistic anime gallery | `06_gallery.html` | All three | 53 near-realistic anime pictures drawn in the poses and compositions of 53 received pictures |

Each part has 4 experiments, 2 hands-on prompt exercises (A and B), a jury score, a summary, a knowledge index and an ontology and bibliography package.

## Picture standard

- Cover: 6 pictures in 16-bit RPG pixel style. Body pictures: **near-realistic anime** (anime face and thin colored lines, plus gradients, gloss, hair strands and background blur). Not photographs; each request includes a no-photo line.
- Job list `build/gemini/jobs.jsonl` (79 pictures: 6 cover · 20 hands-on · 53 gallery), runner `build/gemini/gemini_images.py` (Gemini). In hands-on B, the A picture with the same number is attached as the first reference, and only one thing changes.
- The received pictures for the gallery (`build/gemini/src/`) are other people's work and are not uploaded to the repository (.gitignore). Place pictures as `assets/img/{key}.webp` and they fill their slots at build time.

## Sources

Transition reporting from cel to digital coloring (Anime News Network 2013, AWN), the uncanny valley (Mori 1970), a subsurface light model of skin (Jensen et al. 2001), diffusion models (Ho et al. 2020; Rombach et al. 2022), NovelAI (2022), reporting on Midjourney version 5 (2023). All numbers in the experiment pictures and formulas are illustrative example values.

## Build and checks

```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자 검산
python3 build/make_og.py          # 공유 미리보기
python3 build/make_requests.py    # 제미나이 작업 꾸러미(jobs.jsonl + zip)
python3 build/check_pages.py      # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
```

Character names, settings and pictures may not be used without permission from the copyright holder, Ahn Sangsun. Character images: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="zh"></a>

# 先画结构研究室16 · 接近真人的动画特训

**脸是动画，光与质感偏向照片。**把同一个球体用像素·赛璐璐·接近真人动画画出来，实验光、轮廓、质感的差异。涵盖从赛璐璐到数字上色和生成式AI的脉络，以及不滑向照片的提示词（画风·背景·光·质感词与防照片句）。

- 站点：https://adminmrobo.github.io/drawing_lab_16/index.zh.html
- 文 · 安尚善（(株)M-Robo 代表） · [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 角色设计地图：https://ahnboat.xyz/#/lab-server/rack03/character-design

## 语言

本系列有韩语原版与6个外语版本可供阅读。

- 选择方法：点击页面最上方菜单的🌐语言选择框，或右下角的🌐横幅选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为支持的语言，会切换到该语言版本。通过翻译版地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html` 格式。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_16/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_16/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_16/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_16/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_16/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_16/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_16/index.vi.html) |
<!-- /i18n:langtable -->

## 构成

| 部 | 文件 | 模型 | 步骤 |
|---|---|---|---|
| 目录 | `index.html` | 出场 | 四种画风一览（实验） · 差异表 · 部分列表 · 整体脉络 |
| 第1部 脉络 | `01_history.html` | 小春 | 赛璐璐的限制 · 数字效果五种 · 去除噪点 · 赛璐璐与照片之间的位置 |
| 第2部 光 | `02_light.html` | 小春 | 阴影分级 · 反光与接触阴影 · 边界扩散 · 光源大小 |
| 第3部 轮廓 | `03_contour.html` | 西娅 | 细彩线 · 背景模糊 · 边缘光 · 像素阶梯 |
| 第4部 质感 | `04_texture.html` | 茉雅 | 光滑光泽皮肤 · 针织编织 · 发丝 · 粗糙感 |
| 第5部 提示词 | `05_prompt.html` | 全员 | 画风词 · 背景词 · 光与质感词 · 防照片句 |
| 第6部 接近真人动画画廊 | `06_gallery.html` | 全员 | 按收到的画作53张的姿势·构图绘制的接近真人动画53张 |

每部有实验4个、用提示词亲手制作2个（A·B）、评审团评分、整理、知识索引与本体·文献包。

## 画风基准

- 封面6张：16位RPG像素风。正文图：**接近真人的动画**（动画脸·细彩线 + 渐变·光泽·发丝·背景模糊）。不是照片，每条请求文本都附加防照片句。
- 任务列表 `build/gemini/jobs.jsonl`（79张：封面6 · 亲手制作20 · 画廊53），执行器 `build/gemini/gemini_images.py`（Gemini）。亲手制作B在第一参考中附上同编号的A画作，只改一处。
- 画廊中收到的画作（`build/gemini/src/`）是他人作品，不上传到仓库（.gitignore）。图片放入 `assets/img/{键}.webp` 后，构建时会嵌入对应位置。

## 出处

赛璐璐到数字上色的转换报道（Anime News Network 2013，AWN）、恐怖谷（Mori 1970）、皮肤内光照模型（Jensen等 2001）、扩散模型（Ho等 2020；Rombach等 2022）、NovelAI（2022）、Midjourney第5版报道（2023）。实验图与公式中的数字都是用于说明的示例值。

## 构建与检查

```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자 검산
python3 build/make_og.py          # 공유 미리보기
python3 build/make_requests.py    # 제미나이 작업 꾸러미(jobs.jsonl + zip)
python3 build/check_pages.py      # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
```

角色名称·设定·画作未经版权所有人安尚善许可不得使用。角色画：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="ja"></a>

# 構造から描く 研究室16 · 実写に近いアニメ特別講座

**顔はアニメ、光と質感は写真の側へ。** 同じ球をピクセル・セルアニメ・実写に近いアニメで描き、光・輪郭・質感がどう違うかを実験します。セルからデジタル彩色と生成AIまでの流れ、そして写真に越えないプロンプト（画風・背景・光・質感の語と写真を防ぐ行）まで扱います。

- サイト：https://adminmrobo.github.io/drawing_lab_16/index.ja.html
- 文 · 安尚善（(株)M-Robo 代表） · [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- キャラクターデザインの地図：https://ahnboat.xyz/#/lab-server/rack03/character-design

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方：画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_16/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_16/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_16/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_16/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_16/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_16/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_16/index.vi.html) |
<!-- /i18n:langtable -->

## 構成

| 部 | ファイル | モデル | 段階 |
|---|---|---|---|
| 目次 | `index.html` | 電源 | 四つの画風を一目で（実験）· 違いの表 · 部の一覧 · 全体の流れ |
| 1部 流れ | `01_history.html` | ハル | セルの制約 · デジタル効果五つ · ノイズ除去 · セルと写真の間の場所 |
| 2部 光 | `02_light.html` | ハル | 影の段階 · 反射光と接触影 · 境界のにじみ · 光源の大きさ |
| 3部 輪郭 | `03_contour.html` | シア | 細い色線 · 背景のぼかし · 縁の光 · ピクセルの階段 |
| 4部 質感 | `04_texture.html` | モア | 滑らかな艶の肌 · 編み目 · 髪の筋 · 粗さ |
| 5部 プロンプト | `05_prompt.html` | 全員 | 画風の語 · 背景の語 · 光と質感の語 · 写真を防ぐ行 |
| 6部 実写風アニメ ギャラリー | `06_gallery.html` | 全員 | 受け取った絵53枚の姿勢・構図で描いた実写風アニメ53枚 |

各部には実験4つ、プロンプトで自分で作ってみる2つ（A・B）、評価団の採点、整理、知識索引とオントロジー・書誌パッケージがあります。

## 絵の基準

- 表紙6枚：16ビットRPGのピクセル風。本文の絵：**実写に近いアニメ**（アニメの顔・細い色線＋グラデーション・艶・髪の筋・背景のぼかし）。写真ではなく、依頼文ごとに写真を防ぐ行を付けます。
- 作業リスト `build/gemini/jobs.jsonl`（79枚：表紙6 · 自分で作る20 · ギャラリー53）、実行器 `build/gemini/gemini_images.py`（Gemini）。自分で作るBは同じ番号のA画像を最初の参考に貼り、一つだけ変えます。
- ギャラリーの受け取った絵（`build/gemini/src/`）は他人の作品なのでリポジトリにはあげません（.gitignore）。絵は `assets/img/{キー}.webp` として入れると、ビルド時に場所へ入ります。

## 出典

セルからデジタル彩色への移行の報道（Anime News Network 2013、AWN）、不気味の谷（Mori 1970）、肌の中の光のモデル（Jensen 他 2001）、拡散モデル（Ho 他 2020；Rombach 他 2022）、NovelAI（2022）、Midjourney 5版の報道（2023）。実験の絵と数式の数字はすべて説明用の例示値です。

## ビルドと点検

```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자 검산
python3 build/make_og.py          # 공유 미리보기
python3 build/make_requests.py    # 제미나이 작업 꾸러미(jobs.jsonl + zip)
python3 build/check_pages.py      # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
```

キャラクターの名前・設定・絵は著作権者の安尚善の許可なく使用できません。キャラクターの絵：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="uz"></a>

# Avval tuzilmani chizish laboratoriyasi 16 · realizmga yaqin anime maxsus kursi

**Yuz anime, yorugʻlik va tekstura fotosurat tomonga.** Bir xil sharni piksel, selli anime va fotorealistikka yaqin animeda chizib, yorugʻlik, kontur va tekstura qanday farq qilishini sinaymiz. Selldan raqamli boʻyoqqa va generativ AIgacha boʻlgan yoʻl, shuningdek fotosuratga oʻtmaydigan prompt (uslub, fon, yorugʻlik va tekstura soʻzlari hamda fotosurat tiyish qatori) bayon etiladi.

- Sayt: https://adminmrobo.github.io/drawing_lab_16/index.uz.html
- Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Qahramon dizayni xaritasi: https://ahnboat.xyz/#/lab-server/rack03/character-design

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjimada koʻrish mumkin.

- Tanlash usuli: sahifaning eng yuqori menyusidagi 🌐 til tanlash katagi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili bilan kirilsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_16/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_16/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_16/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_16/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_16/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_16/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/drawing_lab_16/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzilishi

| Qism | Fayllar | Model | Bosqich |
|---|---|---|---|
| Mundarija | `index.html` | Qahramon | Toʻrt uslub bir qarashda (tajriba) · Farqlar jadvali · Qismlar roʻyxati · Umumiy yoʻl |
| 1-qism Yoʻl | `01_history.html` | Haru | Selldagi cheklovlar · raqamli effektlar beshtasi · shovqindan tortib olish · sell va fotosurat orasidagi oraliq |
| 2-qism Yorugʻlik | `02_light.html` | Haru | Soya bosqichlari · aks yorugʻlik va kontakt soya · chegara tarqalishi · nur manbai kattaligi |
| 3-qism Kontur | `03_contour.html` | Sia | Ingichka rangli chiziq · fon xiralashishi · chekka yorugʻligi · piksel pogʻonalari |
| 4-qism Tekstura | `04_texture.html` | Moa | Silliq yaltiroq teri · trikotaj toʻqimasi · soch tolasi · gʻadir-budurlik |
| 5-qism Prompt | `05_prompt.html` | Uchalasi | Uslub soʻzlari · fon soʻzlari · yorugʻlik va tekstura soʻzlari · fotosurat tiyish qatori |
| 6-qism Fotorealistik anime galereyasi | `06_gallery.html` | Uchalasi | Olingan 53 rasm pozasi va kompozitsiyasida chizilgan fotorealistik anime 53 rasm |

Har bir qismda 4 ta tajriba, prompt bilan 2 ta oʻzingiz yaratib koʻradigan mashq (A·B), ekspertlar baholashi, xulosa, bilimlar indeksi va ontologiya va bibliografiya toʻplami bor.

## Rasm mezoni

- Muqova 6 ta rasm: 16-bitli RPG piksel uslubi. Asosiy rasmlar: **fotorealistikka yaqin anime** (anime yuz, ingichka rangli chiziq + gradyanlar, yaltiroqlik, soch tolalari, fon xiralashishi). Fotosurat emas, har bir soʻrovda fotosurat tiyish qatori qoʻshiladi.
- Ish roʻyxati `build/gemini/jobs.jsonl` (79 rasm: muqova 6 · oʻzingiz yaratish 20 · galereya 53), ishga tushiruvchi `build/gemini/gemini_images.py` (Gemini). Oʻzingiz yaratish B bir xil raqamli A rasmini birinchi havola qilib qoʻshadi va bitta narsani oʻzgartiradi.
- Galereyadagi olingan rasmlar (`build/gemini/src/`) boshqa odamning asari boʻlgani uchun omborga yuklanmaydi (.gitignore). Rasmlar `assets/img/{kalit}.webp` sifatida qoʻyilsa, yigishda oʻz oʻrniga joylashadi.

## Manba

Selldan raqamli boʻyoqqa oʻtish xabari (Anime News Network 2013, AWN), noxush vodiy (Mori 1970), teri ostidagi yorugʻlik modeli (Jensen va boshq. 2001), diffuziya modellari (Ho va boshq. 2020; Rombach va boshq. 2022), NovelAI (2022), Midjourney 5 xabari (2023). Tajriba rasmlari va formulalardagi raqamlar hammasi tushuntirish uchun namunaviy qiymatlar.

## Yigish va tekshirish

```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자 검산
python3 build/make_og.py          # 공유 미리보기
python3 build/make_requests.py    # 제미나이 작업 꾸러미(jobs.jsonl + zip)
python3 build/check_pages.py      # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
```

Qahramon ismlari, sozlamalari va rasmlari mualliflik huquqi egasi Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas. Qahramon rasmlari: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="ru"></a>

# Студия «Структура прежде всего», 16 · Особый курс аниме, близкого к реализму

**Лицо — аниме, свет и фактура — ближе к фото.** Один и тот же шар рисуется в пиксель-арте, целлулоидном аниме и полуреалистичном аниме, и разбирается, чем они отличаются по свету, контуру и фактуре. Затем путь от целлулоида к цифровой раскраске и генеративному ИИ, и промпты, не скатывающиеся в фото (слова для стиля, фона, света и фактуры и строка «не фото»).

- Сайт: https://adminmrobo.github.io/drawing_lab_16/index.ru.html
- Текст · Ан Сансун (генеральный директор M-Robo) · [об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Карта дизайна персонажей: https://ahnboat.xyz/#/lab-server/rack03/character-design

## Языки

Этот цикл доступен на корейском оригинале и в 6 переводах.

- Как выбрать: в верхнем меню в выпадающем списке 🌐 языка или в нижнем правом баннере 🌐. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, открывается перевод на этом языке. Если вы зашли по адресу перевода, он открывается как есть.
- Добавьте в конец адреса `?lang=en` (или другой код), чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_16/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_16/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_16/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_16/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_16/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_16/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_16/index.vi.html) |
<!-- /i18n:langtable -->

## Структура

| Часть | Файлы | Модель | Шаги |
|---|---|---|---|
| Содержание | `index.html` | Состав | Четыре манеры одним взглядом (эксперимент) · таблица различий · список частей · общая схема |
| Часть 1 Путь | `01_history.html` | Хару | Ограничения целлулоида · пять цифровых эффектов · снятие шума · место между целлулоидом и фото |
| Часть 2 Свет | `02_light.html` | Хару | Ступени тени · отражённый свет и контактная тень · размытие границы · размер источника света |
| Часть 3 Контур | `03_contour.html` | Сия | Тонкие цветные линии · размытие фона · свет на краю · пиксельные ступени |
| Часть 4 Фактура | `04_texture.html` | Моа | Гладкая блестящая кожа · вязка трикотажа · пряди волос · шероховатость |
| Часть 5 Промпт | `05_prompt.html` | Все вместе | Слова стиля · слова фона · слова света и фактуры · строка «не фото» |
| Часть 6 Галерея полуреалистичного аниме | `06_gallery.html` | Все вместе | 53 картинки полуреалистичного аниме по позам и композиции полученных 53 картинок |

В каждой части есть 4 эксперимента, 2 задания «сделайте сами по промпту» (A и B), оценки жюри, итоги, индекс знаний и пакет онтологии и библиографии.

## Стиль картинок

- Картинки обложки: 16-битный RPG-пиксель. Картинки основного текста: **полуреалистичное аниме** (лицо аниме + тонкие цветные линии + градиенты, блеск, пряди волос, размытие фона). Не фото; к каждому запросу прикреплена строка «не фото».
- Список заданий `build/gemini/jobs.jsonl` (79 картинок: 6 обложка · 20 сделайте сами · 53 галерея), исполнитель `build/gemini/gemini_images.py` (Gemini). В заданиях B картинка A с тем же номером прикладывается первой как опора, меняется только одно.
- Полученные для галереи картинки (`build/gemini/src/`) — работы других людей, поэтому в репозиторий не выкладываются (.gitignore). Картинки кладутся в `assets/img/{ключ}.webp`, и при сборке попадают на место.

## Источник

Переход от целлулоида к цифровой раскраске (Anime News Network 2013, AWN), долина жуткого (Мори 1970), модель подповерхностного света кожи (Йенсен и др. 2001), диффузионные модели (Хо и др. 2020; Ромбах и др. 2022), NovelAI (2022), сообщение о Midjourney v5 (2023). Числа на экспериментальных картинках и в формулах — примерные значения для пояснения.

## Сборка и проверка

```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자 검산
python3 build/make_og.py          # 공유 미리보기
python3 build/make_requests.py    # 제미나이 작업 꾸러미(jobs.jsonl + zip)
python3 build/check_pages.py      # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
```

Имена персонажей, настройки и картинки не могут использоваться без разрешения правообладателя Ан Сансуна. Картинки персонажей: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="vi"></a>

# Vẽ cấu trúc trước · Phòng thí nghiệm 16 · Đặc biệt anime gần chân thực

**Khuôn mặt là anime, ánh sáng và chất liệu hướng về ảnh.** Vẽ cùng một quả cầu theo pixel, cel anime và anime gần chân thực, rồi thử nghiệm sự khác biệt về ánh sáng, đường viền và chất liệu. Bao gồm dòng chảy từ cel đến tô màu kỹ thuật số và AI tạo sinh, cùng prompt không chuyển thành ảnh (từ khóa phong cách, nền, ánh sáng, chất liệu và dòng chặn ảnh).

- Trang web: https://adminmrobo.github.io/drawing_lab_16/index.vi.html
- Viết bởi Ahn Sangsun (Giám đốc M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- Bản đồ thiết kế nhân vật: https://ahnboat.xyz/#/lab-server/rack03/character-design

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc ở biểu ngữ 🌐 góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_16/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_16/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_16/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_16/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_16/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_16/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_16/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc

| Phần | Tệp | Mô hình | Bước |
|---|---|---|---|
| Mục lục | `index.html` | Lượt xem | Bốn phong cách nhìn một lần (thí nghiệm) · bảng khác biệt · danh sách phần · toàn cảnh |
| Phần 1 Dòng chảy | `01_history.html` | Haru | Giới hạn của cel · năm hiệu ứng kỹ thuật số · gỡ nhiễu · vị trí giữa cel và ảnh |
| Phần 2 Ánh sáng | `02_light.html` | Haru | Các bậc bóng · ánh phản chiếu và bóng tiếp xúc · loang mép · kích thước nguồn sáng |
| Phần 3 Đường viền | `03_contour.html` | Sia | Nét màu mảnh · nền mờ · ánh sáng mép · bậc răng cưa pixel |
| Phần 4 Chất liệu | `04_texture.html` | Moa | Da mịn bóng · đan áo len · sợi tóc · độ thô ráp |
| Phần 5 Prompt | `05_prompt.html` | Tất cả | Từ khóa phong cách · từ khóa nền · từ khóa ánh sáng và chất liệu · dòng chặn ảnh |
| Phần 6 Thư viện anime gần chân thực | `06_gallery.html` | Tất cả | 53 bức anime gần thực vẽ theo dáng và bố cục của 53 bức tranh đã nhận |

Mỗi phần có 4 thí nghiệm, 2 bài tự tạo bằng prompt (A·B), chấm điểm của hội đồng đánh giá, tổng kết, chỉ mục tri thức và gói bản thể học · thư mục.

## Tiêu chuẩn tranh

- Bìa 6 bức: pixel RPG 16 bit. Tranh trong bài: **anime gần chân thực** (khuôn mặt anime + nét màu mảnh + chuyển sắc, độ bóng, sợi tóc, làm mờ nền). Không phải ảnh, và mọi yêu cầu đều có dòng chặn ảnh.
- Danh sách việc `build/gemini/jobs.jsonl` (79 bức: bìa 6 · tự làm 20 · thư viện 53), bộ chạy `build/gemini/gemini_images.py` (Gemini). Bản tự làm B dán tranh A cùng số làm tham chiếu đầu tiên và chỉ đổi một thứ.
- Tranh đã nhận trong thư viện (`build/gemini/src/`) là tác phẩm của người khác nên không đưa lên kho (.gitignore). Đặt tranh vào `assets/img/{khóa}.webp` thì khi build sẽ vào đúng chỗ.

## Nguồn

Báo cáo chuyển đổi cel sang tô màu kỹ thuật số (Anime News Network 2013, AWN), thung lũng kỳ lạ (Mori 1970), mô hình ánh sáng dưới da (Jensen và cộng sự 2001), mô hình khuếch tán (Ho và cộng sự 2020; Rombach và cộng sự 2022), NovelAI (2022), báo cáo Midjourney phiên bản 5 (2023). Các số trong tranh thí nghiệm và công thức đều là giá trị ví dụ để giải thích.

## Build và kiểm tra

```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자 검산
python3 build/make_og.py          # 공유 미리보기
python3 build/make_requests.py    # 제미나이 작업 꾸러미(jobs.jsonl + zip)
python3 build/check_pages.py      # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
```

Tên, thiết lập và tranh của nhân vật không được dùng khi chưa có sự đồng ý của tác giả Ahn Sangsun. Tranh nhân vật: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)
