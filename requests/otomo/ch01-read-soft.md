# しおり・読む：恋人のやわらかい目（こちらを見る・目と頬と口）

状態：済
依頼日：2026-12-02
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch01-spring-kv.png`
参考の絵：`sources/otomo/ch01_ref.png`（承認済みの設定画のしおりの列）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま（緑にしない）
年齢区分：全年齢
保存先：`out/otomo/ch01-read-soft.png`
ブランチ：`art/otomo-ch01-read-soft`（描きなおしは `-2`・`-3` と新しい名前に）
点検：顔の向き・頭・髪・本・手・体はそのままで、目だけを本からこちらに上げ、ふつうのほほえみより少しやわらかい（目が少し細い）／頬の赤みはごくうすく自然（線や斜線で描かない）／大げさな表情でない／目・頬・口のほかは元の絵と同じ（重ねて交互に出しても動かない）／文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH01_READ_SOFT
- ASSET_TYPE：表情差分（目・頬・口）
- CHARACTER_ID：CH01（朝倉しおり）
- REFERENCE_FILES：sources/otomo/ch01-spring-kv.png・sources/otomo/ch01_ref.png
- BASE_POSE：承認済みの読む基準ポーズ（元の絵のまま）
- REQUESTED_CHANGE：目を本からこちらへ上げ、少しだけ細めたやわらかい目に。口は閉じたままのあたたかいほほえみ。頬にごくうすい自然な赤み
- LOCKED_AREAS：顔の輪郭、眉の形、鼻、頭の向き、髪、衣装、身体、手、本、背景
- CAMERA：元の絵と完全に同じ
- LIGHTING：元の絵と同じ
- OUTPUT_SIZE：1536×1024（元の絵と同じ）
- TRANSPARENCY：なし（Claude が目・頬・口のまわりだけ切る）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch01-read-soft.png
- ACCEPTANCE_CRITERIA：元の絵と交互に表示しても、変える所のほかの位置や形の変化が分からないこと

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

Edit this image. Change only her eyes, her cheeks and her mouth: she lifts her gaze from the book and looks straight at the viewer with gentle, relaxed eyes, very slightly narrowed with affection, her head still in the same position and angle. Her mouth forms a soft, warm, closed-lip smile, a little warmer than a polite smile. Add a very faint, natural pink blush on her cheeks, softly blended, with no lines or hatching. A calm, tender expression, not exaggerated. Keep everything else exactly the same: face shape, eyebrow shape, nose, head angle, hair, clothing, hands, book, room and lighting. Same size 1536x1024, nothing moved.

Avoid: changes to the approved hairstyle, face shape, head angle, clothing, hands or body; exaggerated expressions or poses; any text, logos, watermarks or UI; a style different from the original image; camera movement, zoom or composition changes.
```

## Claude のメモ
- 恋人になってから、こちらを見るときの目（ふつうの「見てほほえむ」のかわり）。話すときの目にも使う（話す口と組み合わせる）
- Claude が目・頬・口のまわりを別々に切り、色を基準ポーズに合わせて重ねる。夜の版は Claude が作る

## Claude の確認（ここは依頼したチャットが書く）
- 12/2 合格（1回目・PR #421）。顔が左下に少しずれていた（眉・鼻で -4・+8 くらい）→ 眉のずれを目じり・目がしらにのせてうつし、目と頬・口の形のまわりだけ使った。輪郭・髪・眉は基準ポーズのまま
- 取りこみ：otomo-game の art/source/ と tools/art/make_layers.py（枝 koibito）
