# しおり・春の午後の完成画面（髪を軽く）B：描きなおした完成画面から（髪を少し軽く・毛先にやわらかい動き）

状態：済
依頼日：2026-12-02
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch01-spring-kv2.png`（描きなおした完成画面（ch01-spring-kv2））
参考の絵：`sources/otomo/ch01_ref.png`（承認済みの設定画のしおりの列）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま（緑にしない。この依頼は完成画面）
年齢区分：全年齢
保存先：`out/otomo/ch01-spring-kv3b.png`
ブランチ：`art/otomo-ch01-spring-kv3b`（描きなおしは `-2`・`-3` と新しい名前に）
点検：髪が元の絵（kv2）より軽く、ふんわりして見える（丸くて重い形でない）・毛先がやわらかい束で少し動きがある／はみ出した1本1本の細い毛・光るふちはないまま／髪型・長さ・前髪・色は同じ／顔・表情・ポーズ・手・本・服・部屋・マグ・机は元の絵と同じ位置／文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH01_SPRING_AFTERNOON_KV3B
- ASSET_TYPE：背景＋キャラクター（完成画面の描きなおし。人の光と髪だけ）
- CHARACTER_ID：CH01（朝倉しおり）
- REFERENCE_FILES：sources/otomo/ch01-spring-kv2.png（元の絵）・sources/otomo/ch01_ref.png
- BASE_POSE：元の絵のまま（机の向こうに座り、両手で文庫本を持って読む）
- REQUESTED_CHANGE：髪のボリュームを少しおさえて軽く・毛先にやわらかい束の動き（前の絵の形に近く）。光と、はみ出した細い毛がないのはそのまま
- LOCKED_AREAS：顔・目・表情・頭の向き・ポーズ・手・本・服・部屋・窓と外の景色・マグ・机
- CAMERA：元の絵と完全に同じ
- LIGHTING：人は正面からのやわらかい一様な光（窓の光は部屋の日なたにだけ残す）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch01-spring-kv3b.png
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

Edit this image. Change only her hair volume and the ends of her hair. Make her short bob look lighter and airier: slightly less volume around the sides and the bottom, so it is not round or heavy. Give the ends of the hair a soft, natural movement with a few gently separated locks that curve slightly inward and outward, like a soft layered bob. Each lock is a clean, well-defined shape; no single thin hairs floating away from the hair, no glowing edges. Keep the same soft, even lighting on her, the same hairstyle, hair length, bangs and hair color. Keep everything else exactly the same: her face, eyes, expression, head angle, pose, hands, book, clothing, the room, the sunlight in the room, the window and the view outside, the mug and the desk. Same size 1536x1024, nothing moved.

Avoid: changes to the approved face, hairstyle, head angle, clothing, hands or body; exaggerated expressions or poses; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the original image; camera movement, zoom or composition changes.
```

## Claude のメモ
- 12/2 kv2（PR #435）は、ふちの光とはみ出す毛は消えたが、しょーくん「髪をもう少し軽く」（丸くて重く見えた）→ 2通り（A＝前の絵から、毛先の束は残して1本の毛だけ消す／B＝kv2 から髪を軽く）で頼んで、しょーくんが選ぶ
- 選ばれた絵から「人だけ（ほかは緑）」を頼み、顔・前髪・横の髪・うしろの髪・首のパーツに分ける

## Claude の確認（ここは依頼したチャットが書く）
- 12/2 届いた（1回目・PR #437）。顔・ポーズ・部屋の位置はずれなし（0px）・ふちの光と浮いた細い毛なし。しょーくんは A を選んだので見送り（12/2）
