# -*- coding: utf-8 -*-
"""제미나이(Nano Banana) 이미지 작업 실행기 — 회원님 컴퓨터에서 실행합니다.
준비:  conda activate gemini   (없으면: conda create -n gemini python=3.11 -y && conda activate gemini)
       pip install -U google-genai pillow
       set GEMINI_API_KEY=키값        (PowerShell: $env:GEMINI_API_KEY="키값")
실행:  python gemini_images.py --dry-run        # 목록만 확인
       python gemini_images.py --limit 2        # 두 장만 시험
       python gemini_images.py                  # 전체 (이미 만든 그림은 건너뜀)
       python gemini_images.py --only g01,g02   # 몇 장만 다시
결과:  out/<key>.png, log.csv"""
import argparse, csv, json, os, sys, time
from io import BytesIO
HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = "gemini-3-pro-image"  # Nano Banana Pro — 모든 그림을 이 모델로 만든다(다른 모델로 자동 전환하지 않음)

def load_jobs(path):
    jobs = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    done, order, keys = set(), [], {j["key"]: j for j in jobs}
    def visit(j):
        if j["key"] in done: return
        for r in j.get("refs", []):
            if r.startswith("out:") and r[4:] in keys: visit(keys[r[4:]])
        done.add(j["key"]); order.append(j)
    for j in jobs: visit(j)
    return order

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", default=os.path.join(HERE, "jobs.jsonl"))
    ap.add_argument("--out", default=os.path.join(HERE, "out"))
    ap.add_argument("--model", default=None, help="모델 이름(기본: " + MODEL + ")")
    ap.add_argument("--limit", type=int, default=0); ap.add_argument("--only", default="")
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--sleep", type=float, default=2.0)
    a = ap.parse_args()
    jobs = load_jobs(a.jobs)
    if a.only: want = set(a.only.split(",")); jobs = [j for j in jobs if j["key"] in want]
    os.makedirs(a.out, exist_ok=True)
    todo = [j for j in jobs if not os.path.exists(os.path.join(a.out, j["key"] + ".png"))]
    if a.limit: todo = todo[:a.limit]
    print(f"전체 {len(jobs)}장 · 만들 것 {len(todo)}장")
    if a.dry_run:
        for j in todo: print(" ", j["key"], j.get("aspect", ""), "참고:", ", ".join(j.get("refs", [])) or "없음")
        return
    if not os.environ.get("GEMINI_API_KEY"): sys.exit("GEMINI_API_KEY 환경 변수가 없습니다.")
    from google import genai
    from google.genai import types
    from PIL import Image
    client = genai.Client()
    models = [a.model or MODEL]
    log = open(os.path.join(a.out, "log.csv"), "a", newline="", encoding="utf-8-sig"); w = csv.writer(log)
    for n, j in enumerate(todo, 1):
        parts = []
        for r in j.get("refs", []):
            p = os.path.join(a.out, r[4:] + ".png") if r.startswith("out:") else os.path.join(HERE, r)
            if os.path.exists(p): parts.append(Image.open(p))
            else: print("  참고 그림 없음:", r)
        parts.append(j["prompt"])
        cfg = types.GenerateContentConfig(response_modalities=["IMAGE"], image_config=types.ImageConfig(aspect_ratio=j.get("aspect", "2:3")))
        ok = False
        while models and not ok:
            m = models[0]
            try:
                resp = client.models.generate_content(model=m, contents=parts, config=cfg)
                for part in (resp.parts or []):
                    if part.inline_data is not None:
                        Image.open(BytesIO(part.inline_data.data)).save(os.path.join(a.out, j["key"] + ".png")); ok = True; break
                if not ok:
                    why = getattr(resp.candidates[0], "finish_reason", "") if resp.candidates else getattr(resp, "prompt_feedback", "")
                    print(f"[{n}/{len(todo)}] {j['key']} 그림 없음 ({why}) — 건너뜀"); w.writerow([j["key"], m, "no_image", str(why)]); break
            except Exception as e:
                msg = str(e)
                if "not found" in msg.lower() or "404" in msg or "not supported" in msg.lower():
                    print("  모델을 쓸 수 없습니다:", m, "— 최신 이름을 확인해 --model 로 넣어 주세요."); models.pop(0); continue
                print(f"[{n}/{len(todo)}] {j['key']} 오류: {msg[:200]}"); w.writerow([j["key"], m, "error", msg[:200]]); break
        if ok: print(f"[{n}/{len(todo)}] {j['key']} 완료 ({models[0]})"); w.writerow([j["key"], models[0], "ok", ""])
        log.flush(); time.sleep(a.sleep)
    if not models: print("멈췄습니다. 모델 이름을 확인해 주세요.")

if __name__ == "__main__":
    main()
