# あおい・仕事の基準ポーズ 2（人だけ。髪と顔を設定画どおりに描きなおす）

状態：依頼中
依頼日：2026-12-04
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch03-read-base.png`（12/4 の人だけの絵（体・服・ヘッドホン・PC・位置はこのまま使う））
参考の絵：`sources/otomo/ch03_ref.png`（承認済みの設定画のあおいの列）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00
年齢区分：全年齢
保存先：`out/otomo/ch03-read-base-2.png`
ブランチ：`art/otomo-ch03-read-base-2`（描きなおしは `-2`・`-3` と新しい名前に）
点検：人（持ち物をふくむ）だけが元の絵と同じ位置・大きさ・形で残っている（重ねて交互に出しても動かない）／顔・髪・服・手が描きなおされていない／ほかは全部まっすぐな緑で、椅子も机も残っていない／体の下は元の絵の机のふちと同じ線で切れている／髪のふちに背景の色が残っていない／文字がない／髪：肩までで毛先がゆるく波打つ・横分けで前髪を横に流す（まっすぐの前髪ではない）・右がわを耳にかけて耳とイヤリングが見える／顔：しおりより大人っぽく、落ち着いた少し細めの目／体・服・ヘッドホン・PC は元のまま・位置と大きさも同じ／まわりは緑・細い毛なし・光の向きなし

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
- REFERENCE_FILES：sources/otomo/ch03-read-base.png・sources/otomo/ch03_ref.png
- BASE_POSE：元の絵のまま（机の向こうに座る）
- REQUESTED_CHANGE：髪と顔だけを設定画のあおいに：肩までのゆるいウェーブ・横分けで前髪を横に流す・片方を耳にかけてイヤリングが見える・大人っぽく落ち着いた目と顔。体・服・ヘッドホン・PC・位置と大きさはそのまま
- LOCKED_AREAS：体の位置と大きさ・服・ヘッドホン・ノートPC・首と肩・腕
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（人は正面からのやわらかい一様な光）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：1（瞬きの「開」）
- OUTPUT_PATH：out/otomo/ch03-read-base-2.png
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

Edit this image. She is Kashiwagi Aoi from the second image (the approved character design sheet for her), but her face and hair here still look like a different character (a short bob with a straight-cut fringe and a young round face). Redraw only her hair and face to match the second image faithfully, keeping her head at the same position, size and angle. Hair: dark chocolate brown, shoulder-length with the ends resting on her shoulders, softly layered with gentle loose waves, parted on one side, with long side-swept bangs falling across her forehead instead of a straight-cut fringe; on the right side of the image the hair is tucked behind her ear, so that ear and a small earring show. Draw the hair as neat bundled strands with a clean, smooth outline and no stray thin hairs. Face: a calm, mature woman of 28, with a slightly longer, more defined face than now, calm almond-shaped grey-brown eyes a little narrower than now, and a gentle, faint smile, looking down at the laptop screen. Keep her clothes (the navy rib-knit sweater and the open slate-blue overshirt), the black headphones around her neck, the laptop, her neck, shoulders and arms exactly the same. Keep the soft, even frontal lighting with no light from one side.

Keep flat solid pure green (#00FF00) everywhere else, exactly as in this image. The body still ends cleanly along the same line at the bottom. Keep the outline of the new hair clean and smooth, with no leftover background color at the edges. Same size 1536x1024; her body, clothes, headphones and laptop are not moved.

Avoid: a straight-cut fringe; a short bob; a young round face; changes to her clothes, headphones, laptop, position or size; stray thin hairs; light from one side; other people; texta straight-cut fringe; a short bob; a young round face; changes to her clothes, headphones, laptop, position or size; stray thin hairs; light from one side; text; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch03-read-base-2.json`・種類 person＝人だけ（基準ポーズ。ほかは緑））
- 届いたら：`python3 tools/check/check_look.py person ch03-read-base-2 --char ch03`（作品の基準 `art/standard.json` にそろっているか）
- 届いたら check_look.py person ch03-read-base-2 --char ch03（頭の高さ・はば・目・光・細い毛）と、設定画の顔とならべて見る
- OK のあと完成画面 B4 の顔も合わせるかは、しょーくんに聞く（ゲームでは部屋だけと人だけを使うので、B4 は部屋とカメラの正本のまま）

## Claude の確認（ここは依頼したチャットが書く）
- まだ
