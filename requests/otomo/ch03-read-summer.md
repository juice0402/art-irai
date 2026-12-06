# あおい・ノートPC：夏の服（人だけ・ほかは緑）（基準ポーズから）

状態：済
依頼日：2026-12-06
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch03-read-base-4bc.png`（承認済みの基準ポーズ（細い毛を Claude が消した版））
参考の絵：`sources/otomo/ch03_ref.png`（承認済みの設定画のあおいの列）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00（元の絵のまま）
年齢区分：全年齢
保存先：`out/otomo/ch03-read-summer.png`
ブランチ：`art/otomo-ch03-read-summer`（描きなおしは `-2`・`-3` と新しい名前に）
点検：服のほかは元の絵と同じ（顔・あご・髪・手・持ち物・位置・大きさ）／首まわり・袖口が自然／体の下は元の絵と同じまっすぐな線で切れている／背景はまっすぐな緑のまま／服や髪のふちに光るふちがない／文字がない／首から上（顔・髪・ヘッドホン）とノートPC が元の絵のまま動いていない／えりのうしろと毛先に緑が残っていない／胸もとはおおわれて強調していない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH03_READ_SUMMER
- ASSET_TYPE：キャラクター（服の差分）
- CHARACTER_ID：CH03（あおい）
- REFERENCE_FILES：sources/otomo/ch03-read-base-4bc.png・sources/otomo/ch03_ref.png
- BASE_POSE：基準ポーズのまま
- REQUESTED_CHANGE：服だけを夏の白いリネンシャツ（ゆったりした半そで・えりつき・ボタンは上までとめる）にする
- LOCKED_AREAS：顔・目・表情・髪・手・指・持ち物・体の形・位置・大きさ
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（人は正面からのやわらかい一様な光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch03-read-summer.png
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

Edit this image. Change only her clothing: replace the navy rib-knit crew-neck sweater and the open slate-blue overshirt with a relaxed, slightly loose short-sleeved white linen button-up shirt with a soft collar, buttoned all the way up to a neat, modest neckline. The linen has a light, natural texture with soft folds. The short sleeves end above her elbows, and her arms continue naturally to the same place behind the laptop. Keep her face, expression, hair, the black over-ear headphones resting around her neck, her pose, her place behind the same silver laptop with the penguin sticker, her hands hidden behind it, and the flat green background exactly as they are. Her fuller adult bust stays fully covered and modest, with a relaxed, not tight fit; nothing is emphasized. Keep the soft, even frontal lighting with no light from one side. Neat clean outlines with no stray thin hairs.

Keep everything except the clothing exactly the same: face, eyes, expression, hair, hands, fingers, held objects, position and size. Keep the outline of the shoulders and arms the same. Keep the same soft, even lighting on the character, with no rim light or glowing edges. Keep the background flat solid pure green (#00FF00), and keep the body ending along the same straight line at the bottom. Same size 1536x1024, nothing moved.

Avoid: changes to the face, eyes, expression, hairstyle, hands, fingers or body shape; revealing clothing; patterns with letters, characters or symbols; a low or open neckline; bare shoulders; sleeveless; tight clothes; emphasized chest; a hood; green clothes; changes to the face, hair, headphones or laptop; light from one side; text; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch03-read-summer.json`・種類 outfit＝服（人だけ・ほかは緑））
- 届いたら：`python3 tools/check/check_look.py person ch03-read-summer --char ch03 --from ch03-read-base-4bc`（作品の基準 `art/standard.json` にそろっているか）
- 夏の昼の服。12/6 しょーくんが2案から「白のリネンシャツ」（暑がりで涼しげ）
- 取りこむときは below（首の行）を測る・ヘッドホンは motion の still・夜の版は Claude が作る

## Claude の確認（ここは依頼したチャットが書く）
- まだ
- 12/6 取りこみ：合格（冬の窓：カメラ 0.25〜0.5px・色の濃さ -43%＝しおりの冬と同じ／夏の服：首から上のずれ 0.5px・しょーくんの OK 待ち）。otomo-game の chars/ch03
