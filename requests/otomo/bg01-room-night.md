# しおりの部屋・夜（日差しなし・左の外のスタンドの明かり。窓ガラスは緑）

状態：済
依頼日：2026-12-01
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/bg01-room-day.png`
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：部屋の絵のまま。窓ガラスの所だけ無地の緑 #00FF00（元の絵のまま）
年齢区分：全年齢
保存先：`out/otomo/bg01-room-night.png`
ブランチ：`art/otomo-bg01-room-night`（描きなおしは `-2`・`-3` と新しい名前に）
点検：壁・机・椅子・家具・本棚に日差しや木の葉の影がまったくない／絵の左の外にあるスタンドの暖かい明かりが、机と部屋の左がわをやさしく照らし、右と奥はおだやかな暗さ／窓ガラスの所は元の絵と同じまっすぐな緑／家具・小物・窓わくの形と位置は元の絵と同じ（重ねて交互に出しても動かない）／新しい物（スタンドなど）が絵の中に増えていない／人・文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG01_ROOM_NIGHT
- ASSET_TYPE：背景（時間帯の差分）
- CHARACTER_ID：なし（CH01 の部屋）
- REFERENCE_FILES：sources/otomo/bg01-room-day.png
- BASE_POSE：なし
- REQUESTED_CHANGE：夜にする：日差しと木の葉の影を全部なくし、絵の左の外のスタンドの暖かい明かりだけで照らす
- LOCKED_AREAS：家具・本棚・本・植物・小物・窓わく・椅子の形と位置・窓ガラスの緑
- CAMERA：元の絵と完全に同じ
- LIGHTING：夜。絵の左の外（机の左の少し上）にあるスタンドの暖かい明かりだけ。窓からの光なし
- OUTPUT_SIZE：1536×1024（元の絵と同じ）
- TRANSPARENCY：なし（窓ガラスは緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg01-room-night.png
- ACCEPTANCE_CRITERIA：上の「点検」のとおり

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

1.
```
Original high-quality Japanese cinematic anime background art and natural anime character illustration for a peaceful, cozy slice-of-life game.

Delicate and refined linework, softly rendered shading, natural adult character proportions, subtle facial expressions, beautifully detailed everyday interiors, atmospheric depth, gentle natural lighting, soft realistic shadows, warm and emotionally evocative color grading.

A tranquil, intimate, nostalgic atmosphere that feels comfortable to spend hours in. Emphasize the quiet beauty of ordinary daily life, seasonal scenery, soft sunlight, and small everyday details.

Use a consistent eye-level, first-person seated viewpoint where appropriate. Preserve the approved composition, camera perspective, character identity, proportions, and visual scale.

All assets must belong to the same cohesive original game world.

Edit this image. Change only the time of day and the lighting: it is now night. Remove every patch of sunlight and every leaf shadow from the walls, the desk, the chair, the floor and the furniture. The only light comes from a warm desk lamp just outside the left edge of the picture, a little above the desk: soft warm light falls across the desk and the left side of the room, and the right side and the back of the room fall into calm, gentle darkness with warm shadows. Do not draw the lamp itself and do not add any new objects.

Keep every glass pane of the window filled with the same flat solid pure green (#00FF00). Keep the window frame, the mullions, the sill, the plants, the furniture, the bookshelf, the books, the vase, the fountain pen and all other objects exactly where they are, with the same shapes. Same size 1536x1024, nothing moved.

Avoid: any people; any text, logos, watermarks or UI; strong glow or flashy effects; oversaturated colors; a style different from the original image; camera movement, zoom or composition changes.
```

## Claude のメモ
- 夜の部屋の層。外が夜なのに部屋に昼の日差しが残っていた（12/1 しょーくん）ので、色を重ねるだけでなく夜の絵に差しかえる
- 夕方から夜にかけて、昼の部屋とこの絵をゆっくり重ねて切りかえる。机の手前の層もこの絵から Claude が切る
- スタンドは絵に描かない（承認した部屋に物を足さない）。光だけ
- 背景なので、英文は §11.2 の全文＋編集の指示

## Claude の確認（ここは依頼したチャットが書く）
- 12/1 合格（1回目・PR #411）。日差しが消えて、左の外のスタンドの明かりだけ。家具の位置もずれなし
- 取りこみ：otomo-game の art/source/ と tools/art/make_layers.py
