# こはる・描く基準ポーズ（人だけ。ほかは緑・完成画面 C から）

状態：済
依頼日：2026-12-03
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch02-spring-kv-c.png`（12/3 夜 Claude が選んだこはるの完成画面 C（しょーくんの OK は朝））
参考の絵：`sources/otomo/ch02_ref.png`（承認済みの設定画のこはるの列）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00
年齢区分：全年齢
保存先：`out/otomo/ch02-read-base.png`
ブランチ：`art/otomo-ch02-read-base`（描きなおしは `-2`・`-3` と新しい名前に）
点検：人（持ち物をふくむ）だけが元の絵と同じ位置・大きさ・形で残っている（重ねて交互に出しても動かない）／顔・髪・服・手が描きなおされていない／ほかは全部まっすぐな緑で、椅子も机も残っていない／体の下は元の絵の机のふちと同じ線で切れている／髪のふちに背景の色が残っていない／文字がない／手・ペン・タブレットの上の部分が元のまま残る（タブレットも机のふちの線で切れる）

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH02_READ_BASE
- ASSET_TYPE：キャラクター（基準ポーズ。§13 の5）
- CHARACTER_ID：CH02（）
- REFERENCE_FILES：sources/otomo/ch02-spring-kv-c.png・sources/otomo/ch02_ref.png
- BASE_POSE：元の絵のまま（机の向こうに座る）
- REQUESTED_CHANGE：人・ペン・タブレットの上の部分（机のふちより上）のほかを全部、緑 #00FF00 にする
- LOCKED_AREAS：人と持ち物のすべて（顔・瞳・髪・体・服・手・持ち物・位置・大きさ）
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（人は正面からのやわらかい一様な光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：1（瞬きの「開」）
- OUTPUT_PATH：out/otomo/ch02-read-base.png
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

Edit this image. Keep only the woman, together with the stylus in her right hand and the upper part of the black drawing tablet that her hands rest on, exactly as they are: the same position, size, pose, face, hair, hoodie, hands, stylus, tablet and lighting. Do not redraw, move, crop or resize her. The tablet ends along the same line as her body, at the far edge of the desk.

Replace everything else with flat solid pure green (#00FF00): the room, the wall, the window and the view outside, the chair behind the character, the desk and every object on it. The body is hidden below the top edge of the desk; end the body cleanly along that same line, with green below it. Keep the outline of the hair clean and smooth, exactly as in this image, with no leftover background color at the edges. Keep the soft, even lighting on the character exactly as it is. Same size 1536x1024, nothing moved.

Avoid: changes to the approved face, hairstyle, clothing or body; exaggerated expressions or poses; unnatural hands, fingers or anatomy; other people; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch02-read-base.json`・種類 person＝人だけ（基準ポーズ。ほかは緑））
- 届いたら：`python3 tools/check/check_look.py person ch02-read-base --char ch02`（作品の基準 `art/standard.json` にそろっているか）
- この層を Claude が顔・前髪・横の髪・うしろの髪・首のパーツに分ける（動き：まばたき・目線・口・呼吸・髪のゆれ・首のかたむき）
- タブレットはしおりの本と同じで人の層に入る。机のふちより下のタブレットと台は小物（bg02-props）

## Claude の確認（ここは依頼したチャットが書く）
- 12/3 受けとった。頭のはば 332・目の高さ 322・目のはば 158 は基準の中。体は 788 行で切れていた（机のふち 810）→ make_layers の person.extend_to で机のふちまでのばす（色は完成画面）。細い毛 1.23 はまとめ髪のおくれ毛（しょーくんに見てもらう）
