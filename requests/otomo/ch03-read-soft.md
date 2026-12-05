# あおい・ノートPC：恋人のやわらかい目（こちらを見る・目と頬と口）

状態：済
依頼日：2026-12-05
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch03-read-base-4bc.png`（あおいの人だけの基準ポーズ 4B（細い毛を消した版・look.json の元））
参考の絵：`sources/otomo/ch03_ref.png`（承認済みの設定画のあおいの列）・`sources/otomo/ch03_face_ref.png`（設定画のあおいの顔のアップ）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま
年齢区分：全年齢
保存先：`out/otomo/ch03-read-soft.png`
ブランチ：`art/otomo-ch03-read-soft`（描きなおしは `-2`・`-3` と新しい名前に）
点検：変えるのは指定した所（目・口など）だけ／顔の輪郭・髪・眉・鼻・耳は元の絵と同じ位置と形（交互に出しても動かない）／背景は元の絵のまま／文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH03_READ_SOFT
- ASSET_TYPE：表情差分
- CHARACTER_ID：CH03（あおい）
- REFERENCE_FILES：sources/otomo/ch03-read-base-4bc.png・sources/otomo/ch03_ref.png・sources/otomo/ch03_face_ref.png
- BASE_POSE：基準ポーズのまま
- REQUESTED_CHANGE：目と頬と口：こちらを見るやわらかい目・少し温かいほほえみ・ごくうすい頬の赤み
- LOCKED_AREAS：顔の輪郭・眉・鼻・耳・髪・服・体・手・持ち物・背景（変えるのは指定した所だけ）
- CAMERA：基準画像と完全に同一
- LIGHTING：基準画像と同一
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：元の絵のまま
- ANCHOR：基準画像と同じ座標
- FRAME_INDEX：依頼のメモのとおり
- OUTPUT_PATH：out/otomo/ch03-read-soft.png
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

Maintain the approved camera angle, perspective, scale, pose anchor, lighting direction, line quality, and rendering style unless an explicitly requested change requires otherwise.

Modify only the specified parts of the reference image. Keep all unrelated areas unchanged.

Do not redesign, reinterpret, beautify, or restyle the character.

Look rules for every character image in this game (for the character only, these come before any lighting seen on the character in the reference images):
Light the character with soft, even, diffused light from the front, like gentle light bouncing around the room. No directional light from the window on the character: no rim light, no backlight, no glowing or bright golden or white edges on the hair, shoulders or clothing, and no light patches on the hair. The left and right sides of the hair are lit about equally, with soft natural shading. The light from the window is added later by the game.
Draw the hair as soft, gathered locks with soft layered tips. No single thin hairs or thin loops of hair floating away from the hair.
Keep a clean outline around the hair and the body, with no leftover background color at the edges.
Keep the same line quality, level of detail, color saturation and soft shading as the approved images of this game.

Edit this image. Change only her eyes, her cheeks and her mouth: she lifts her gaze from the laptop screen and looks straight at the viewer with gentle, relaxed eyes, very slightly narrowed with affection, her head still in the same position and angle. Her mouth forms a soft, warm, closed-lip smile, a little warmer than her usual calm smile. Add a very faint, natural pink blush on her cheeks, softly blended, with no lines or hatching. A calm, tender expression, not exaggerated. Keep everything else exactly the same: face shape, eyebrow shape, nose, head angle, side-swept bangs, hair, earring, navy knit sweater, open slate-blue overshirt, headphones around her neck, laptop and the green background.

Change only the parts named above. Keep the face outline, hair, eyebrows, nose, ears, clothing, hands, held objects and background exactly the same, in exactly the same position, so the two images can be swapped back and forth without anything else moving. Same size 1536x1024, nothing moved.

Avoid: changes to the face outline, hairstyle, clothing or body; exaggerated expressions; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch03-read-soft.json`・種類 expression＝表情・瞬き（顔の差分））
- 届いたら：`python3 tools/art/measure.py face ch03-read-soft`（作品の基準 `art/standard.json` にそろっているか）
- 届いたら measure.py face で目と口だけ使う（art-pipeline の「表情の差分」）
- 前髪が左の目に少しかかっている。目のまわりの前髪は KV のものだけ（eye_core）

## Claude の確認（ここは依頼したチャットが書く）
- 12/5 取りこみ：目と口だけ使う（otomo-game の chars/ch03/art.json の face.parts・PR #24）。faces 0
