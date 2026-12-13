#!/usr/bin/env python3
"""デバッグの動かし係（GitHub Actions・.github/workflows/debug-run.yml から動く）

Codex の作業場では画面を動かせない（playwright も chromium もなく、ネットは github.com だけ）ので、
【デバッグ】の issue が立ったら、ここでゲームを本物のブラウザで動かして、結果を枝 report/debug-<番号> に置く。
Codex（DEBUG.md）とゲームのチャットは、その結果を読んで「見つけたこと」をまとめる。直しはしない。

見るもの（issue の「見てほしいこと」で選ぶ・書いていなければ全部）
- 見た目：4つの画面の大きさで撮る・はみ出し・画面の外にかかる物・文字のあふれ・小さいボタン・ボタンにかぶる物
- 重さ：起動の時間・fps（3秒）・長い処理（50ms 以上）・DOM の数・JS のメモリ・読みこんだファイル・ファイルの大きさ
- 連打：押せる所を1秒に10回・2本の指・画面を隠して戻す・向きを変える → エラー・固まり・セーブの数字（マイナス・NaN など）・開きなおし
- どれでも：エラー（console・pageerror・読みこめないファイル）
issue の本文の「- 動かすコマンド：」に `python3 tools/…`・`node tools/…`・`npm test`・`npm run …` があれば、ゲームのフォルダで動かし、出力の終わりと新しくできた画像も置く。

使い方（手元でためす）：ISSUE_BODY_FILE=本文.md ISSUE=0 OUT=/tmp/out python3 scripts/debug_run.py
"""
import functools
import http.server
import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
ISSUE = int(os.environ.get("ISSUE", "0") or 0)
TOKEN = os.environ.get("GH_TOKEN", "")
API = "https://api.github.com/repos/juice0402/art-irai"
GAME = pathlib.Path(os.environ.get("GAME_DIR", "/tmp/game"))
PORT = 8123
VIEWS = [("phone", 390, 844), ("small", 360, 640), ("landscape", 844, 390), ("ipad", 820, 1180)]
ALLOWED_CMD = ("python3 tools/", "node tools/", "npm test", "npm run ")
MAX_ERR_SHOTS = 6


def gh(path, method="GET", data=None):
    req = urllib.request.Request(API + path, method=method, data=None if data is None else json.dumps(data).encode())
    req.add_header("Authorization", "Bearer " + TOKEN)
    req.add_header("Accept", "application/vnd.github+json")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or b"null")


def read_issue():
    if os.environ.get("ISSUE_BODY_FILE"):
        body = pathlib.Path(os.environ["ISSUE_BODY_FILE"]).read_text(encoding="utf-8")
        return os.environ.get("ISSUE_TITLE", "【デバッグ】ためし"), body
    j = gh(f"/issues/{ISSUE}")
    return j["title"], j.get("body") or ""


def parse(title, body):
    m = re.search(r"juice0402/([A-Za-z0-9._-]+)", body)
    if not m or m.group(1) in ("art-irai",):
        raise SystemExit("本文の「ゲーム」にリポジトリ（juice0402/<名前>）が見つからない")
    repo = m.group(1)
    k = re.search(r"記号\s*([A-Za-z0-9_-]+)", body)
    b = re.search(r"(?:-b|枝)\s+([A-Za-z0-9._/-]+)", body)
    want_line = (re.search(r"^- 見てほしいこと：(.+)$", body, re.M) or [None, ""])[1]
    want = {w for w in ("見た目", "重さ", "連打") if w in want_line} or {"見た目", "重さ", "連打"}
    opens = []
    o = re.search(r"^- 開く所：(.+)$", body, re.M)
    if o:
        opens = [x for x in re.findall(r"[A-Za-z0-9_./-]+\.html(?:\?[A-Za-z0-9_=&%.-]*)?", o.group(1)) if "<" not in x][:4]
    cmds = []
    c = re.search(r"^- 動かすコマンド：(.+)$", body, re.M)
    if c:
        cmds = [x.strip() for x in re.findall(r"`([^`]+)`", c.group(1)) if x.strip().startswith(ALLOWED_CMD) and not re.search(r"[;&|<>$]", x)][:6]
    return {"repo": repo, "kigou": k.group(1) if k else repo, "branch": b.group(1) if b else None,
            "want": sorted(want), "opens": opens, "cmds": cmds}


def clone(info):
    if GAME.exists() and os.environ.get("KEEP_GAME"):
        return
    shutil.rmtree(GAME, ignore_errors=True)
    args = ["git", "clone", "-q", "--depth", "1"]
    if info["branch"]:
        args += ["-b", info["branch"]]
    subprocess.run(args + [f"https://github.com/juice0402/{info['repo']}.git", str(GAME)], check=True)


def find_entry(info):
    if info["opens"]:
        return info["opens"]
    if (GAME / "index.html").exists():
        return ["index.html"]
    for p in sorted(GAME.glob("**/index.html")):
        rel = p.relative_to(GAME).as_posix()
        if not re.search(r"(^|/)(node_modules|lab|dist|docs|\.git)/", rel) and rel.count("/") <= 3:
            return [rel]
    raise SystemExit("index.html が見つからない（本文に「- 開く所：」を書く）")


class Quiet(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".wasm": "application/wasm", ".mjs": "text/javascript", ".js": "text/javascript", ".webp": "image/webp"}

    def log_message(self, *a):
        pass


def serve():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Quiet, directory=str(GAME)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def file_stats():
    files = [p for p in GAME.rglob("*") if p.is_file() and ".git" not in p.parts and "node_modules" not in p.parts]
    big = sorted(files, key=lambda p: p.stat().st_size, reverse=True)[:5]
    idx = GAME / "index.html"
    b64 = 0
    if idx.exists():
        t = idx.read_text(encoding="utf-8", errors="ignore")
        b64 = t.count("data:image") + t.count("data:audio")
    return {"files": len(files), "total_kb": round(sum(p.stat().st_size for p in files) / 1024),
            "index_kb": round(idx.stat().st_size / 1024) if idx.exists() else None, "base64": b64,
            "biggest": [[p.relative_to(GAME).as_posix(), round(p.stat().st_size / 1024)] for p in big]}


INIT = """
window.__longtasks = [];
try { new PerformanceObserver(l => { for (const e of l.getEntries()) window.__longtasks.push(Math.round(e.duration)); }).observe({type: 'longtask', buffered: true}); } catch (e) {}
"""

LAYOUT = r"""() => {
  const W = innerWidth, H = innerHeight, out = [];
  const doc = document.documentElement;
  if (doc.scrollWidth > W + 1) out.push({kind: '横にはみ出し', detail: `ページの幅 ${doc.scrollWidth}px（画面 ${W}px）`});
  const nm = el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.classList.length ? '.' + [...el.classList].slice(0, 2).join('.') : '');
  const vis = el => { const cs = getComputedStyle(el); const r = el.getBoundingClientRect(); return cs.display !== 'none' && cs.visibility !== 'hidden' && +cs.opacity > 0.05 && r.width >= 1 && r.height >= 1; };
  for (const el of document.querySelectorAll('body *')) {
    if (!vis(el)) continue;
    const cs = getComputedStyle(el), r = el.getBoundingClientRect(), t = (el.innerText || '').replace(/\s+/g, ' ').trim();
    if (['fixed', 'absolute', 'sticky'].includes(cs.position) && (r.right > W + 2 || r.left < -2 || r.bottom > H + 2 || r.top < -2) && r.width < W * 1.5)
      out.push({kind: '画面の外にかかる', el: nm(el), rect: [r.left, r.top, r.right, r.bottom].map(Math.round), text: t.slice(0, 16)});
    if (t && el.children.length === 0 && el.scrollWidth > el.clientWidth + 2 && ['hidden', 'clip'].includes(cs.overflowX))
      out.push({kind: '文字のあふれ', el: nm(el), text: t.slice(0, 24)});
    if (el.matches('button,a[href],[role=button],input,select,[onclick]')) {
      if (r.width < 32 || r.height < 32) out.push({kind: '小さいボタン', el: nm(el), size: `${Math.round(r.width)}×${Math.round(r.height)}`, text: t.slice(0, 12)});
      const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      if (cx >= 0 && cy >= 0 && cx < W && cy < H) {
        const top = document.elementFromPoint(cx, cy);
        if (top && top !== el && !el.contains(top) && !top.contains(el)) {
          const tr = top.getBoundingClientRect();
          const big = tr.width * tr.height > W * H * 0.6;
          out.push({kind: big ? 'ボタンが画面いっぱいの物の下（前の画面に隠れている？）' : 'ボタンにかぶる物', el: nm(el), over: nm(top), text: t.slice(0, 12)});
        }
      }
    }
    if (out.length >= 60) break;
  }
  return out;
}"""

FPS = """() => new Promise(r => { let n = 0; const t0 = performance.now(); function f() { n++; if (performance.now() - t0 < 3000) requestAnimationFrame(f); else r(Math.round(n / ((performance.now() - t0) / 1000))); } requestAnimationFrame(f); setTimeout(() => r(Math.round(n / 3)), 3500); })"""

TARGETS = r"""() => {
  const W = innerWidth, H = innerHeight, out = [];
  const nm = el => (el.innerText || el.getAttribute('aria-label') || el.title || el.id || el.tagName).replace(/\s+/g, ' ').trim().slice(0, 14);
  for (const el of document.querySelectorAll('button,[role=button],[onclick],input[type=button],input[type=submit],a[href^="#"],summary,label[for]')) {
    const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    if (cs.display === 'none' || cs.visibility === 'hidden' || r.width < 4 || r.height < 4 || el.disabled) continue;
    const x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (x < 0 || y < 0 || x > W || y > H) continue;
    out.push({x, y, name: nm(el)});
  }
  for (const c of document.querySelectorAll('canvas')) {
    const r = c.getBoundingClientRect();
    if (r.width < 100 || r.height < 100) continue;
    for (const fx of [0.2, 0.5, 0.8]) for (const fy of [0.25, 0.5, 0.75]) out.push({x: r.left + r.width * fx, y: r.top + r.height * fy, name: `canvas ${Math.round(fx * 100)}%,${Math.round(fy * 100)}%`});
  }
  const seen = new Set();
  return out.filter(t => { const k = Math.round(t.x / 8) + ':' + Math.round(t.y / 8); if (seen.has(k)) return false; seen.add(k); return true; }).slice(0, 30);
}"""

STORE = """() => { const o = {}; try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); o[k] = localStorage.getItem(k); } } catch (e) {} return o; }"""

HIDE = """(h) => { try { Object.defineProperty(document, 'visibilityState', {value: h ? 'hidden' : 'visible', configurable: true}); Object.defineProperty(document, 'hidden', {value: h, configurable: true}); } catch (e) {}
  document.dispatchEvent(new Event('visibilitychange')); window.dispatchEvent(new Event(h ? 'pagehide' : 'pageshow')); window.dispatchEvent(new Event(h ? 'blur' : 'focus')); }"""


def flat_numbers(store):
    out = {}

    def walk(v, path):
        if isinstance(v, bool):
            return
        if isinstance(v, (int, float)):
            out[path] = v
        elif isinstance(v, dict):
            for k, x in list(v.items())[:400]:
                walk(x, f"{path}.{k}")
        elif isinstance(v, list):
            for i, x in enumerate(v[:200]):
                walk(x, f"{path}[{i}]")
        elif isinstance(v, str) and v in ("NaN", "Infinity", "-Infinity", "null", "undefined"):
            out[path] = v

    bad_json = []
    for k, s in store.items():
        try:
            walk(json.loads(s), k)
        except Exception:
            if s.strip().startswith(("{", "[")):
                bad_json.append(k)
            elif re.fullmatch(r"-?\d+(\.\d+)?", s.strip() or "x"):
                out[k] = float(s)
    return out, bad_json


def new_page(browser, w, h, errors, blocked=None):
    blocked = [] if blocked is None else blocked
    ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, is_mobile=w < 900, has_touch=True)
    ctx.add_init_script(INIT)
    page = ctx.new_page()

    def route(r):
        u = r.request.url
        if u.startswith(f"http://127.0.0.1:{PORT}/") or u.startswith("data:") or u.startswith("blob:"):
            return r.continue_()
        if len(blocked) < 20 and u[:120] not in blocked:
            blocked.append(u[:120])
        return r.abort()

    page.route("**/*", route)
    page.on("dialog", lambda d: d.dismiss())
    page.on("console", lambda m: m.type == "error" and not m.text.startswith("Failed to load resource: net::ERR_FAILED") and errors.append(("console", m.text[:300])))
    page.on("pageerror", lambda e: errors.append(("pageerror", str(e)[:300])))
    page.on("requestfailed", lambda q: q.url.startswith(f"http://127.0.0.1:{PORT}/") and not q.url.endswith("favicon.ico") and errors.append(("読みこめない", q.url.split(f":{PORT}/")[1][:120])))
    return ctx, page


def check_views(browser, url, outdir, tag, want, res):
    for name, w, h in VIEWS:
        errors, blocked = [], []
        ctx, page = new_page(browser, w, h, errors, blocked)
        got = {"view": f"{name} {w}×{h}", "url": url}
        try:
            t0 = time.time()
            page.goto(url, wait_until="load", timeout=45000)
            got["load_s"] = round(time.time() - t0, 2)
            page.wait_for_timeout(3000)
            shot = f"{tag}{name}.png"
            page.screenshot(path=str(outdir / shot))
            got["shot"] = shot
            if "見た目" in want:
                got["layout"] = page.evaluate(LAYOUT)
            if "重さ" in want and name in ("phone", "ipad"):
                got["fps"] = page.evaluate(FPS)
                got["longtasks_ms"] = page.evaluate("() => window.__longtasks.slice(0, 20)")
                got["dom"] = page.evaluate("() => document.getElementsByTagName('*').length")
                got["heap_mb"] = page.evaluate("() => performance.memory ? Math.round(performance.memory.usedJSHeapSize / 1048576) : null")
                got["requests"] = page.evaluate("() => { const r = performance.getEntriesByType('resource'); return {count: r.length, kb: Math.round(r.reduce((a, e) => a + (e.transferSize || e.encodedBodySize || 0), 0) / 1024)}; }")
        except Exception as e:
            got["fail"] = str(e)[:300]
        got["errors"] = errors[:20]
        got["blocked"] = blocked[:8]
        res["views"].append(got)
        ctx.close()


def tap_burst(page, x, y, n=10, gap=80):
    for _ in range(n):
        page.touchscreen.tap(x, y)
        page.wait_for_timeout(gap)


def two_finger(page, x, y):
    cdp = page.context.new_cdp_session(page)
    pts = [{"x": x - 30, "y": y, "id": 1}, {"x": x + 30, "y": y, "id": 2}]
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": pts})
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})


def renda(browser, url, outdir, tag, res):
    errors = []
    ctx, page = new_page(browser, 390, 844, errors)
    r = {"url": url, "rounds": [], "shots": [], "errors": []}
    try:
        page.goto(url, wait_until="load", timeout=45000)
        page.wait_for_timeout(2500)
        before = page.evaluate(STORE)
        shots = 0
        for rnd in range(3):
            targets = page.evaluate(TARGETS)
            done = []
            for i, t in enumerate(targets):
                n0 = len(errors)
                try:
                    tap_burst(page, t["x"], t["y"], 10 if rnd == 0 else 4)
                    if i % 5 == 4:
                        two_finger(page, t["x"], t["y"])
                    page.wait_for_timeout(350)
                except Exception as e:
                    errors.append(("操作", f"{t['name']}：{str(e)[:120]}"))
                if len(errors) > n0 and shots < MAX_ERR_SHOTS:
                    f = f"{tag}renda-{rnd}-{i}.png"
                    page.screenshot(path=str(outdir / f))
                    r["shots"].append([f, t["name"], errors[n0][1][:120]])
                    shots += 1
                done.append(t["name"])
            r["rounds"].append({"round": rnd + 1, "tapped": done})
            page.evaluate(HIDE, True)
            page.wait_for_timeout(300)
            page.evaluate(HIDE, False)
            page.set_viewport_size({"width": 844, "height": 390})
            page.wait_for_timeout(400)
            page.set_viewport_size({"width": 390, "height": 844})
            page.wait_for_timeout(600)
        fps_after = page.evaluate(FPS)
        r["fps_after"] = fps_after
        r["frozen"] = fps_after is not None and fps_after < 3
        page.screenshot(path=str(outdir / f"{tag}renda-end.png"))
        r["shot_end"] = f"{tag}renda-end.png"
        after = page.evaluate(STORE)
        b, _ = flat_numbers(before)
        a, bad = flat_numbers(after)
        odd = []
        for k, v in a.items():
            if isinstance(v, str) or (isinstance(v, float) and (math.isnan(v) or math.isinf(v))):
                odd.append([k, str(v)])
            elif isinstance(v, (int, float)) and v < 0 and not (isinstance(b.get(k), (int, float)) and b.get(k) < 0):
                odd.append([k, f"{b.get(k)} → {v}"])
        changed = [[k, b.get(k), v] for k, v in a.items() if b.get(k) != v and not isinstance(v, str)][:40]
        r["save"] = {"keys": sorted(after.keys())[:30], "bad_json": bad, "odd": odd[:30], "changed": changed}
        n0 = len(errors)
        page.reload(wait_until="load", timeout=45000)
        page.wait_for_timeout(2500)
        page.screenshot(path=str(outdir / f"{tag}reload.png"))
        r["reload"] = {"shot": f"{tag}reload.png", "new_errors": errors[n0:][:10], "same_keys": sorted(page.evaluate(STORE).keys()) == sorted(after.keys())}
    except Exception as e:
        r["fail"] = str(e)[:300]
    r["errors"] = errors[:30]
    res["renda"].append(r)
    ctx.close()


def run_cmds(info, outdir, res):
    for c in info["cmds"]:
        before = {p for p in GAME.rglob("*.png") if ".git" not in p.parts}
        t0 = time.time()
        try:
            p = subprocess.run(c.split(), cwd=GAME, capture_output=True, text=True, timeout=300)
            out, code = (p.stdout + p.stderr), p.returncode
        except subprocess.TimeoutExpired:
            out, code = "5分で止めた", "timeout"
        made = [p for p in GAME.rglob("*.png") if ".git" not in p.parts and p not in before][:8]
        names = []
        for p in made:
            f = "cmd-" + re.sub(r"[^A-Za-z0-9_.-]", "_", p.relative_to(GAME).as_posix())[-80:]
            shutil.copy(p, outdir / f)
            names.append(f)
        res["cmds"].append({"cmd": c, "code": code, "sec": round(time.time() - t0), "tail": "\n".join(out.strip().splitlines()[-40:]), "png": names})


def md(info, res):
    L = [f"# 動かした結果（#{ISSUE}・動かし係）", "",
         f"- ゲーム：juice0402/{info['repo']}（{info['branch'] or 'main'}・{res.get('commit', '?')}）・見たもの：{'・'.join(info['want'])}",
         "- ブラウザ：GitHub Actions の chromium（swiftshader）。fps と時間は実機より遅めに出る（くらべる目安）", ""]
    fs = res["files"]
    L.append(f"## ファイル\n- 全部 {fs['total_kb']}KB（{fs['files']}こ）・index.html {fs['index_kb']}KB・base64 の絵と音 {fs['base64']}こ")
    L.append("- 大きい順：" + "・".join(f"{n} {kb}KB" for n, kb in fs["biggest"]))
    L.append("")
    seen = set()
    for v in res["views"]:
        L.append(f"## {v['view']}（{v['url']}）")
        if v.get("blocked"):
            L.append("- 外のファイルを読もうとした（ここでは止めた・オフラインで動くか見る）：" + "・".join(v["blocked"][:5]))
        if v.get("fail"):
            L.append(f"- 開けなかった：{v['fail']}")
        if v.get("shot"):
            L.append(f"- スクショ：{v['shot']}・起動 {v.get('load_s')}秒")
        if "fps" in v:
            L.append(f"- fps {v['fps']}・長い処理 {len(v.get('longtasks_ms') or [])}回（{v.get('longtasks_ms')}ms）・DOM {v.get('dom')}・メモリ {v.get('heap_mb')}MB・読みこみ {v.get('requests')}")
        for e in v.get("errors", []):
            L.append(f"- エラー（{e[0]}）：{e[1]}")
        skipped = 0
        for x in (v.get("layout") or [])[:40]:
            key = (x["kind"], x.get("el"), x.get("over"), str(x.get("rect")) if x["kind"] == "画面の外にかかる" else "")
            if key in seen:
                skipped += 1
                continue
            seen.add(key)
            L.append(f"- 見た目：{x['kind']}・{x.get('el', '')} {x.get('detail', '')}{x.get('size', '')}{(' かぶる物 ' + x['over']) if x.get('over') else ''}{(' 「' + x['text'] + '」') if x.get('text') else ''}{(' ' + str(x['rect'])) if x.get('rect') else ''}")
        if skipped:
            L.append(f"- （前の大きさと同じ見た目の気になる所 {skipped}こは省いた）")
        L.append("")
    for r in res["renda"]:
        L.append(f"## 連打（スマホ縦・{r['url']}）")
        if r.get("fail"):
            L.append(f"- とちゅうで止まった：{r['fail']}")
        for rd in r["rounds"]:
            L.append(f"- {rd['round']}回目：押した所 {len(rd['tapped'])}こ（{'・'.join(rd['tapped'][:15])}）")
        L.append(f"- 最後の fps {r.get('fps_after')}{'（固まった見こみ）' if r.get('frozen') else ''}・スクショ {r.get('shot_end')}")
        for e in r["errors"]:
            L.append(f"- エラー（{e[0]}）：{e[1]}")
        for s in r["shots"]:
            L.append(f"- エラーのときのスクショ：{s[0]}（{s[1]}）")
        sv = r.get("save") or {}
        if sv:
            L.append(f"- セーブのキー：{'・'.join(sv['keys'])}" + (f"・こわれた JSON：{sv['bad_json']}" if sv["bad_json"] else ""))
            for o in sv["odd"]:
                L.append(f"- あやしい数字：{o[0]} = {o[1]}")
            L.append(f"- 変わった数字：{len(sv['changed'])}こ（" + "・".join(f"{c[0]} {c[1]}→{c[2]}" for c in sv["changed"][:12]) + "）")
        if r.get("reload"):
            rl = r["reload"]
            L.append(f"- 開きなおし：スクショ {rl['shot']}・キーが同じ {rl['same_keys']}・新しいエラー {len(rl['new_errors'])}こ {rl['new_errors'][:3]}")
        L.append("")
    for c in res["cmds"]:
        L += [f"## コマンド `{c['cmd']}`（終わり {c['code']}・{c['sec']}秒）", "```", c["tail"][-3500:], "```"]
        if c["png"]:
            L.append("- できた画像：" + "・".join(c["png"]))
        L.append("")
    return "\n".join(L)


def main():
    title, body = read_issue()
    info = parse(title, body)
    clone(info)
    out_rel = pathlib.Path("debug") / info["kigou"] / str(ISSUE)
    outdir = pathlib.Path(os.environ.get("OUT") or (ROOT / out_rel))
    outdir.mkdir(parents=True, exist_ok=True)
    res = {"info": info, "files": file_stats(), "views": [], "renda": [], "cmds": []}
    res["commit"] = subprocess.run(["git", "-C", str(GAME), "rev-parse", "--short=7", "HEAD"], capture_output=True, text=True).stdout.strip()
    srv = serve()
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--autoplay-policy=no-user-gesture-required"])
        for j, e in enumerate(find_entry(info)):
            url = f"http://127.0.0.1:{PORT}/{e}"
            tag = f"{j}-" if j else ""
            if j < 2 or "見た目" in info["want"]:
                check_views(browser, url, outdir, tag, info["want"], res)
            if "連打" in info["want"] and j < 2:
                renda(browser, url, outdir, tag, res)
        browser.close()
    srv.shutdown()
    run_cmds(info, outdir, res)
    (outdir / "dynamic.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    text = md(info, res)
    (outdir / "dynamic.md").write_text(text, encoding="utf-8")
    nerr = sum(len(v["errors"]) for v in res["views"]) + sum(len(r["errors"]) for r in res["renda"])
    nlay = sum(len(v.get("layout") or []) for v in res["views"])
    summary = f"エラー {nerr}こ・見た目の気になる所 {nlay}こ・連打で固まった {sum(1 for r in res['renda'] if r.get('frozen'))}回"
    print(summary)
    pathlib.Path(os.environ.get("SUMMARY_FILE", "/tmp/debug-summary.txt")).write_text(f"{summary}\n{out_rel.as_posix()}", encoding="utf-8")


if __name__ == "__main__":
    main()
