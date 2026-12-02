# しおり・春の午後の完成画面（描きなおし：髪のふちの光とはみ出す細い毛をなくす）

状態：済
依頼日：2026-12-02
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch01-spring-kv.png`
参考の絵：`sources/otomo/ch01_ref.png`（承認済みの設定画のしおりの列）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま（緑にしない。この依頼は完成画面）
年齢区分：全年齢
保存先：`out/otomo/ch01-spring-kv2.png`
ブランチ：`art/otomo-ch01-spring-kv2`（描きなおしは `-2`・`-3` と新しい名前に）
点検：顔・目・表情・頭の向き・ポーズ・手・本・服は元の絵と同じ人・同じ位置（重ねて交互に出しても動かない）／髪のふち・肩・カーディガンに窓からの光（光るふち・金色や白のふち・髪の上の光のまだら）がない／左右の髪と顔がだいたい同じ明るさ・色はあたたかいまま／髪の外の形がすっきりして、はみ出した細い毛・頭の左の細い毛のループ・頭の上や窓の前の毛がない／髪型・長さ・前髪・色は同じ／部屋・部屋の日なた・窓と外の景色・マグ・机は元の絵のまま／文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH01_SPRING_AFTERNOON_KV2
- ASSET_TYPE：背景＋キャラクター（完成画面の描きなおし。人の光と髪のふちだけ）
- CHARACTER_ID：CH01（朝倉しおり）
- REFERENCE_FILES：sources/otomo/ch01-spring-kv.png（元の絵）・sources/otomo/ch01_ref.png
- BASE_POSE：元の絵のまま（机の向こうに座り、両手で文庫本を持って読む）
- REQUESTED_CHANGE：人にあたる光を正面からのやわらかい一様な光に（窓からのふちの光をなくす）・髪の外の形をすっきり（はみ出した細い毛をなくす）
- LOCKED_AREAS：顔・目・表情・頭の向き・ポーズ・手・本・服・部屋・窓と外の景色・マグ・机
- CAMERA：元の絵と完全に同じ
- LIGHTING：人は正面からのやわらかい一様な光（窓の光は部屋の日なたにだけ残す）。時間ごとの光は Claude がゲームの中で足す
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch01-spring-kv2.png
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

Edit this image. Change only how the woman is lit and the outer edge of her hair. Lighting on her: soft, even, diffused indoor light falling on her from the front, like gentle light bouncing around the room. Remove the bright backlight and rim light from the window on her hair, her shoulders and her cardigan: no glowing outlines, no bright golden or white edges, no light patches on her hair. The left and right sides of her hair and face are lit about equally, with soft natural shading. Her colors stay warm and natural, the same palette as before. Hair edge: her short bob has a clean, smooth outer silhouette made of well-defined locks. Remove the loose flyaway strands, the thin loops of hair on the left side of her head, and the stray wisps around the top of her head and in front of the window. Keep her hairstyle, hair length, bangs and hair color. Keep everything else exactly the same: her face, eyes, expression, head angle, pose, hands, book, clothing, the room, the sunlight in the room, the window and the view outside, the mug and the desk. Same size 1536x1024, nothing moved.

Avoid: changes to the approved face, hairstyle, head angle, clothing, hands or body; exaggerated expressions or poses; glowing hair edges or rim light; loose flyaway hairs; any text, logos, watermarks or UI; a style different from the original image; camera movement, zoom or composition changes.
```

## Claude のメモ
- 12/2 17:01 しょーくん「どうしてもギザギザが残る・作り直そう」「特定の方向からの光を受けていない絵にして、あとから足す」→ 設定画3案（#431〜#433）は「変わりすぎ・証明写真みたい」→ **前のしおりの顔のまま**、前の完成画面の雰囲気で描きなおす（この依頼）
- いまの絵は窓の光がうしろから髪のふちに描きこまれていて、時間で光が変わると毛先が浮き、夜はふちがギザギザになった。人の光は一様にして、窓の光・ふちの光・夜の明かりは Claude がゲームの中で足す
- しょーくんの OK のあと、この絵を元の絵にして「人だけ（ほかは緑）」を頼み、顔・前髪・横の髪・うしろの髪・首のパーツに分ける（動き：まばたき・目線・口・呼吸・髪のゆれ・首のかたむき）。瞬き・表情・服もこの絵から頼みなおす
- 部屋・窓・マグの層はいまのまま使う（位置が同じなら合う）

## Claude の確認（ここは依頼したチャットが書く）
- 12/2 届いた（1回目・PR #435）。顔・ポーズ・部屋の位置はずれなし（0px）・ふちの光とはみ出す毛は消えた。しょーくん「髪をもう少し軽く」→ kv3a・kv3b で頼みなおし。元の絵として `sources/otomo/ch01-spring-kv2.png` に置いた
