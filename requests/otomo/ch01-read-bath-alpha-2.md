# しおり・描きなおし：お風呂上がりの透明の絵（顔のまわりの前髪をいつもの服と同じに・ピンは横に）

状態：依頼中
依頼日：2026-12-09
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch01-read-bath-alpha.png`（いまのお風呂上がりの透明の絵（服・顔・手・本・体はこのまま））
参考の絵：`sources/otomo/ch01-read-spring-alpha.png`（いつもの服の透明の絵：前髪と目のまわりの毛の形・位置のお手本（表情の差分がこの形で作ってある））
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：本当の透明（PNG の RGBA・人の外はアルファ 0）。この依頼だけ AGENTS.md の緑の例外。市松模様・白・緑をぬらない
年齢区分：全年齢
保存先：`out/otomo/ch01-read-bath-alpha-2.png`
ブランチ：`art/otomo-ch01-read-bath-alpha-2`（描きなおしは `-2`・`-3` と新しい名前に）
点検：前髪と目のまわりの毛が参考の絵と同じ／ピンは頭の横／顔・服・手・本・位置・大きさはいまの絵と同じ／文字・ロゴがない／PNG にアルファがあり人の外はアルファ 0／前髪と目のまわりの毛が参考の絵と同じ／ピンは頭の横／服・顔・手・本・位置・大きさはいまの絵と同じ

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH01_READ_BATH_ALPHA_2
- ASSET_TYPE：キャラクター（服の差分）
- CHARACTER_ID：CH01（しおり）
- REFERENCE_FILES：sources/otomo/ch01-read-bath-alpha.png・sources/otomo/ch01-read-spring-alpha.png
- BASE_POSE：基準ポーズのまま
- REQUESTED_CHANGE：いまの絵のまま、顔のまわりの髪だけ直す：①前髪（おでこ・まゆの上）と、目と頬の横にかかる毛を、参考の絵（いつもの服）とまったく同じ形・位置・分け目にする②ヘアピン2本は、前髪ではなく頭の横（右の耳の上）の毛をとめる形にする。服・顔・目・口・手・本・体・位置・大きさは変えない。背景は本当の透明（RGBA）のまま
- LOCKED_AREAS：顔・目・まゆ・口・表情・服・手・本・体の形・位置・大きさ
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（人は正面からのやわらかい一様な光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：あり：本当のアルファチャンネル（RGBA の PNG）。色で描いた背景・市松模様はだめ
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch01-read-bath-alpha-2.png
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

Edit this image. Keep everything exactly as it is (her loungewear, face, eyes, eyebrows, mouth, arms, hands, fingers and the open book she is holding, in the same position, shape and size) and change only the hair around her face:

1. Make her fringe (over the forehead and the eyebrows) and the locks that fall beside her eyes and cheeks exactly the same as in the reference image: the same shape, length, position and parting, strand for strand. Nothing of the fringe is pinned back.

2. Keep the two hairpins, but move them to the side of her head above her right ear, holding back only some side hair, not the fringe.

Output it as a PNG file with a real alpha channel (RGBA): every pixel that is not part of the character and the book in her hands is fully transparent (alpha 0). Do not paint any background colour, white, grey, green or a checkerboard pattern; the transparency must be real transparency in the file. Do not draw the desk, the chair, the room or any shadow falling outside the character. Keep the hair outline and every lock tip clean and beautiful, softly anti-aliased against the transparency, with no fringe, no halo and no leftover background pixels.

Keep the same soft, even lighting on the character, with no rim light or glowing edges. Keep the same canvas size, 1536x1024, with nothing moved, so the character lines up exactly with the original image.

Avoid: a checkerboard pattern; a white, grey, green or any painted background; green or white fringes or a halo around the hair; leftover green pixels; a pinned-back fringe; a fringe or side locks different from the reference; hairpins on the fringe; a desk, a mug or any object other than the book in her hands; a chair, a floor or a room; a drop shadow; the body ending in a straight horizontal line; changes to the face, eyes, eyebrows, mouth, expression, clothes, hands, the book or the body shape; thin stray single hairs; broken, interrupted, faded or semi-transparent locks; logos, letters or symbols; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch01-read-bath-alpha-2.json`・種類 outfit＝服（人だけ・ほかは緑））
- 届いたら：`python3 tools/check/check_look.py person ch01-read-bath-alpha-2 --char ch01 --from ch01-read-bath-alpha`（作品の基準 `art/standard.json` にそろっているか）
- 12/9 15:59 しょーくん「しおりのお風呂上がりは直さなきゃダメ」：ピンで前髪を上げた形だと、原画の表情の差分（目のまわりの前髪）と合わず、目の横に原画の毛の線や暗いかたまり・前髪にすきまが出た → 前髪はいつもの服と同じにする
- この依頼も AGENTS.md の「背景は無地の緑」の例外（game-art-rule の「透明の背景」・12/9 司令塔）

## Claude の確認（ここは依頼したチャットが書く）
- まだ
