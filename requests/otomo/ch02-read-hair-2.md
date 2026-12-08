# こはる・描く：服と体だけ緑（顔・首・髪は残す・横の毛束は切れない・毛先はまとまった束）

状態：済
依頼日：2026-12-08
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch02-read-base.png`（承認済みの基準ポーズ（この絵の髪だけを残す））
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00（元の絵のまま）
年齢区分：全年齢
保存先：`out/otomo/ch02-read-hair-2.png`
ブランチ：`art/otomo-ch02-read-hair-2`（描きなおしは `-2`・`-3` と新しい名前に）
点検：顔・目・表情・耳・首・前髪と頭の髪は元の絵と同じ（位置・大きさ・色）／服・フード・ひも・Tシャツ・肩・腕・手・本は全部緑／横の長い毛束は頭から毛先までとちゅうで切れない・うすくならない／毛先はまとまった束でとがる・はみ出した細い1本毛やうすいもやがない／首と毛束のあいだ（フードがあった所）は緑／髪のふちに光るふちや緑のにじみがない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH02_READ_HAIR
- ASSET_TYPE：キャラクター（髪のパーツの元・ほかの服の毛束に使う）
- CHARACTER_ID：CH02（こはる）
- REFERENCE_FILES：sources/otomo/ch02-read-base.png
- BASE_POSE：基準ポーズの髪のまま（位置と大きさ）
- REQUESTED_CHANGE：服（パーカー・フード・ひも・Tシャツ）と肩・腕・手・本だけを緑にする。顔・目・表情・耳・首・髪はこのまま（色も同じ茶色）。フードの前にあった横の長い毛束は同じ所・同じ長さのまま緑の前にたれ、頭から毛先までとちゅうで切れない形に描きなおし、毛先はまとまった束でとがらせる
- LOCKED_AREAS：顔・目・表情・耳・首・前髪と頭の髪の形・位置・大きさ・髪の色
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（人は正面からのやわらかい一様な光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch02-read-hair-2.png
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

Look rules for every character image in this game (for the character only, these come before any lighting seen on the character in the reference images):
Light the character with soft, even, diffused light from the front, like gentle light bouncing around the room. No directional light from the window on the character: no rim light, no backlight, no glowing or bright golden or white edges on the hair, shoulders or clothing, and no light patches on the hair. The left and right sides of the hair are lit about equally, with soft natural shading. The light from the window is added later by the game.
Draw the hair as soft, gathered locks with soft layered tips. No single thin hairs or thin loops of hair floating away from the hair.
Keep a clean outline around the hair and the body, with no leftover background color at the edges.
Keep the same line quality, level of detail, color saturation and soft shading as the approved images of this game.

Edit this image. Remove only her clothing and her body below the neck: the terracotta hoodie with its hood and white drawstrings, the white T-shirt, her shoulders, arms, hands and the book all become flat solid pure green (#00FF00). Keep her face, eyes, expression, ears, neck, bangs and the hair on her head exactly as they are, in the same position and at the same size, with exactly the same warm medium brown hair colour (not more orange or red). Her neck simply ends at the green where the collar used to be. The long side locks that hang down beside her face and neck and onto her shoulders on both sides stay in the same place and at the same length, but now hang in front of the flat green instead of the hood. Redraw only these hanging locks so that each one is one continuous, solid shape from the head all the way down to its tip, with no gaps, breaks, missing pieces or faded parts along its length, and ends in a clean, softly tapered point made of a few gathered strands, with a crisp, smooth edge against the green. Between her neck and the locks, where the hood used to be, there is only flat green. No single thin stray hairs, no flyaway strands, no loose wisps floating away from the locks, and no blurry, smudged or semi-transparent hair edges.

Keep her face, eyes, expression, ears, neck and the hair on her head exactly the same, in the same position and at the same size, with exactly the same hair colour. Keep the background and every removed area flat solid pure green (#00FF00), with no shadows, gradients or texture on the green. Same size 1536x1024, nothing moved.

Avoid: any clothing, hood, drawstrings, collar, shoulders, arms, hands or book left in the image; a changed face, eyes, expression or bangs; a more orange or red hair colour; longer, shorter or moved locks; thin stray single hairs; flyaway wisps; broken, interrupted, faded or semi-transparent locks; blurry or smudged hair edges; rim light or glowing edges on the hair; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch02-read-hair-2.json`・種類 outfit＝服（人だけ・ほかは緑））
- 届いたら：`python3 tools/check/check_look.py person ch02-read-hair-2 --char ch02 --from ch02-read-base`（作品の基準 `art/standard.json` にそろっているか）
- 12/8 1回目（ch02-read-hair・#585）は不合格：顔を消したので髪の位置の手がかりがなくなり、前髪が目までかぶった・横の毛が長くなった・色がオレンジ寄り（ふちはきれいだった）→ 顔と首は残して服と体だけ緑に
- 12/8 しょーくん「完璧に原画通りじゃなくても全然OK」「切れてたりギザギザを無くすことを優先」「Codexに頼んでしっかり直して」：いつもの服でない服で、原画ではフードの前にあった毛束が、あごの下と首の横で切れて見える（コードでは原画の毛とフードの色を分けられない）→ 髪だけのパーツを作り、ほかの服の上にのせる
- 合格なら、しおりも同じ頼み方で（ボブの毛先の下の灰色のすじ）

## Claude の確認（ここは依頼したチャットが書く）
- 12/8 合格（#587）：顔と髪の位置は原画とずれ 0。ほほの下に緑のまざったかげが残る → 服ごとの描きなおしの見本に使う（ch02-read-<服>-hair）
