# あおいの窓の外・秋の昼

状態：済
依頼日：2026-12-05
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/bg03-window-spring-day.png`（承認済みのあおいの窓の外・春の昼）
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま
年齢区分：全年齢
保存先：`out/otomo/bg03-window-autumn-day.png`
ブランチ：`art/otomo-bg03-window-autumn-day`（描きなおしは `-2`・`-3` と新しい名前に）
点検：カメラ・建物・窓わく・家具・机は元の絵と同じ位置（重ねて交互に出しても動かない）／変えるのは指定した所（季節・天気・時刻）だけ／色が強すぎない（ほかの絵とならべて浮かない）／人がいない／文字がない／昼の春の絵と重ねて交互に出しても、ビル・塔・桜の幹と枝・木のかたまりが動かない（形も位置も同じ）／字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG03_WINDOW_AUTUMN_DAY
- ASSET_TYPE：背景
- CHARACTER_ID：CH03（あおい）
- REFERENCE_FILES：sources/otomo/bg03-window-spring-day.png
- BASE_POSE：なし
- REQUESTED_CHANGE：季節だけ秋に：桜は同じ枝ぶりで橙・赤・黄の葉（枝が少し見える）・ほかの木は黄と橙・あたたかい低い光
- LOCKED_AREAS：カメラ・構図・建物・窓わく・家具・机・机の上の物（変えるのは指定した所だけ）
- CAMERA：元の絵と完全に同じ
- LIGHTING：依頼のメモのとおり（季節・天気・時刻の光。部屋の日なたは描いてある所だけ）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：元の絵のまま
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg03-window-autumn-day.png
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

Edit this image. This is the SAME picture, not a new picture: keep every building, every window grid, every tower, every tree trunk and every branch exactly where it is, with exactly the same shapes and outlines, at the same camera angle, perspective and scale. If the original and the result are overlaid and toggled, no building or tree may move or change shape. Change only the season from spring to mid autumn. The cherry tree on the left keeps the same trunk and branches, now with leaves in warm autumn colors of orange, red and yellow, with some branches showing through. The trees in front of the buildings turn golden yellow and orange, with a few patches still green. Remove every petal and every blossom. The sky becomes a clear, slightly deeper blue with a few thin clouds. Warm, low afternoon sunlight coming from the same direction as now.

Keep the camera angle, perspective, composition, every building, the window frame, all furniture and every object exactly the same and in exactly the same place. Change only what is described above. No people. Same size 1536x1024, nothing moved.

Avoid: people or characters; oversaturated colors, strong glow or flashy effects; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/bg03-window-autumn-day.json`・種類 bg＝部屋・窓の外（季節・天気・時刻））
- 届いたら：`python3 tools/check/check_look.py scene bg03-window-autumn-day --from bg03-window-spring-day`（作品の基準 `art/standard.json` にそろっているか）

## Claude の確認（ここは依頼したチャットが書く）
- まだ
- 12/6 取りこみ：合格（カメラ 0.5px・色の濃さ +68%＝こはるの秋 +106% より小さい）。otomo-game の chars/ch03
