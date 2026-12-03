# 窓の外・冬の夜（冬の昼を、春の夜と同じ明かりに）

状態：済
依頼日：2026-12-03
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/bg01-window-winter-day.png`（12/3 届いた冬の昼（カメラ ✅））
参考の絵：`sources/otomo/bg01-window-night.png`（承認済みの窓の外・春の夜（明かりの見本））
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま
年齢区分：全年齢
保存先：`out/otomo/bg01-window-winter-night.png`
ブランチ：`art/otomo-bg01-window-winter-night`（描きなおしは `-2`・`-3` と新しい名前に）
点検：カメラ・建物・窓わく・家具・机は元の絵と同じ位置（重ねて交互に出しても動かない）／変えるのは指定した所（季節・天気・時刻）だけ／色が強すぎない（ほかの絵とならべて浮かない）／人がいない／文字がない／木・枝・家の形と場所が昼の絵と同じ（重ねて交互に出しても動かない）／街灯と窓の明かりの場所が春の夜と同じ／日ざしと影がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG01_WINDOW_WINTER_NIGHT
- ASSET_TYPE：背景
- CHARACTER_ID：なし
- REFERENCE_FILES：sources/otomo/bg01-window-winter-day.png・sources/otomo/bg01-window-night.png
- BASE_POSE：なし
- REQUESTED_CHANGE：冬の昼を夜に：明かり（夜空・街灯・家の窓の明かり・暗さ）は春の夜と同じ。木・枝・葉・家は冬の昼のまま
- LOCKED_AREAS：カメラ・構図・建物・窓わく・家具・机・机の上の物（変えるのは指定した所だけ）
- CAMERA：元の絵と完全に同じ
- LIGHTING：依頼のメモのとおり（季節・天気・時刻の光。部屋の日なたは描いてある所だけ）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：元の絵のまま
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg01-window-winter-night.png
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

Edit this image. Turn this daytime scene into the same scene at night, nothing else. For the lighting, match the reference image (the approved night version of this same street): the same deep blue night sky, the same warm street-lamp glow in the same places, the same softly lit house windows, and the same overall darkness and colors. Keep every tree, branch, leaf, shrub, fence and building exactly as they are in this image, with the same shapes and in the same places. No sunlight and no sun shadows.

Keep the camera angle, perspective, composition, every building, the window frame, all furniture and every object exactly the same and in exactly the same place. Change only what is described above. No people. Same size 1536x1024, nothing moved.

Avoid: people or characters; oversaturated colors, strong glow or flashy effects; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/bg01-window-winter-night.json`・種類 bg＝部屋・窓の外（季節・天気・時刻））
- 届いたら：`python3 tools/check/check_look.py scene bg01-window-winter-night --from bg01-window-winter-day`（作品の基準 `art/standard.json` にそろっているか）
- ゲームでは窓のガラスから見えるのは右上（右の木・空・道の奥の家）。そこがいちばん大事
- 昼と夜・晴れとくもりは、ゲームの中でまぜて切りかえる（木の形がずれると、まぜたときに二重に見える）

## Claude の確認（ここは依頼したチャットが書く）
- 12/3 受けとった。check_look.py scene のカメラ ✅（0.5〜1px）。夜は春の夜と明るさ・色の濃さがそろっている（L −2.6〜−2.8）。しょーくんの OK はゲームの画面で
