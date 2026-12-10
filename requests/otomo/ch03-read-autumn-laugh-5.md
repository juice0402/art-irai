# 秋の服の表情：目とほほ：うれしそうに目を細めた三日月・ごくうすい頬の赤み・口は変えない

状態：依頼中
依頼日：2026-12-10
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch03-read-autumn-alpha.png`（いまの秋の服の透明の絵（髪・顔・服・手はこのまま））
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：本当の透明（PNG の RGBA・人の外はアルファ 0）。この依頼だけ AGENTS.md の緑の例外。市松模様・白・緑をぬらない
年齢区分：全年齢
保存先：`out/otomo/ch03-read-autumn-laugh-5.png`
ブランチ：`art/otomo-ch03-read-autumn-laugh-5`（描きなおしは `-2`・`-3` と新しい名前に）
点検：顔・目・表情・髪型・服・手・位置・大きさはいまの絵と同じ／ノートパソコンがない／文字・ロゴがない／PNG にアルファ（人の外は 0）／目（とほほの赤み）だけが変わり、髪の毛・まゆ・顔・口・服・位置はいまの絵と同じ（重ねてずれない）

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH03_READ_AUTUMN_LAUGH_5
- ASSET_TYPE：キャラクター（服の差分）
- CHARACTER_ID：CH03（あおい）
- REFERENCE_FILES：sources/otomo/ch03-read-autumn-alpha.png
- BASE_POSE：基準ポーズのまま
- REQUESTED_CHANGE：目とほほ：うれしそうに目を細めた三日月・ごくうすい頬の赤み・口は変えない。目のまわりの髪の毛は1本も動かさず、目の前に描いたまま。目・まぶた（とほほの赤み）以外の点は、いまの絵とまったく同じ。背景は透明のまま
- LOCKED_AREAS：目とまぶた（とほほの赤み）以外のすべて（髪の毛1本1本・まゆ・顔・口・服・手・持ち物・位置・大きさ）
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（人は正面からのやわらかい一様な光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：あり：本当のアルファチャンネル（RGBA の PNG）。色で描いた背景・市松模様はだめ
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch03-read-autumn-laugh-5.png
- ACCEPTANCE_CRITERIA：上の「点検」のとおり。最後の合否はしょーくん（§13 の承認）

## 禁止（仕様書 v0.3 §11.4・固定）

- 指定のない髪型、顔、衣装、体格の変更
- 過剰な表情や大げさなポーズ
- 極端なデフォルメやちびキャラ化
- 不自然な手指や身体構造
- 過剰な彩度、強すぎる発光、派手なエフェクト
- 不要な文字、ロゴ、透かし、UI
- 承認済み素材と異なる画風
- 指定のないカメラ移動、拡大縮小、構図変更

## 画像への指示（このまま使う）

```
Original high-quality Japanese cinematic anime background art and natural anime character illustration for a peaceful, cozy slice-of-life game.

Delicate and refined linework, softly rendered shading, natural adult character proportions, subtle facial expressions, beautifully detailed everyday interiors, atmospheric depth, gentle natural lighting, soft realistic shadows, warm and emotionally evocative color grading.

A tranquil, intimate, nostalgic atmosphere that feels comfortable to spend hours in. Emphasize the quiet beauty of ordinary daily life, seasonal scenery, soft sunlight, and small everyday details.

Use a consistent eye-level, first-person seated viewpoint where appropriate. Preserve the approved composition, camera perspective, character identity, proportions, and visual scale.

All assets must belong to the same cohesive original game world.

Look rules for every character image in this game (for the character only, these come before any lighting seen on the character in the reference images):
Light the character with soft, even, diffused light from the front, like gentle light bouncing around the room. No directional light from the window on the character: no rim light, no backlight, no glowing or bright golden or white edges on the hair, shoulders or clothing, and no light patches on the hair. The left and right sides of the hair are lit about equally, with soft natural shading. The light from the window is added later by the game.
Draw the hair as soft, gathered locks with soft layered tips. No single thin hairs or thin loops of hair floating away from the hair.
Keep a clean outline around the hair and the body, with no leftover background color at the edges.
Keep the same line quality, level of detail, color saturation and soft shading as the approved images of this game.

Edit this image. Change only her eyes and eyelids and add a faint blush: her eyes close gently into soft, upward-curved crescents, as in a happy laugh. Where the open eye used to be, there is now only smooth skin; leave no trace of the open eye, the iris, the white of the eye, the lower lashes or the outer corner flick of the eyeliner. Add a very faint, natural pink blush on her cheeks, softly blended, with no lines or hatching. Do not change her mouth. Copy every other pixel of the image exactly as it is. Above all, every strand and lock of hair that crosses, touches or hangs near the eyes must stay in exactly the same place, with the same shape, width and colour, drawn in front of the eyes; do not redraw, move, add or remove any hair. The face outline, eyebrows, nose, ears, mouth, clothes, hands, anything she holds, the body position and the image size stay exactly the same. The locks of hair that cross in front of her eyes stay solid and fully opaque, the same colour as now, with the eye visible only between them; no white glow, haze or smudge on the hair around the eyes. The new closed eyelid lines are clean, smooth strokes of an even dark brown, the same colour as her other eye lines; no blue, grey or white specks, dots or noise on or around them, and no leftover short white or light line under either eye. The outer corner of her left eye (on the right side of the image) is clean: the new eyelid line simply ends there, with no leftover eyeliner wing, no grey or brown smudge and no blur above or beside it; the lock of hair that crosses near that corner keeps its clean edges. Each closed eye is a thin, dark brown line, the same dark brown as her eyebrows (not red, orange or reddish brown), with a few small, fine lashes at the outer end, like the closed eyes in her other approved images; above her left eye (on the right side of the image) keep the soft double-eyelid crease line from the source image.

Output it as a PNG file with a real alpha channel (RGBA), exactly like the source image: every pixel that is not part of the character is fully transparent (alpha 0). Do not paint any background colour, white, grey, green or a checkerboard pattern. Keep the hair outline and every lock tip clean, softly anti-aliased against the transparency.

Keep the same soft, even lighting on the character, with no rim light or glowing edges. Keep the same canvas size, 1536x1024, with nothing moved, so the character lines up exactly with the original image.

Avoid: a checkerboard pattern; a white, grey, green or any painted background; green or white fringes or a halo around the hair; leftover green pixels; a laptop, a keyboard, a sticker, a mug, a book or any object in front of her; a desk, a chair, a floor or a room; a drop shadow; the body ending in a straight horizontal line; changes to the face, eyes, eyebrows, mouth, expression, hairstyle, clothes, hands or the body shape; thin stray single hairs; broken, interrupted, faded or semi-transparent locks; logos, letters or symbols; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch03-read-autumn-laugh-5.json`・種類 outfit＝服（人だけ・ほかは緑））
- 届いたら：`python3 tools/check/check_look.py person ch03-read-autumn-laugh-5 --char ch03 --from ch03-read-autumn-alpha`（作品の基準 `art/standard.json` にそろっているか）
- 12/9 22:31 しょーくん「表情を変えた時に、まだ目尻が髪の毛に残ってたり、髪の位置が少し変わってたりする」→ 服ごとの絵から目だけ変えた絵（ためし ch02-read-spring-closed で髪が動かないのを確かめた）
- 12/10 10:17 前の絵は両目の閉じた線に青っぽい点とかすれ・左目の下に白い短い線 → 描きなおし（線はきれいな同じ色で）
- 12/10 10:51 -2 は目はきれいだが、目にかかる細い髪がうすくなり、絵全体も約 2 点ずれた → 描きなおし
- 12/10 11:05 -3 は髪も目もきれいだが、右目（絵の右）の上に前のアイラインのはね（灰色のくさび）が残った → 目じりをきれいに
- 12/10 11:20 -4 は目じりはきれいだが、閉じた線が赤茶の太い筆の線（まつげなし）になり、右目（絵の右）の上の二重の線が消えた → 線はまゆと同じこげ茶で細く・二重の線は残す

## Claude の確認（ここは依頼したチャットが書く）
- まだ
