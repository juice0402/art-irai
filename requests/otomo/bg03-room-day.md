# あおいの部屋・春の午後（人・PC・マグなし・窓ガラスは緑）

状態：依頼中
依頼日：2026-12-04
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch03-spring-kv-b4.png`（12/4 15:27 しょーくんが OK した あおいの完成画面 B4）
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：部屋の絵のまま。窓ガラスの所だけ無地の緑 #00FF00
年齢区分：全年齢
保存先：`out/otomo/bg03-room-day.png`
ブランチ：`art/otomo-bg03-room-day`（描きなおしは `-2`・`-3` と新しい名前に）
点検：カメラ・建物・窓わく・家具・机は元の絵と同じ位置（重ねて交互に出しても動かない）／変えるのは指定した所（季節・天気・時刻）だけ／色が強すぎない（ほかの絵とならべて浮かない）／人がいない／文字がない／人・PC・マグがない（ペンギンとノートは残る）／窓ガラスはぜんぶ緑で、窓わく・ブラインド・窓台は元のまま／椅子・壁・低い棚・机の木目が自然につながる

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG03_ROOM_DAY
- ASSET_TYPE：背景
- CHARACTER_ID：CH02（こはる）
- REFERENCE_FILES：sources/otomo/ch03-spring-kv-b4.png
- BASE_POSE：なし
- REQUESTED_CHANGE：人・ノートPC・マグをけして、うしろを自然にうめる。ペンギンのぬいぐるみとノートは残す。窓ガラスだけ緑 #00FF00
- LOCKED_AREAS：カメラ・構図・建物・窓わく・家具・机・机の上の物（変えるのは指定した所だけ）
- CAMERA：元の絵と完全に同じ
- LIGHTING：依頼のメモのとおり（季節・天気・時刻の光。部屋の日なたは描いてある所だけ）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：元の絵のまま
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg03-room-day.png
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

Edit this image. Remove the woman completely, together with the headphones around her neck and the silver laptop in front of her. Also remove the black mug of coffee from the desk, together with its shadow. Keep the penguin plush and the closed notebook on the desk exactly where they are. Fill in what was behind them naturally: the empty office chair, the navy wall, the low wooden cabinet, and the bare wooden desk surface with the same wood grain and the same soft light. Fill every glass pane of the window with flat solid pure green (#00FF00), keeping the window frame, the mullions, the sill and the roller blind exactly as they are.

Keep the camera angle, perspective, composition, every building, the window frame, all furniture and every object exactly the same and in exactly the same place. Change only what is described above. No people. Same size 1536x1024, nothing moved.

Avoid: people or characters; oversaturated colors, strong glow or flashy effects; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/bg03-room-day.json`・種類 bg＝部屋・窓の外（季節・天気・時刻））
- 届いたら：`python3 tools/check/check_look.py scene bg03-room-day --from ch03-spring-kv-b4`（作品の基準 `art/standard.json` にそろっているか）
- 部屋の層（BG03_ROOM_DAY）と机の手前（BG03_DESK_FG）のもと。夜の部屋（夜景・ランプと棚の下の明かり）はこの絵から

## Claude の確認（ここは依頼したチャットが書く）
- まだ
