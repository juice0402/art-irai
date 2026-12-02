# しおり・読む：冬の服（人だけ・ほかは緑）（描きなおした基準ポーズ2から）

状態：依頼中
依頼日：2026-12-02
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch01-read-base2.png`
参考の絵：`sources/otomo/ch01_ref.png`（承認済みの設定画のしおりの列）・`sources/otomo/ch01-spring-kv.png`（承認済みの完成画面・光の向き）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00（元の絵のまま）
年齢区分：全年齢
保存先：`out/otomo/ch01-read-winter2.png`
ブランチ：`art/otomo-ch01-read-winter2`（描きなおしは `-2`・`-3` と新しい名前に）
点検：服のほかは元の絵と同じ（顔・あご・髪・手・本・位置・大きさ）／タートルネックが首を自然にかくしていて、あごや髪の毛先にかかりすぎない／袖口は手首の同じ所（少しだけ手の甲にかかってもよい）／体の下は元の絵と同じまっすぐな線で切れている／背景はまっすぐな緑のまま／文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH01_READ_WINTER2
- ASSET_TYPE：キャラクター（服の差分・§13 の5。部屋着は 12/2 しょーくんの OK）
- CHARACTER_ID：CH01（朝倉しおり）
- REFERENCE_FILES：sources/otomo/ch01-read-base2.png・sources/otomo/ch01_ref.png・sources/otomo/ch01-spring-kv.png
- BASE_POSE：承認済みの読む基準ポーズ（元の絵のまま）
- REQUESTED_CHANGE：カーディガンと暗い T シャツを、冬の服（ふんわりしたくすんだローズ色のタートルネックの厚手のセーター・長袖）にかえる。首もとはセーターでかくれる（あごと髪はそのまま）
- LOCKED_AREAS：顔・目・表情・髪・手・指・本・位置・大きさ・体の下の切れ目・緑の背景
- CAMERA：元の絵と完全に同じ
- LIGHTING：元の絵と同じ
- OUTPUT_SIZE：1536×1024（元の絵と同じ）
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch01-read-winter2.png
- ACCEPTANCE_CRITERIA：元の絵と交互に表示しても、服のほかの位置や形の変化が分からないこと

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

1.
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

Edit this image. Change only her clothing: replace the cream cable-knit cardigan and the dark T-shirt with a cozy winter sweater: a soft, thick, dusty-rose turtleneck sweater with long sleeves and a gentle rib-knit texture. The turtleneck covers her neck naturally below her chin without covering her chin or the tips of her hair. The cuffs end at the same place on her wrists, perhaps slightly over the backs of her hands. Keep her pose and her hands holding the open book, and the outline of her shoulders and arms the same. Keep the same soft, even lighting on her as in this image, with no rim light or glowing edges. Keep everything else exactly the same: face, eyes, expression, hair, hands, fingers, book, position and size. Keep the background flat solid pure green (#00FF00), and keep her body ending along the same straight line at the bottom. Same size 1536x1024, nothing moved.

Avoid: changes to her face, eyes, expression, hairstyle, hands, fingers, book or body shape; a low or open neckline; bare shoulders; any text, logos, watermarks or UI; patterns with characters or symbols; a style different from the original image; camera movement, zoom or composition changes.
```

## Claude のメモ
- 冬の昼の服（季節の絵ができたら冬に着る・恋人になったら「お休みの日の服」にもえらべる）。首もとがかわるので、取りこむときは below を小さく
- 瞬き・表情の差分は顔だけなので、この服にもそのまま重ねる。夜の版は Claude が作る
- 12/2 しおりの絵を描きなおした（髪のふちの光とはみ出す細い毛をなくした完成画面 kv3a・人だけの基準ポーズ2）→ 服も基準ポーズ2から頼みなおし（前の服の絵は、首から下の髪の先が前の形のままだった）

## Claude の確認（ここは依頼したチャットが書く）
- まだ
