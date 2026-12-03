# こはる・春の午後の完成画面 B（こはるのアトリエ・カメラは ch01 の完成画面のまま）

状態：済
依頼日：2026-12-03
依頼したチャット：【otomo】
やり方：編集（カメラ・机のふちの線・窓の場所・人の大きさと位置は元の絵のまま、部屋と人を描きかえる）
元の絵：`sources/otomo/ch01-spring-kv3a.png`（承認済みの ch01 の完成画面（カメラ・机の線・窓の場所・人の大きさの正本））
参考の絵：`sources/otomo/ch02_ref.png`（承認済みの設定画のこはるの列）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま（緑にしない。完成画面）
年齢区分：全年齢
保存先：`out/otomo/ch02-spring-kv-b.png`
ブランチ：`art/otomo-ch02-spring-kv-b`（描きなおしは `-2`・`-3` と新しい名前に）
点検：カメラ・目の高さ・机のふちの線・窓の場所と大きさが元の絵と同じ／人の頭の高さ・はば・目の高さが元の絵の人と同じくらい（standard.json の scale）／人は承認済みの設定画の顔・髪・体つき／人に窓からの光るふちがなく、はみ出した細い毛がない／部屋はそのキャラの部屋（仕様書 §3）／文字がない／こはるの顔・まとめ髪・テラコッタのパーカーが設定画どおり／しおりの物（本・カーディガン・しおりの部屋の本棚）が残っていない／絵や画面に文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH02_SPRING_AFTERNOON_KV_B
- ASSET_TYPE：背景＋キャラクター（完成画面）
- CHARACTER_ID：CH02（こはる）
- REFERENCE_FILES：sources/otomo/ch01-spring-kv3a.png・sources/otomo/ch02_ref.png
- BASE_POSE：机の向こうに座る（元の絵の人と同じ所・同じ距離・同じ目の高さ・同じ大きさ）
- REQUESTED_CHANGE：部屋をこはるのアトリエに、人をこはる（設定画どおり・液晶タブレットで絵を描く）に替える。カメラ・机のふちの線・右の窓の場所と大きさ・人の大きさと位置はそのまま
- LOCKED_AREAS：カメラ・目の高さ・構図・机の手前のふちの線（833 行）・窓の場所と大きさ（右）・人の大きさと位置
- CAMERA：元の絵と完全に同じ（目の高さ・一人称で座った目線）
- LIGHTING：部屋は右の窓からのやわらかい午後の光（日なたは部屋にだけ）。人は正面からのやわらかい一様な光（人の窓の光はゲームで足す）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし
- ANCHOR：元の絵と同じ座標。体の下は机のふち（833 行）
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch02-spring-kv-b.png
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

The person becomes Hinata Koharu from the second image (the approved character design sheet, middle column): a 22-year-old woman with chestnut-brown hair loosely gathered up in a messy bun, with a few soft side locks framing her face drawn as neat bundled strands, natural brown eyes, a bright and friendly face, wearing a terracotta pullover hoodie with white drawstrings. She sits behind the desk drawing on a pen display tablet that lies on the desk in front of her, holding a stylus in her right hand, her left hand resting lightly on the edge of the tablet, looking down at her drawing with a soft, happy, concentrated smile. Natural adult proportions, calm and natural, not exaggerated. The room becomes her small home atelier: warm, cozy and a little cluttered. Behind her, a large corkboard covered with rough sketches, color swatches and small illustrations; a wooden shelf and a small drawer cart hold jars of brushes and colored pencils, paint tubes, sketchbooks and art books; a small easel with a canvas, a potted plant and a floor cushion. On the desk: the pen display tablet, an open sketchbook, a pencil case, a few colored pencils and a mug of cafe au lait on the right. The window stays on the right with a sunny spring afternoon view of a quiet residential street with blossoming cherry trees; soft warm afternoon sunlight falls through it onto the wall and the desk. Colors: warm cream, terracotta, soft brown and muted olive green, natural and calm, not oversaturated. No text anywhere, also not on the sketches or the screen.

Keep the camera angle, the eye level and the composition exactly the same as in this image: the front edge of the desk is the same straight horizontal line across the image at the same height, the window stays on the right side in the same place and at the same size, and the character sits behind the desk at the same distance, with the same head size and the same head and eye height as the person in this image, the body hidden below the top edge of the desk along the same line. Same size 1536x1024.

Avoid: exaggerated expressions or poses; unnatural hands, fingers or anatomy; extreme stylization or chibi proportions; oversaturated colors; other people; any trace of the previous character; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch02-spring-kv-b.json`・種類 kv_room＝完成画面（新しいキャラ・新しい部屋））
- 届いたら：`python3 tools/check/check_look.py scene ch02-spring-kv-b --from ch01-spring-kv3a`（作品の基準 `art/standard.json` にそろっているか）
- 届いたら：机の線（833 行）・頭の高さとはば・目の高さを standard.json の scale と見る。部屋が新しいので check_look.py scene（目印）は使えない
- しょーくんが A か B を OK → 部屋だけ・窓の外だけ・人だけ（緑の背景）を頼む
- こはるの飲み物はひとまずカフェオレ（湯気がそのまま使える）。クリームソーダは緑で緑の背景とまざるので、あとで考える

## Claude の確認（ここは依頼したチャットが書く）
- 12/3 受けとった。机の線 832・窓の下わく 536・頭の高さは基準の中。しょーくんは見送り（窓の格子・つながっていないコード・イーゼルと花びんの遠近感・部屋がしおりと似ている）→ ch02-spring-kv-c・d で作りなおし
