# しおり・読む：こちらを見てほほえむ（目と口）

状態：済
依頼日：2026-12-01
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch01-spring-kv.png`
参考の絵：`sources/otomo/ch01_ref.png`（承認済みの設定画のしおりの列）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま（緑にしない）
年齢区分：全年齢
保存先：`out/otomo/ch01-read-look.png`
ブランチ：`art/otomo-ch01-read-look`（描きなおしは `-2`・`-3` と新しい名前に）
点検：顔の向き・頭・髪・本・手・体はそのままで、目だけを本からこちら（見る人）に上げ、口がやわらかくほほえんでいる（口は閉じたまま）／大げさな表情でない／目と口のほかは元の絵と同じ（重ねて交互に出しても、目と口のほかが動かない）／文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH01_READ_LOOK
- ASSET_TYPE：表情差分（目と口）
- CHARACTER_ID：CH01（朝倉しおり）
- REFERENCE_FILES：sources/otomo/ch01-spring-kv.png・sources/otomo/ch01_ref.png
- BASE_POSE：承認済みの読む基準ポーズ（元の絵のまま）
- REQUESTED_CHANGE：目を本からこちらへ上げ、口をやわらかいほほえみに（閉じたまま）
- LOCKED_AREAS：顔の輪郭、眉の形、鼻、頭の向き、髪、衣装、身体、手、本、背景
- CAMERA：元の絵と完全に同じ
- LIGHTING：元の絵と同じ
- OUTPUT_SIZE：1536×1024（元の絵と同じ）
- TRANSPARENCY：なし（Claude が目と口のまわりだけ切る）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし（ときどき出す表情）
- OUTPUT_PATH：out/otomo/ch01-read-look.png
- ACCEPTANCE_CRITERIA：元の絵と交互に表示しても、目と口のほかの位置や形の変化が分からないこと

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

Edit this image. Change only her eyes and her mouth: she lifts her gaze from the book and looks straight at the viewer, with her head still in the same position and angle, and her mouth forms a soft, warm, closed-lip smile. A calm and gentle expression, not exaggerated. Keep everything else exactly the same: face shape, eyebrow shape, nose, head angle, hair, clothing, hands, book, room and lighting. Same size 1536x1024, nothing moved.

Avoid: changes to the approved hairstyle, face shape, head angle, clothing, hands or body; exaggerated expressions or poses; any text, logos, watermarks or UI; a style different from the original image; camera movement, zoom or composition changes.
```

## Claude のメモ
- ときどき、本から目を上げてこちらを見る表情。話しかけるときの目にも使う
- Claude が目のまわりと口のまわりを別々に切り、色を基準ポーズに合わせて重ねる（話す口と組み合わせられるように）
- 編集なので、英文は §11.2＋§11.3 の全文＋編集の指示

## Claude の確認（ここは依頼したチャットが書く）
- 12/1 合格（1回目・PR #416）。目と口のほかはずれなし。前髪が少し描きなおされていたので、目のまわりのだ円と口のまわりだけを切り、色を基準ポーズに合わせて重ねた
- 取りこみ：otomo-game の art/source/ と tools/art/make_layers.py
