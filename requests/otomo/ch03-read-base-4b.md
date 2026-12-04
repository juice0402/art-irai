# あおい・仕事の基準ポーズ 4B（人だけ。顔・髪・体をまるごと描きなおす：もっと大人っぽくクールに）

状態：依頼中
依頼日：2026-12-04
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch03-read-base-3c.png`（12/4 の人だけ 3（カメラと机のうしろの位置だけ使う））
参考の絵：`sources/otomo/ch03_ref.png`（承認済みの設定画のあおいの列）・`sources/otomo/ch03_face_ref.png`（設定画のあおいの顔のアップ）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00
年齢区分：全年齢
保存先：`out/otomo/ch03-read-base-4b.png`
ブランチ：`art/otomo-ch03-read-base-4b`（描きなおしは `-2`・`-3` と新しい名前に）
点検：人（持ち物をふくむ）だけが元の絵と同じ位置・大きさ・形で残っている（重ねて交互に出しても動かない）／顔・髪・服・手が描きなおされていない／ほかは全部まっすぐな緑で、椅子も机も残っていない／体の下は元の絵の机のふちと同じ線で切れている／髪のふちに背景の色が残っていない／文字がない／しおり・こはると、顔と体つきがはっきりちがう（ならべて見る）／設定画のあおいに見える／頭は今より少し上（20px ほど）・肩はばが広い・胸は大きめでも服でおおわれて目立たない／ノートPC は同じ場所・手はかくれる／まわりは緑・細い毛なし・光の向きなし

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH03_READ_BASE
- ASSET_TYPE：キャラクター（基準ポーズ。§13 の5）
- CHARACTER_ID：CH03（）
- REFERENCE_FILES：sources/otomo/ch03-read-base-3c.png・sources/otomo/ch03_ref.png・sources/otomo/ch03_face_ref.png
- BASE_POSE：元の絵のまま（机の向こうに座る）
- REQUESTED_CHANGE：顔・髪・体をまるごと設定画のあおいに（もっと大人っぽくクールに）：面長・細めの目・こげ茶に近い暗い髪のウェーブ・168cm で少し高く座る・肩はばが広い・胸は大きめ（服でおおわれて目立たせない）。服のデザイン・ヘッドホン・ノートPC・カメラはそのまま
- LOCKED_AREAS：カメラ・机のうしろの場所・ノートPC
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（人は正面からのやわらかい一様な光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：1（瞬きの「開」）
- OUTPUT_PATH：out/otomo/ch03-read-base-4b.png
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

Edit this image. Redraw the whole woman as a clearly different person: Kashiwagi Aoi from the second and third images (the approved character design sheet and a close-up of her face), drawn a little cooler and more grown-up than the sheet. Do not keep the current face, eyes, hair or body; only keep the camera, her place behind the laptop and the overall size. Face: a composed, cool and quietly kind woman of 28 with a slim, longer face, a sharp jawline and a pointed chin, almond-shaped grey eyes with slightly lifted outer corners and long lower lashes, calm half-lowered lids, thin straight brows, a straight nose, and thin lips with only a hint of a smile; she looks down at the laptop screen, focused. Hair: very dark brown, almost black-brown, cool-toned with no reddish tint, voluminous and softly layered with loose waves, reaching her shoulders; parted on one side with long side-swept bangs that fall across her forehead and partly over one eye; on the right side of the image the hair is tucked behind her ear, showing the ear and a small earring. Neat bundled strands with a clean outline and no stray thin hairs. Body: she is 168 cm tall, clearly taller and more mature in build than now, so she sits a little taller: her head is about 20 pixels higher than now, with a longer neck, broader and straighter shoulders, and long slender arms. She has a noticeably fuller bust than now, natural and proportionate for an adult woman, fully covered by the high crew-neck knit and the overshirt; modest and not emphasized, no tight fit. Clothes stay the same design: a navy rib-knit crew-neck sweater with an open slate-blue cotton overshirt over it, and the black over-ear headphones resting around her neck. She still sits behind the same silver laptop (its plain back with the small penguin sticker) at the same size and position, with her hands hidden behind it. Keep the soft, even frontal lighting with no light from one side.

Keep flat solid pure green (#00FF00) everywhere else. The body ends cleanly along the same line at the bottom as now. Keep the outline of the hair clean and smooth, with no leftover background color at the edges. Same size 1536x1024; the laptop is not moved.

Avoid: the current face, eyes, hair or body; a round young face; big round eyes; reddish-brown hair; a short bob; a straight-cut fringe; a low or open neckline; tight clothes; emphasized chest; changes to the laptop; stray thin hairs; light from one side; text; other peoplethe current face, eyes, hair or body; a round young face; big round eyes; reddish-brown hair; a short bob; a straight-cut fringe; a low or open neckline; tight clothes; emphasized chest; changes to the laptop; stray thin hairs; light from one side; text; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch03-read-base-4b.json`・種類 person＝人だけ（基準ポーズ。ほかは緑））
- 届いたら：`python3 tools/check/check_look.py person ch03-read-base-4b --char ch03`（作品の基準 `art/standard.json` にそろっているか）
- 届いたら check_look.py person ch03-read-base-4b --char ch03 と、しおり・こはる・設定画の顔とならべて見る（いちばん大事）
- 頭が上がるので head_top・eye_y は ⚠️ になってよい（168cm で座高が高い）

## Claude の確認（ここは依頼したチャットが書く）
- まだ
