# しおり・新しい設定画 案C おとなっぽい（見た目の作り直し・しょーくんが3案から選ぶ）

状態：済
依頼日：2026-12-02
依頼したチャット：【otomo】
やり方：新しく描く
元の絵：なし
参考の絵：なし（見た目を作り直すので、いまの設定画は渡さない）
大きさ：1024×1536
背景：無地の緑 #00FF00
年齢区分：全年齢
保存先：`out/otomo/ch01-design-c.png`
ブランチ：`art/otomo-ch01-design-c`（描きなおしは `-2`・`-3` と新しい名前に）
点検：24歳の自然な大人の女性・こげ茶のショートボブ（あごより少し下のボブ・深めの横分け・片側を耳にかける・切れ長の静かな目・大人びた顔立ち）・自然な茶色の瞳・眼鏡なし・生成りのケーブル編みカーディガンと暗い色のインナー／腰から上・正面・頭はまっすぐ・こちらを見て口を閉じたうすいほほえみ／光は正面からのやわらかい一様な光（窓の光・うしろからの光・髪のふちが光る・片側だけ明るい、がない）／髪の外の形がすっきりして、はみ出した細い毛がない／前髪・横の髪・うしろの髪の形が分かれて見える／背景は無地の緑で影や床がない／文字・ロゴ・ほかの人・コマ割りがない／手と指がくずれていない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH01_DESIGN_C
- ASSET_TYPE：キャラクター（設定画。§13 の2「設定画」・作り直しの3案）
- CHARACTER_ID：CH01（朝倉しおり）
- REFERENCE_FILES：なし（仕様書 §3 のプロフィールと §9.1 の方針から新しく描く）
- BASE_POSE：腰から上・正面に立つ・頭はまっすぐ・腕は自然に下ろす
- REQUESTED_CHANGE：新しく描く（あごより少し下のボブ・深めの横分け・片側を耳にかける・切れ長の静かな目・大人びた顔立ち）
- LOCKED_AREAS：なし（新しく描く）。仕様書 §3 の外見・衣装・配色は守る
- CAMERA：正面・人の目の高さ・腰から上
- LIGHTING：正面からのやわらかい一様な光（くもりの日の室内のよう）。窓の光・うしろからの光・ふちの光・片側だけの光はなし（時間ごとの光はゲームの中で Claude が足す）
- OUTPUT_SIZE：1024×1536
- TRANSPARENCY：なし（無地の緑 #00FF00。Claude が切り抜く）
- ANCHOR：頭・髪・両肩が、まわりに余白を残して絵の中に入る
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch01-design-c.png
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

This image is a character design sheet for a new original character. Portrait image, 1024x1536.

Character: a calm, gentle Japanese woman, 24 years old, 156 cm tall, a freelance book proofreader. Natural adult proportions and a natural adult face; eyes of natural size, not oversized. A quiet, reassuring presence, the kind of person you might pass on the street. She wears a cream, off-white cable-knit cardigan over a plain dark top. No glasses. No other accessories.

Pose: upper body from the waist up, standing straight and facing the viewer directly, head straight and level (not tilted, not turned), shoulders relaxed, arms resting naturally at her sides. She looks straight at the viewer with a faint, soft closed-lip smile. Her whole head, hair and both shoulders are fully inside the image with empty space around them.

Lighting for this sheet: soft, even, neutral ambient light from the front, like a bright overcast day indoors. No backlight, no rim light, no light coming from one side, no sunlight, no glow on the edges of her hair or clothes, no strong cast shadows. Light and shadow on her are gentle and the same on the left and right.

Hair rendering: the hair is drawn as clean, smooth, well-defined locks with a crisp, clean outer silhouette. No stray flyaway hairs, no single loose strands or thin wisps sticking out from the silhouette. Fine strand detail only inside the locks. The bangs, the side locks and the back hair are clearly separate shapes.

Background: a completely flat, plain, solid pure green (#00FF00) background, with no texture, no gradient, no shadow, no floor and no props.

Colors: warm cream, beige, muted brown, dark brown and a soft sage green, matching #EFE2CC, #C7B09B, #87766D, #51443F, #9BA78B.

Hair: a dark brown short bob falling just below the chin, with a deep side part. On her left side the hair is neatly tucked behind her ear, showing the ear; on the other side it falls smoothly along her cheek. Long side-swept bangs. Face: a softly defined, mature face with quiet almond-shaped eyes of natural brown and calm eyebrows. The overall impression is quiet, thoughtful and gentle.

Avoid: idol costumes, flashy hair colors or decorations, exaggerated cute or moe features, oversized eyes, childlike proportions; exaggerated expressions or poses; extreme deformation or chibi style; unnatural hands, fingers or anatomy; oversaturated colors, strong glow or flashy effects; any text, labels, logos, watermarks or UI; multiple views or panels; other people.
```

## Claude のメモ
- 12/2 しょーくん「もう一回キャラクター作り直そっか」「全然別人になってもいい」「設定だけは見てね」「次はパーツも動く前提で」：名前・性格・台本はしおりのまま、見た目だけ作り直す。3案（A やわらかい・B きちんと・C おとなっぽい）からしょーくんが選ぶ
- いまの絵は、窓の光がうしろから髪のふちに描きこまれていて、時間で光が変わると毛先が浮いた・夜はふちがギザギザになった → 光は正面の一様な光で描いてもらい、時間ごとの光（窓の光・ふちの光・夜の明かり）は Claude がゲームの中で足す
- はみ出した細い毛を描かない・前髪と横とうしろの髪を分かれた形に＝あとで「顔・髪・首」のパーツに分けて動かす（しょーくんが選んだ動き：まばたき・目線・口・呼吸・髪のゆれ・首のかたむき）
- 選ばれた案で、次に「机で本を読む基準ポーズ」（いまの部屋の絵に合わせる・同じ光・緑の背景）を頼む。承認のあとでパーツと差分
- こはる（栗色のまとめ髪）・あおい（肩までのウェーブ）と髪型が重ならないように、3案ともショートボブの中で変える

## Claude の確認（ここは依頼したチャットが書く）
- 12/2 届いた（PR #431）。点検は合格だが、しょーくん「流石に変わりすぎ・証明写真みたい」→ 見送り。前のしおりの顔のまま完成画面を描きなおす（ch01-spring-kv2.md）
