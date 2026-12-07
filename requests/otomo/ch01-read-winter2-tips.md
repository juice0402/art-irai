# しおり・読む：冬の服の描きなおし（髪は基準ポーズ2のまま・人だけ・ほかは緑）

状態：不合格（髪を描きなおされた・Codex には頼みなおさない）
依頼日：2026-12-08
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch01-read-base2.png`（承認済みの基準ポーズ2（髪はこの絵のまま））
参考の絵：`sources/otomo/ch01_ref.png`（承認済みの設定画のしおりの列）・`sources/otomo/ch01-read-winter2.png`（承認済みの冬の服（服の形と色だけ見る。髪は見ない））
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00（元の絵のまま）
年齢区分：全年齢
保存先：`out/otomo/ch01-read-winter2-tips.png`
ブランチ：`art/otomo-ch01-read-winter2-tips`（描きなおしは `-2`・`-3` と新しい名前に）
点検：服のほかは元の絵と同じ（顔・あご・髪・手・持ち物・位置・大きさ）／首まわり・袖口が自然／体の下は元の絵と同じまっすぐな線で切れている／背景はまっすぐな緑のまま／服や髪のふちに光るふちがない／文字がない／首から下の毛先（肩と首の両わきにかかるボブの毛先・はね）が元の絵と同じ所・同じ長さ・同じ形（check_look の「毛先の重なり」0.8 以上）／セーターは参考の冬の服と同じ色と形／タートルネックは毛先のうしろで首を自然にかくし、あごにかからない／袖口は手首の同じ所

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH01_READ_WINTER
- ASSET_TYPE：キャラクター（服の差分）
- CHARACTER_ID：CH01（しおり）
- REFERENCE_FILES：sources/otomo/ch01-read-base2.png・sources/otomo/ch01_ref.png・sources/otomo/ch01-read-winter2.png
- BASE_POSE：基準ポーズのまま
- REQUESTED_CHANGE：髪は元の絵のまま一本も動かさず、服だけを承認済みの冬のタートルネックのセーターにする（えりは毛先のうしろ）
- LOCKED_AREAS：顔・目・表情・髪・手・指・持ち物・体の形・位置・大きさ
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（人は正面からのやわらかい一様な光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch01-read-winter2-tips.png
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

Edit this image. Change only her clothing, and do not redraw her hair. Every lock of her bob must stay exactly where it is in this image: the same position, length and curve, with the same inward and outward flicks at the ends, above all the hair tips that rest beside her neck and on her shoulders on both sides. The new collar goes behind those hair tips, and the tips stay in front of it exactly as they are; wherever the old cardigan or T-shirt showed between the tips, show the new sweater instead. Do not shorten, lengthen, move, merge, split or add any lock. Replace the cream cable-knit cardigan and the dark T-shirt with the same sweater as in the reference image of her winter outfit (use that reference only for the sweater, never for the hair): a soft, thick, dusty-rose turtleneck sweater with long sleeves and a gentle rib-knit texture. The turtleneck covers her neck naturally below her chin, behind the hair tips, without covering her chin. The cuffs end at the same place on her wrists, perhaps slightly over the backs of her hands.

Keep everything except the clothing exactly the same: face, eyes, expression, hair, hands, fingers, held objects, position and size. Keep the outline of the shoulders and arms the same. Keep the same soft, even lighting on the character, with no rim light or glowing edges. Keep the background flat solid pure green (#00FF00), and keep the body ending along the same straight line at the bottom. Same size 1536x1024, nothing moved.

Avoid: changes to the face, eyes, expression, hairstyle, hands, fingers or body shape; revealing clothing; patterns with letters, characters or symbols; a low or open neckline; bare shoulders; redrawn, shortened, moved, merged or extra locks of hair; hair tips in different places than in this image; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch01-read-winter2-tips.json`・種類 outfit＝服（人だけ・ほかは緑））
- 届いたら：`python3 tools/check/check_look.py person ch01-read-winter2-tips --char ch01 --from ch01-read-base2`（作品の基準 `art/standard.json` にそろっているか）
- 12/8：前の冬の服（ch01-read-winter2）は毛先が元の絵とちがう所に描かれていて、ゲームで原画の毛とつなぐ所で毛が切れて見えた。毛先の重なり 0.15
- まず冬（こはる・しおり）の2枚でためす。よければ夏・秋・部屋着も同じ頼み方で

## Claude の確認（ここは依頼したチャットが書く）
- 12/8 不合格（PR #582）：髪を元の絵のまま残せず、毛先を描きなおされた（毛先の重なり 0.08・合格は 0.8 以上）。参考に入れた前の冬の服の髪に近い形になった。編集で頼むと毛先は毎回描きなおされるので、髪は元の絵、服は Codex の絵から取る合成を otomo-game でためす
