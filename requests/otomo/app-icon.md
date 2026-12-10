# むかいの席のアプリのアイコン：マグと湯気（ロゴのしるしを絵に）

状態：済
依頼日：2026-12-11
依頼したチャット：【otomo】
やり方：新しく描く
元の絵：なし
参考の絵：`sources/otomo/app-icon-logo.png`（ロゴのしるし＝マグと湯気2本の形と色）・`sources/otomo/bg01-room-day.png`（画風・光・塗り）
大きさ：1024×1024
背景：地まで描く（あたたかいクリーム色）。緑はいらない・透明なし
年齢区分：全年齢
保存先：`out/otomo/app-icon.png`
ブランチ：`art/otomo-app-icon`
点検：マグの形がロゴと同じ（まっすぐな胴・丸い底・右に小さな取っ手）／湯気はちょうど2本のやさしい S 字／色はミルクティーのベージュとクリーム色／字・枠・角の丸み・人・手・ほかの物がない／四すみまで描いてある・大事な所はまんなかの8割／60 ピクセルに縮めてもマグと湯気とわかる

## 画像への指示（このまま使う）

1.
```
A square mobile app icon, 1024x1024, full-bleed artwork that fills the whole square to all four corners. Opaque background, no transparency. No text, no letters, no numbers, no logo type, no border, no frame, no rounded corners (the phone rounds the corners itself).

Subject: one warm ceramic mug with exactly two soft, gentle wisps of steam rising from it. Keep the same simple silhouette as the first reference image (the flat logo mark): a mug with straight sides and a rounded bottom, a small loop handle on the right, and two S-shaped curls of steam above it. Do not copy its flat look; paint it.

Rendering: hand-painted in the same soft, refined anime background art style as the second reference image (the room interior): delicate soft shading, gentle natural light, soft realistic shadows, warm and nostalgic color grading, a calm and cozy mood.

Colors: the mug is a soft milk-tea beige (#C7B09B) with a slightly lighter rim and a soft highlight; the steam is a warm translucent taupe (#B39C88), airy and light; the background is a smooth warm cream (#F4ECDF) with a very soft warm glow of afternoon window light from the upper left. A subtle hint of a light wooden desk surface may appear at the very bottom, kept quiet.

Composition: the mug and the steam are centered and fill about 60 percent of the width; every important part stays inside the central 80 percent of the square. Keep it simple and readable at small sizes: it must still clearly read as a mug with steam at 60x60 pixels. No patterns on the mug, no extra objects, no people, no hands, no plants, no window frame.
```

## Claude のメモ
- 使い道：App Store のアプリのアイコン（12/11 しょーくんが「マグと湯気（ロゴのしるし）」をえらんだ）。ロゴのしるしをそのままコードで描いた版（参考の絵の1枚目）とならべて、しょーくんがえらぶ
- 取りこみ：1024×1024 でなければ、まんなかを四角に切って 1024×1024 の PNG（透明なし・RGB）→ otomo-game の docs/kobo/icon.png

## Claude の確認（ここは依頼したチャットが書く）
- 12/11 合格（PR #807 の1回目・1024×1024）。しょーくんが3案（ロゴそのまま・この絵・この絵を少し大きく）から「少し大きく」をえらんだ＝まんなか (520,545) の 820 四方を 1024×1024 の PNG に → otomo-game の docs/kobo/icon.png（PR #33）
