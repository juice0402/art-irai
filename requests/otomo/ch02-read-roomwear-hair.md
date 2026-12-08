# こはる・描く：部屋着の服の髪だけ描きなおし（毛束は切れない・ほほの下は緑だけ）

状態：済
依頼日：2026-12-08
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch02-read-roomwear.png`（承認済みの部屋着の服（服・顔・手・本はこのまま））
参考の絵：`sources/otomo/ch02-read-hair-2.png`（髪だけの見本（この髪の形・位置・色にそろえる。服は見ない））
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00（元の絵のまま）
年齢区分：全年齢
保存先：`out/otomo/ch02-read-roomwear-hair.png`
ブランチ：`art/otomo-ch02-read-roomwear-hair`（描きなおしは `-2`・`-3` と新しい名前に）
点検：服のほかは元の絵と同じ（顔・あご・髪・手・持ち物・位置・大きさ）／首まわり・袖口が自然／体の下は元の絵と同じまっすぐな線で切れている／背景はまっすぐな緑のまま／服や髪のふちに光るふちがない／文字がない／髪は見本と同じ形・位置・色（前髪・横の毛束・頭の上）／毛束は頭から毛先までとちゅうで切れない・うすくならない・まとまった束の毛先／ほほ・あご・首と横の毛束のあいだは緑だけ（かげ・よごれ・毛のかけらがない）／顔・目・口・表情・耳・首・服・手・本は元の絵と同じ／はみ出した細い1本毛がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH02_READ_ROOMWEAR
- ASSET_TYPE：キャラクター（服の差分）
- CHARACTER_ID：CH02（こはる）
- REFERENCE_FILES：sources/otomo/ch02-read-roomwear.png・sources/otomo/ch02-read-hair-2.png
- BASE_POSE：基準ポーズのまま
- REQUESTED_CHANGE：髪だけを、見本の髪（ch02-read-hair-2）と同じ形・位置・色に描きなおす。毛束は頭から毛先までとちゅうで切れない。ほほ・あご・首と横の毛束のあいだ（もとはフードがあった所）は、かげのない緑だけ。顔・表情・服・手・本はこのまま
- LOCKED_AREAS：顔・目・表情・髪・手・指・持ち物・体の形・位置・大きさ
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（人は正面からのやわらかい一様な光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch02-read-roomwear-hair.png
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

Edit this image. Redraw only her hair so that it matches the hair in the hair reference image: the same bangs, the same hair on top and at the back of her head, and the same long side locks hanging down beside her face and neck on both sides, in the same position, length and the same warm medium-brown colour. Each lock is one continuous, solid shape from the head all the way down to its tip, with no gaps, breaks, missing pieces or faded parts, and ends in a clean, softly tapered point made of a few gathered strands. Where the long side locks fall in front of the pale-lavender fleece sweatshirt, they hang naturally in front of it. The space between her cheek, jaw and neck and the hanging side locks, where a hood used to be, is only the plain flat green (#00FF00) background: no shadows, smudges, dark patches or leftover bits of hair there. Keep her face, eyes, eyebrows, nose, mouth, expression, ears, neck, clothing, hands and the book exactly as they are in this image.

Keep everything except the clothing exactly the same: face, eyes, expression, hair, hands, fingers, held objects, position and size. Keep the outline of the shoulders and arms the same. Keep the same soft, even lighting on the character, with no rim light or glowing edges. Keep the background flat solid pure green (#00FF00), and keep the body ending along the same straight line at the bottom. Same size 1536x1024, nothing moved.

Avoid: changes to the face, eyes, expression, hairstyle, hands, fingers or body shape; revealing clothing; patterns with letters, characters or symbols; changes to the face, eyes, eyebrows, mouth, expression, ears, neck, clothing, hands or book; a hood; shadows, smudges or dark patches on the green next to her cheek and neck; thin stray single hairs; flyaway wisps; broken, interrupted, faded or semi-transparent locks; blurry or smudged hair edges; rim light or glowing edges on the hair; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch02-read-roomwear-hair.json`・種類 outfit＝服（人だけ・ほかは緑））
- 届いたら：`python3 tools/check/check_look.py person ch02-read-roomwear-hair --char ch02 --from ch02-read-roomwear`（作品の基準 `art/standard.json` にそろっているか）
- 12/8 17:05 しょーくん「なんで作り直してるのに まだ髪の毛が途切れてたり、別の色が残ってたりするの？」：原画の顔・Codex の髪・服の絵をつぎはぎすると、つぎ目が出る → 服ごとに1枚の絵（髪も服もいっしょに描く）にする
- 元の服の絵では、ほほの下（フードがあった所）に緑のまざった暗いかげが残っていた

## Claude の確認（ここは依頼したチャットが書く）
- 12/8 合格（ゲームの服ごとの1枚の絵に使う）
