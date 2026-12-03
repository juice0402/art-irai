# こはるの部屋・夜（日差しなし・右の電気スタンドの明かり。窓ガラスは緑）

状態：済
依頼日：2026-12-03
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/bg02-room-day.png`（こはるの部屋・昼（人とタブレットとマグのいない部屋））
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：部屋の絵のまま。窓ガラスの所だけ無地の緑 #00FF00（元の絵のまま）
年齢区分：全年齢
保存先：`out/otomo/bg02-room-night.png`
ブランチ：`art/otomo-bg02-room-night`（描きなおしは `-2`・`-3` と新しい名前に）
点検：カメラ・建物・窓わく・家具・机は元の絵と同じ位置（重ねて交互に出しても動かない）／変えるのは指定した所（季節・天気・時刻）だけ／色が強すぎない（ほかの絵とならべて浮かない）／人がいない／文字がない／日差しと葉の影がない／明かりは右の電気スタンドから／窓ガラスはぜんぶ緑のまま

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG02_ROOM_NIGHT
- ASSET_TYPE：背景
- CHARACTER_ID：CH02（こはる）
- REFERENCE_FILES：sources/otomo/bg02-room-day.png
- BASE_POSE：なし
- REQUESTED_CHANGE：時刻だけ夜に：日差しと葉の影をけす。明かりは右の電気スタンドだけ。窓ガラスは緑のまま
- LOCKED_AREAS：カメラ・構図・建物・窓わく・家具・机・机の上の物（変えるのは指定した所だけ）
- CAMERA：元の絵と完全に同じ
- LIGHTING：夜：右の電気スタンドのあたたかい明かりだけ
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：元の絵のまま
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg02-room-night.png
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

Edit this image. Change only the time of day and the lighting: it is now night. Remove every patch of sunlight and every leaf shadow from the walls, the floor, the rug, the window sill, the desk and the furniture. The only light comes from the desk lamp on the right, which is switched on: soft warm light falls across the right part of the desk, the bookshelf and the cork board, and the left side of the room and the area by the window fall into calm, gentle darkness with warm shadows. Keep every glass pane of the window filled with the same flat solid pure green (#00FF00).

Keep the camera angle, perspective, composition, every building, the window frame, all furniture and every object exactly the same and in exactly the same place. Change only what is described above. No people. Same size 1536x1024, nothing moved.

Avoid: people or characters; oversaturated colors, strong glow or flashy effects; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/bg02-room-night.json`・種類 bg＝部屋・窓の外（季節・天気・時刻））
- 届いたら：`python3 tools/check/check_look.py scene bg02-room-night --from bg02-room-day`（作品の基準 `art/standard.json` にそろっているか）
- 夜の部屋（BG02_ROOM_NIGHT）と机の手前の夜。人のまわりのふちどりの夜にも使う

## Claude の確認（ここは依頼したチャットが書く）
- 12/3 受けとった。カメラは合格・日差しなし・右の電気スタンドの明かり。合格
