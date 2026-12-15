# 구조 먼저 그리기 연구실 16 · 실사에 가까운 애니 특강

**얼굴은 애니, 빛과 질감은 사진 쪽으로.** 같은 공을 픽셀·셀 애니·실사에 가까운 애니로 그려 놓고, 빛·윤곽·질감이 어떻게 다른지 실험합니다. 셀에서 디지털 채색과 생성 AI까지의 흐름, 그리고 사진으로 넘어가지 않는 프롬프트(화풍·배경·빛·질감 낱말과 사진 막기 줄)까지 다룹니다.

- 사이트: https://adminmrobo.github.io/drawing_lab_16/
- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)
- 캐릭터 디자인 지도: https://ahnboat.xyz/#/lab-server/rack03/character-design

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

## 빌드와 점검

```
python3 build/build.py            # 페이지 + assets/panels.js
python3 build/check_numbers.py    # 본문 숫자 검산
python3 build/make_og.py          # 공유 미리보기
python3 build/make_requests.py    # 제미나이 작업 꾸러미(jobs.jsonl + zip)
python3 build/check_pages.py      # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
```

캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)
