# 구조 먼저 그리기 연구실 16 · 실사 이미지 특강

**사진기·빛·재질로 그리는 그림.** 같은 공을 픽셀·애니·반실사·실사로 그려 놓고, 무엇이 사진처럼 보이게 하는지 빛·윤곽·질감으로 나눠 실험합니다. 실사풍이 언제 나왔고 왜 요즘 생성 AI에서 많이 쓰이는지, 그리고 실사 프롬프트를 쓰는 법(화풍·카메라·빛·질감 낱말과 피팅 모델 기준 줄)까지 다룹니다.

- 사이트: https://adminmrobo.github.io/drawing_lab_16/
- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 캐릭터 디자인 지도: https://ahnboat.xyz/#/lab-server/rack03/character-design

## 구성

| 부 | 파일 | 모델 | 단계 |
|---|---|---|---|
| 목차 | `index.html` | 전원 | 네 화풍 한눈에(실험) · 차이 표 · 편 목록 · 전체 흐름 |
| 1부 역사 | `01_history.html` | 하루 | 사진을 닮은 그림 · 피부 속 빛 · 잡음 걷기 · 왜 지금(비용) |
| 2부 빛 | `02_light.html` | 하루 | 그림자 단계 · 반사광과 접촉 그림자 · 피부 속 빛 · 광원 크기 |
| 3부 윤곽 | `03_contour.html` | 시아 | 밝기 대비 · f값과 흐림 · 가장자리 빛 · 픽셀 계단 |
| 4부 질감 | `04_texture.html` | 모아 | 피부 결 · 니트 짜임 · 머리카락 가닥 · 거칠기 |
| 5부 프롬프트 | `05_prompt.html` | 셋 모두 | 화풍 낱말 · 카메라 낱말 · 빛과 질감 낱말 · 피팅 모델 기준 줄 |
| 6부 실사 변환 갤러리 | `06_gallery.html` | 셋 모두 | 받은 그림 53장의 자세·구도로 찍은 실사 피팅 모델 사진 53장 |

부마다 실험 4개, 프롬프트로 직접 만들어 보기 2개(A·B), 평가단 채점, 정리, 지식 색인과 온톨로지·서지 꾸러미가 있습니다.

## 그림 기준

- 표지 6장: 16비트 RPG 픽셀풍.
- 실사 그림: 프로젝트의 **피팅 모델 기준** — 가상의 성인 피팅 모델이 연구실 캐릭터 차림을 하고 패션몰 상품 사진처럼 찍힌 모습. 공통 수위 기준(방송 수준까지 · 성인)을 따르며 실존 인물과 닮으면 다시 만듭니다.
- 모든 그림은 제미나이 **Nano Banana Pro(`gemini-3-pro-image`)** 로 만듭니다. 실행기 `build/gemini/gemini_images.py`, 작업 목록 `build/gemini/jobs.jsonl`(79장: 표지 6 · 직접 만들기 20 · 갤러리 53). `python3 build/make_requests.py`로 다시 만듭니다.
- 갤러리의 받은 그림(`build/gemini/src/`)은 다른 사람의 작품이라 저장소에 올리지 않습니다(.gitignore). 그림은 `assets/img/{키}.webp`로 넣으면 빌드 때 자리에 들어갑니다.

## 출처

포토리얼리즘(Meisel), 불쾌한 골짜기(Mori 1970), 렌더링 방정식(Kajiya 1986), 피부 속 빛 모형(Jensen 외 2001), GAN(Goodfellow 외 2014), StyleGAN(Karras 외 2019), 확산 모델(Ho 외 2020; Rombach 외 2022), Midjourney 5판 보도(2023), AI 패션 촬영 보도(2025). 실험 그림과 수식의 숫자는 모두 설명용 예시값입니다.

## 빌드와 점검

```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자 검산
python3 build/make_og.py          # 공유 미리보기
python3 build/make_requests.py    # 제미나이 작업 꾸러미(jobs.jsonl + zip)
python3 build/check_pages.py      # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
```

캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)
