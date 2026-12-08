# こはる・描く：髪だけのパーツ（ほかは緑・毛束は切れない・毛先はまとまった束）

状態：済（不合格）
依頼日：2026-12-08
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch02-read-base.png`（承認済みの基準ポーズ（この絵の髪だけを残す））
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00（元の絵のまま）
年齢区分：全年齢
保存先：`out/otomo/ch02-read-hair.png`
ブランチ：`art/otomo-ch02-read-hair`（描きなおしは `-2`・`-3` と新しい名前に）
点検：髪のほか（顔・目・耳・首・肌・体・パーカー・フード・ひも・Tシャツ・手・本）は全部緑／毛束は頭から毛先までとちゅうで切れない・うすくならない／毛先はまとまった束でとがる・はみ出した細い1本毛やうすいもやがない／髪の位置と大きさは元の絵とほぼ同じ／髪のふちに光るふちや緑のにじみがない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH02_READ_HAIR
- ASSET_TYPE：キャラクター（髪のパーツ・どの服の上にものせる）
- CHARACTER_ID：CH02（こはる）
- REFERENCE_FILES：sources/otomo/ch02-read-base.png
- BASE_POSE：基準ポーズの髪のまま（位置と大きさ）
- REQUESTED_CHANGE：髪だけを残し、顔・耳・首・体・パーカー・フード・ひも・Tシャツ・手・本は全部緑にする。毛束は頭から毛先までつながった形に描きなおし、毛先はまとまった束でとがらせる（原画どおりでなくてよい・切れやギザギザがないことがいちばん）
- LOCKED_AREAS：髪の位置・大きさ・色・形のあらまし
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（人は正面からのやわらかい一様な光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch02-read-hair.png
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

Edit this image. Turn it into a hair-only layer of the same girl: keep only her hair, and make everything that is not hair flat solid pure green (#00FF00), including her face, eyes, ears, neck, skin, body, the terracotta hoodie with its hood and white drawstrings, the white T-shirt, her hands and the book. Keep her hairstyle, hair colour, position and size as in this image: the bangs, the hair on top of her head, the hair gathered at the back, and the long side locks that hang down beside her face, beside her neck and onto her shoulders on both sides. Where her face, neck, hood and clothes used to be, leave flat green; do not invent new hair there. Redraw every lock so that it is clean and unbroken: each lock is one continuous, solid shape from the head all the way down to its tip, with no gaps, breaks, missing pieces or faded parts along its length, including the long locks that used to lie in front of the hood. Each lock ends in a clean, softly tapered point made of a few gathered strands, with a crisp, smooth edge against the green. No single thin stray hairs, no flyaway strands, no loose wisps floating away from the locks, and no blurry, smudged or semi-transparent hair edges.

Keep the hair in the same position and at the same size as in this image, with the same hair colour. Keep the background and every area that is not hair flat solid pure green (#00FF00), with no shadows, gradients or texture on the green. Same size 1536x1024, nothing moved.

Avoid: any face, eyes, skin, ears, neck, body, clothing, hood, drawstrings, hands or book left in the image; new hair invented where the face or neck was; thin stray single hairs; flyaway wisps; broken, interrupted, faded or semi-transparent locks; blurry or smudged hair edges; rim light or glowing edges on the hair; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch02-read-hair.json`・種類 outfit＝服（人だけ・ほかは緑））
- 届いたら：`python3 tools/check/check_look.py person ch02-read-hair --char ch02 --from ch02-read-base`（作品の基準 `art/standard.json` にそろっているか）
- 12/8 しょーくん「完璧に原画通りじゃなくても全然OK」「切れてたりギザギザを無くすことを優先」「Codexに頼んでしっかり直して」：いつもの服でない服で、原画ではフードの前にあった毛束が、あごの下と首の横で切れて見える（コードでは原画の毛とフードの色を分けられない）→ 髪だけのパーツを作り、ほかの服の上にのせる
- 合格なら、しおりも同じ頼み方で（ボブの毛先の下の灰色のすじ）

## Claude の確認（ここは依頼したチャットが書く）
- 12/8 不合格（#585）：ふちはきれい。顔を消したので前髪が目までかぶり、横の毛が長く、色がオレンジ寄り → ch02-read-hair-2（顔と首は残して服と体だけ緑）
