# あおいの窓の外・春の夜（都会の夜景）描きなおし：昼の絵と同じ構図で

状態：依頼中
依頼日：2026-12-04
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/bg03-window-spring-day.png`（あおいの窓の外・春の昼）
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま
年齢区分：全年齢
保存先：`out/otomo/bg03-window-night-2.png`
ブランチ：`art/otomo-bg03-window-night-2`（描きなおしは `-2`・`-3` と新しい名前に）
点検：カメラ・建物・窓わく・家具・机は元の絵と同じ位置（重ねて交互に出しても動かない）／変えるのは指定した所（季節・天気・時刻）だけ／色が強すぎない（ほかの絵とならべて浮かない）／人がいない／文字がない／昼の絵と重ねて交互に出しても、ビル・桜・木・雲が1つも動かない（形も位置も同じ）／空は深い青・ビルの窓の灯り・高いビルの上の赤い灯り／桜は暗めでうすく明るいだけ（光らない）／字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG03_WINDOW_NIGHT
- ASSET_TYPE：背景
- CHARACTER_ID：CH03（）
- REFERENCE_FILES：sources/otomo/bg03-window-spring-day.png
- BASE_POSE：なし
- REQUESTED_CHANGE：時刻だけ夜に：深い青の空・ビルの窓の灯り・高いビルの上の赤い灯り・街灯にてらされた桜
- LOCKED_AREAS：カメラ・構図・建物・窓わく・家具・机・机の上の物（変えるのは指定した所だけ）
- CAMERA：元の絵と完全に同じ
- LIGHTING：春の夜：ビルの窓の灯り・街灯
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：元の絵のまま
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg03-window-night-2.png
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

Edit this image. This is a relighting of the SAME picture, not a new picture: keep every building, every window grid, every tree, every branch, every blossom cluster and every cloud exactly where it is, with exactly the same shapes and outlines. If the original and the result are overlaid and toggled, nothing may move or change shape. Do not add, remove, move or redraw any building or tree. Change only the time of day and the light: it is now a calm spring night over the city. The sky becomes a deep, soft blue fading to a faint warm glow near the horizon. Some of the existing windows of the buildings glow with warm and cool white light, and a few tiny red aircraft warning lights shine on the tops of the tallest existing towers. The cherry blossoms are only faintly lit by street lamps below: dim, soft, muted pink in shadow, much darker than in the daytime, never bright or glowing. The green trees fall into quiet dark blue-green shadow.

Keep the camera angle, perspective, composition, every building, the window frame, all furniture and every object exactly the same and in exactly the same place. Change only what is described above. No people. Same size 1536x1024, nothing moved.

Avoid: people or characters; oversaturated colors, strong glow or flashy effects; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/bg03-window-night-2.json`・種類 bg＝部屋・窓の外（季節・天気・時刻））
- 届いたら：`python3 tools/check/check_look.py scene bg03-window-night-2 --from bg03-window-spring-day`（作品の基準 `art/standard.json` にそろっているか）
- 夜の窓の外（BG03_WINDOW_NIGHT）。1回目は桜とビルの位置が昼とずれた → 同じ構図で頼みなおし

## Claude の確認（ここは依頼したチャットが書く）
- まだ
