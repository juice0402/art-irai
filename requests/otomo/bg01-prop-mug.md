# しおりのミルクティーのマグ（マグだけ。ほかは緑）

状態：済
依頼日：2026-12-01
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch01-spring-kv.png`（承認済みの完成画面）
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00
年齢区分：全年齢
保存先：`out/otomo/bg01-prop-mug.png`
ブランチ：`art/otomo-bg01-prop-mug`（描きなおしは `-2`・`-3` と新しい名前に）
点検：机の右のミルクティーのマグだけが、元の絵と同じ位置・大きさ・形・模様・光で残っている／取っ手の穴の中も緑／マグの影と机は残っていない／ほかは全部まっすぐな緑／湯気・文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG01_PROP_MUG
- ASSET_TYPE：小物
- CHARACTER_ID：CH01（しおりのマグ）
- REFERENCE_FILES：sources/otomo/ch01-spring-kv.png
- BASE_POSE：なし
- REQUESTED_CHANGE：マグのほかを全部、緑 #00FF00 にする
- LOCKED_AREAS：マグ（形・大きさ・模様・中のミルクティー・光）
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標（ゲームでは Claude が少し奥に置きなおす）
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg01-prop-mug.png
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

Edit this image. Keep only the ceramic mug of milk tea on the right side of the desk, exactly as it is: the same position, size, shape, painted pattern, handle, the milk tea inside, and the same lighting.

Replace everything else with flat solid pure green (#00FF00), including the inside of the handle loop, the desk under the mug and the mug's shadow on the desk. No steam.

Same size 1536x1024, nothing moved.

Avoid: any text, logos, watermarks or UI; steam or smoke; strong glow or flashy effects; a style different from the original image; camera movement, zoom or composition changes.
```

## Claude のメモ
- 小物の層（仕様書 §14 の7）。細長いスマホでも切れないよう、Claude が少し奥（上）に置きなおし、少しだけ小さくする。机に落ちる影と湯気はコードで描く
- 小物なので、英文は §11.2 の全文＋編集の指示

## Claude の確認（ここは依頼したチャットが書く）
- 12/1 合格（1回目・PR #406）。位置のずれなし。色が少し明るくなったので、形だけ使い、色は元の絵からとる。ゲームでは少し奥（机の向こうのふち・しおりの右）に 0.9 倍で置く
- 取りこみ：otomo-game の art/source/ と tools/art/make_layers.py
