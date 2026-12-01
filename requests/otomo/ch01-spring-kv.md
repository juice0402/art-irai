# しおり・春の午後の完成画面（共通画風の基準・承認用）

状態：済
依頼日：2026-12-01
依頼したチャット：【otomo】
やり方：新しく描く
元の絵：なし
参考の絵：`sources/otomo/ch01_ref.png`（承認済みの設定画 character_design_approved.png から、しおりの列だけを切り出したもの。絵は変えていない）
大きさ：1536×1024
背景：部屋の絵のまま（緑にしない。この依頼は完成画面）
年齢区分：全年齢
保存先：`out/otomo/ch01-spring-kv.png`
ブランチ：`art/otomo-ch01-spring-kv`（描きなおしは `-2`・`-3` と新しい名前に）
点検：人物は参考の絵と同じ人（短いボブ・茶色の瞳・眼鏡なし・生成りのケーブル編みカーディガン・暗い色のインナー）／一人称で机に座った目の高さ・正面／窓の外に満開の桜／机にミルクティーのマグ（湯気なし）／文字・ロゴ・UI・ほかの人がいない／手と指がくずれていない／顔・手・本・マグ・窓が、真ん中の横85%・縦65%の中

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH01_SPRING_AFTERNOON_KV
- ASSET_TYPE：背景＋キャラクター（完成画面。§13 の1「共通画風の基準となる完成画面」）
- CHARACTER_ID：CH01（朝倉しおり）
- REFERENCE_FILES：sources/otomo/ch01_ref.png
- BASE_POSE：机の向こうに座り、両手で文庫本を持って読む
- REQUESTED_CHANGE：新しく描く（完成画面）
- LOCKED_AREAS：顔・瞳・髪型・体つき・年齢の見え方・衣装・配色（参考の絵のまま）
- CAMERA：一人称・机に座った人の目の高さ・正面・固定
- LIGHTING：春の午後の自然光（右うしろの窓から）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし
- ANCHOR：顔・手・本・マグ・窓は、真ん中の横85%・縦65%の中（スマホと iPad で切れない枠）
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch01-spring-kv.png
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

Use the supplied approved character reference image as the authoritative source of identity.

Preserve the exact character identity, facial structure, eye shape, eye color, hairstyle, hair length, body proportions, apparent age, clothing design, accessories, and established color palette.

This image is the first complete game screen. The reference sheet is only for the character's design: do not copy its layout, panels, labels or text.

Camera: a fixed first-person view from the eye level of a person sitting at a wooden desk, looking straight across the desk at the character. Landscape image, 1536x1024.

Character: the woman from the reference (dark brown short bob, natural brown eyes, no glasses, cream cable-knit cardigan over a dark top) sits on the far side of the desk, slightly right of center, facing the viewer. Her upper body is visible above the desk. She holds an open paperback book in both hands and reads it calmly, eyes on the page, with a faint relaxed smile. Natural adult proportions, natural hands.

Room: her own quiet room with warm wooden furniture. A tall wooden bookshelf full of books on the left. A potted green plant. A large window behind her on the right, showing a quiet residential street and a cherry tree in full bloom. Soft spring afternoon sunlight comes in through the window.

Desk: a ceramic mug of milk tea on the desk a little in front of her on the right, with no steam. A small stack of books and a fountain pen. The near edge of the desk runs across the bottom of the image.

Colors: warm cream, beige, muted brown, dark brown and a soft sage green, matching #EFE2CC, #C7B09B, #87766D, #51443F, #9BA78B.

Framing: some screens will crop the edges. Keep her face, hands, the book, the mug and the window inside the central area (the middle 85% of the width and the middle 65% of the height). Put only room details near the outer edges.

Avoid: changes to the approved hairstyle, face, clothing or body; exaggerated expressions or poses; extreme deformation or chibi style; unnatural hands, fingers or anatomy; oversaturated colors, strong glow or flashy effects; any text, logos, watermarks or UI; a style different from the approved reference; camera movement, zoom or composition changes not specified here; other people.
```

## Claude のメモ
- 英文の前半は仕様書 §11.2 の全文と、§11.3 のうち人物の同一性の2段（そのまま）。§11.3 の「指定した所以外を変えない」の段は差分用なので、新しい構図のこの絵には入れていない。Avoid は §11.4 の英訳に「ほかの人」を足したもの
- 飲み物は、§18 の「コーヒーの湯気」ではなく、§3 の好物と §20 の場面に合わせてミルクティー（12/1 しょーくん OK）
- しょーくんが OK したら、この絵を元に編集で切り分ける：人のいない部屋（窓ガラスは緑）・人だけ（ほかは緑）・窓の外（春の昼・夜）。机の手前と窓わくは Claude が部屋の絵から切り出す（Codex は使わない）
- 絵コンテは名前・眼鏡・人物がちがうので Codex に渡さない

## Claude の確認（ここは依頼したチャットが書く）
- 12/1 合格（1回目・PR #403・しょーくん OK）。人物は参考の絵と同じ・手指よし・人と UI なし。本の背表紙に読めない小さな線があるのは気にしない
- マグが安全な枠より下にはみ出し、細長いスマホでは下半分が切れる → 切り分けでマグを別の部品にし、少し奥に置きなおす
- 切り分けの元の絵として `sources/otomo/ch01-spring-kv.png` に置いた（out の絵と同じ）
