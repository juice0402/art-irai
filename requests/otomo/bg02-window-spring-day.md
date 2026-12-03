# こはるの部屋の窓の外・春の昼（外の景色だけ。画面いっぱいに広げる）

状態：済
依頼日：2026-12-03
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch02-spring-kv-c.png`（12/3 夜 Claude が選んだこはるの完成画面 C（しょーくんの OK は朝））
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：外の景色のまま（緑にしない）
年齢区分：全年齢
保存先：`out/otomo/bg02-window-spring-day.png`
ブランチ：`art/otomo-bg02-window-spring-day`（描きなおしは `-2`・`-3` と新しい名前に）
点検：窓から見えていた所の家・桜・山・空が元の絵と同じ位置／画面いっぱいが外の景色で、部屋の物（窓わく・カーテン・植木）が残っていない／人がいない／文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG02_WINDOW_SPRING_DAY
- ASSET_TYPE：背景
- CHARACTER_ID：CH02（）
- REFERENCE_FILES：sources/otomo/ch02-spring-kv-c.png
- BASE_POSE：なし
- REQUESTED_CHANGE：窓から見える外の景色はそのままの位置で、部屋の物をぜんぶけして、外の景色を画面いっぱいに広げる
- LOCKED_AREAS：カメラ・構図・建物・窓わく・家具・机・机の上の物（変えるのは指定した所だけ）
- CAMERA：元の絵と完全に同じ
- LIGHTING：依頼のメモのとおり（季節・天気・時刻の光。部屋の日なたは描いてある所だけ）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：元の絵のまま
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg02-window-spring-day.png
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

Edit this image. Keep the outdoor scene that is seen through the large window on the left exactly where it is: the rooftops of the calm town, the cherry trees in bloom between the houses, the distant green hills and the blue spring sky with soft clouds, at the same position, scale, perspective and lighting. Remove everything indoors: the woman, the room, the walls, the curtain, the window frame, the mullions and the sill, the plants, the furniture, the desk and everything on it. In their place, extend the same outdoor scene naturally so that it fills the entire image: more of the same town rooftops, cherry trees, hills and sky, all seen from the same upper-floor eye level and the same direction.

Keep the camera angle, the perspective, and the position and scale of everything that is seen through the window exactly the same. No people. Same size 1536x1024, nothing moved.

Avoid: people or characters; oversaturated colors, strong glow or flashy effects; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/bg02-window-spring-day.json`・種類 bg＝部屋・窓の外（季節・天気・時刻））
- 届いたら：`python3 tools/check/check_look.py scene bg02-window-spring-day --from ch02-spring-kv-c`（作品の基準 `art/standard.json` にそろっているか）
- 窓の外の層（BG02_WINDOW_SPRING_DAY）。夜・季節・天気はこの絵から（docs/recipe.md の「季節・天気」）

## Claude の確認（ここは依頼したチャットが書く）
- 12/3 受けとった。窓から見える所は 0.5px。色はうすめ（-28%）だが make_layers で完成画面の色に合わせる。合格
