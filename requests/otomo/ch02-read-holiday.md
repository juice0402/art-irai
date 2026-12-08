# こはる・描く：休みの日の服（くすんだピンクのニット・ポニーテール）

状態：依頼中
依頼日：2026-12-09
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch02-read-base.png`（承認済みの基準ポーズ（顔・手・本はこのまま））
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00（元の絵のまま）
年齢区分：全年齢
保存先：`out/otomo/ch02-read-holiday.png`
ブランチ：`art/otomo-ch02-read-holiday`（描きなおしは `-2`・`-3` と新しい名前に）
点検：顔・目・表情・体の形・位置・大きさは元の絵と同じ／髪の毛束は頭から毛先までとちゅうで切れない・まとまった束の毛先・はみ出した細い1本毛がない／背景はかげのない緑だけ（ほほと首のよこも）／文字・ロゴがない／服はくすんだピンクの丸首ニット・フードとひもがない／髪はポニーテール

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH02_READ_HOLIDAY
- ASSET_TYPE：キャラクター（服の差分）
- CHARACTER_ID：CH02（こはる）
- REFERENCE_FILES：sources/otomo/ch02-read-base.png
- BASE_POSE：基準ポーズのまま
- REQUESTED_CHANGE：休みの日の服と髪型にする：服はくすんだピンクの丸首のニット（無地・やわらかい編み目）。髪はポニーテール（頭のうしろの高めの所で1つにまとめる）。前髪・顔・手・本はこのまま
- LOCKED_AREAS：顔・目・表情・体の形・位置・大きさ
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（人は正面からのやわらかい一様な光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch02-read-holiday.png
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

Look rules for every character image in this game (for the character only, these come before any lighting seen on the character in the reference images):
Light the character with soft, even, diffused light from the front, like gentle light bouncing around the room. No directional light from the window on the character: no rim light, no backlight, no glowing or bright golden or white edges on the hair, shoulders or clothing, and no light patches on the hair. The left and right sides of the hair are lit about equally, with soft natural shading. The light from the window is added later by the game.
Draw the hair as soft, gathered locks with soft layered tips. No single thin hairs or thin loops of hair floating away from the hair.
Keep a clean outline around the hair and the body, with no leftover background color at the edges.
Keep the same line quality, level of detail, color saturation and soft shading as the approved images of this game.

Keep her exact identity: the same face, facial structure, eye shape, eye colour, eyebrows, nose, mouth, expression, skin tone, apparent age and body proportions, in the same position and at the same size.

Edit this image. Change her clothing and her hairstyle for a relaxed day off. Replace the terracotta hoodie (including its hood and white drawstrings) and the white T-shirt with a soft, plain dusty-pink crew-neck knit sweater with a fine, cosy knit texture and long sleeves ending at the same place on her wrists. Remove the hood completely so nothing bunches behind her neck. Change her hair from the messy bun to a neat ponytail tied high at the back of her head with a plain dark hair tie; the ponytail is partly visible behind her head, and a few soft gathered locks frame her face on both sides. Keep her bangs the same, in the same warm medium-brown colour. Every lock is one continuous, solid shape from the head to its tip, ending in a softly tapered point made of a few gathered strands.

Keep her face, eyes, expression, ears, neck, hands, fingers and the held book or objects exactly as they are in this image, in the same position and size. Keep the outline of the shoulders and arms the same. Keep the same soft, even lighting on the character, with no rim light or glowing edges. Keep the background flat solid pure green (#00FF00), with no shadows or smudges on the green, and keep the body ending along the same straight line at the bottom. Same size 1536x1024, nothing moved.

Avoid: changes to the face, eyes, eyebrows, mouth, expression or body shape; thin stray single hairs; flyaway wisps; broken, interrupted, faded or semi-transparent locks; blurry or smudged hair edges; shadows or dark patches on the green background next to the cheeks and neck; rim light or glowing edges; logos, letters or symbols; a hood; a bun; a low or open neckline; red, brown or green sweater; patterns or text on the sweater; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch02-read-holiday.json`・種類 outfit＝服（人だけ・ほかは緑））
- 届いたら：`python3 tools/check/check_look.py person ch02-read-holiday --char ch02 --from ch02-read-base`（作品の基準 `art/standard.json` にそろっているか）
- 12/9 しょーくん「髪の毛や輪郭は動かすのをあきらめて服別に1枚絵にしよ」「お風呂上がりは髪を下ろした特別な髪型とかを追加すれば、より作り込まれている感じ」→ 服ごとに1枚の絵（single）で使う

## Claude の確認（ここは依頼したチャットが書く）
- まだ
