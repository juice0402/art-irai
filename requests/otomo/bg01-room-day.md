# しおりの部屋・昼（人とマグのいない部屋。窓ガラスは緑）

状態：済
依頼日：2026-12-01
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch01-spring-kv.png`（承認済みの完成画面）
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：部屋の絵のまま。窓ガラスの所だけ無地の緑 #00FF00
年齢区分：全年齢
保存先：`out/otomo/bg01-room-day.png`
ブランチ：`art/otomo-bg01-room-day`（描きなおしは `-2`・`-3` と新しい名前に）
点検：人と本とマグ（とマグの影）が消えている／うしろの椅子・壁・窓の下・机の木目が自然につながっている／窓ガラスの所が全部まっすぐな緑で、窓わく・桟・窓台・植物は残っている／ほかの家具・本棚・小物・光・色・構図は元の絵と同じ（重ねて交互に出しても、消した所以外が動かない）／文字・人がいない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG01_ROOM_DAY
- ASSET_TYPE：背景
- CHARACTER_ID：なし（CH01 の部屋）
- REFERENCE_FILES：sources/otomo/ch01-spring-kv.png
- BASE_POSE：なし
- REQUESTED_CHANGE：人（本をふくむ）とマグとマグの影を消して、うしろを自然に描き足す。窓ガラスの所を緑 #00FF00 にする
- LOCKED_AREAS：上の所以外ぜんぶ（家具・本棚・植物・小物・窓わく・光・色・構図）
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（春の午後の自然光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（窓ガラスは緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg01-room-day.png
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

Edit this image. Remove the woman completely, together with the open book in her hands. Also remove the mug of milk tea from the desk, together with its shadow. Fill in what was behind them naturally: the empty wooden chair, the wall, the lower part of the window and its frame, and the bare wooden desk surface with the same wood grain and the same patches of sunlight.

Then fill every glass pane of the window (everything seen through the glass) with flat solid pure green (#00FF00). Keep the window frame, the mullions, the window sill and the plants in front of the window exactly as they are.

Keep everything else unchanged: the same camera, composition, scale, room, furniture, bookshelf, plants, books on the desk, fountain pen, lace mat, vase, lighting, colors and line quality. Same size 1536x1024, nothing moved.

Avoid: any text, logos, watermarks or UI; any people; strong glow or flashy effects; a style different from the original image; camera movement, zoom or composition changes.
```

## Claude のメモ
- 部屋の層（仕様書 §14 の2・3）。窓の外の層（`bg01-window-spring-day`）を緑の所から見せる
- マグは、細長いスマホで切れないように別の部品（`bg01-prop-mug`）にして、Claude が少し奥に置きなおす。湯気はコードで描く
- 背景なので、英文は §11.2 の全文＋編集の指示（§11.3 は人物の差分用なので入れていない）
- 机の手前と窓わくの層は、Claude がこの絵から切り出す

## Claude の確認（ここは依頼したチャットが書く）
- 12/1 合格（1回目・PR #407）。消していない所は元の絵とぴったり（ずれなし）。色は Claude が元の絵に合わせて使う
- 取りこみ：otomo-game の art/source/ と tools/art/make_layers.py
