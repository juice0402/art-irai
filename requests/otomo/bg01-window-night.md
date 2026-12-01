# しおりの部屋の窓の外・春の夜（家の灯り・街灯）

状態：済
依頼日：2026-12-01
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/bg01-window-spring-day.png`
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：外の景色のまま（緑にしない）
年齢区分：全年齢
保存先：`out/otomo/bg01-window-night.png`
ブランチ：`art/otomo-bg01-window-night`（描きなおしは `-2`・`-3` と新しい名前に）
点検：同じ道・家・塀・桜が同じ位置と大きさで、夜になっている／空は深い青・家の窓にいくつか暖かい灯り・道ぞいの街灯がやさしく光り、桜がその光でほんのり白く見える／ぎらぎらした光や強い光のにじみがない／人・文字・看板の字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG01_WINDOW_NIGHT
- ASSET_TYPE：背景（窓の外・時間帯の差分）
- CHARACTER_ID：なし（CH01 の部屋）
- REFERENCE_FILES：sources/otomo/bg01-window-spring-day.png
- BASE_POSE：なし
- REQUESTED_CHANGE：春の夜にする（深い青の空・家の窓の灯り・街灯・街灯に照らされた桜）
- LOCKED_AREAS：道・家・塀・木・桜の形と位置・遠近
- CAMERA：元の絵と完全に同じ
- LIGHTING：夜。家の窓の暖かい灯りと、道ぞいの街灯のやわらかい光
- OUTPUT_SIZE：1536×1024（元の絵と同じ）
- TRANSPARENCY：なし
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg01-window-night.png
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

Edit this image. Change only the time of day: it is now a calm spring night. The sky is a deep, soft blue with a few faint stars. Several windows of the houses glow with warm light, and a few street lamps along the lane give a soft, warm light. The cherry tree in full bloom is gently lit by the nearest street lamp, so its blossoms look softly pale against the night. Everything else is in quiet blue shadow.

Keep the lane, the houses, the fences, the trees and the cherry tree exactly where they are, with the same shapes, scale and perspective. Same size 1536x1024, nothing moved.

Avoid: any people; any text, logos, signs with letters, watermarks or UI; harsh glare, strong glow or flashy effects; oversaturated colors; a style different from the original image; camera movement, zoom or composition changes.
```

## Claude のメモ
- 夜の窓の外の層。夜は昼の窓とこの絵をゆっくり重ねて切りかえる
- 背景なので、英文は §11.2 の全文＋編集の指示

## Claude の確認（ここは依頼したチャットが書く）
- 12/1 合格（1回目・PR #413）。家の灯り・街灯・照らされた桜。道と家の位置もずれなし
- 取りこみ：otomo-game の art/source/ と tools/art/make_layers.py
