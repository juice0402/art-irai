# しおり・読む基準ポーズ2（人だけ。ほかは緑・描きなおした完成画面から）

状態：済
依頼日：2026-12-02
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch01-spring-kv3a.png`（12/2 描きなおして承認された完成画面）
参考の絵：`sources/otomo/ch01_ref.png`（承認済みの設定画のしおりの列）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00
年齢区分：全年齢
保存先：`out/otomo/ch01-read-base2.png`
ブランチ：`art/otomo-ch01-read-base2`（描きなおしは `-2`・`-3` と新しい名前に）
点検：しおり（本をふくむ）だけが元の絵と同じ位置・大きさ・形で残っている（重ねて交互に出しても動かない）／顔・髪・服・手・本が描きなおされていない／ほかは全部まっすぐな緑で、椅子も机も残っていない／体の下は元の絵の机のふちと同じ線で切れている／髪のふちに背景の色が残っていない／文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH01_READ_BASE2
- ASSET_TYPE：キャラクター（基準ポーズ。§13 の5）
- CHARACTER_ID：CH01（朝倉しおり）
- REFERENCE_FILES：sources/otomo/ch01-spring-kv3a.png・sources/otomo/ch01_ref.png
- BASE_POSE：机の向こうに座り、両手で文庫本を持って読む（元の絵のまま）
- REQUESTED_CHANGE：人と本のほかを全部、緑 #00FF00 にする
- LOCKED_AREAS：人と本のすべて（顔・瞳・髪・体・服・手・本・位置・大きさ）
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：1（瞬きの「開」）
- OUTPUT_PATH：out/otomo/ch01-read-base2.png
- ACCEPTANCE_CRITERIA：上の「点検」のとおり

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

Edit this image. Keep only the woman, together with the open book in her hands, exactly as she is: the same position, size, pose, face, hair, clothing, hands, book and lighting. Do not redraw, move, crop or resize her.

Replace everything else with flat solid pure green (#00FF00): the room, the wall, the window and the view outside, the wooden chair behind her, the desk and every object on it. Her body is hidden below the top edge of the desk; end her body cleanly along that same line, with green below it. Keep the outline of her hair clean and smooth, exactly as in this image, with no leftover background color at the edges. Keep the soft, even lighting on her exactly as it is.

Same size 1536x1024, nothing moved.

Avoid: changes to the approved hairstyle, face, clothing or body; exaggerated expressions or poses; unnatural hands, fingers or anatomy; any text, logos, watermarks or UI; other people; a style different from the original image; camera movement, zoom or composition changes.
```

## Claude のメモ
- 12/2 しょーくんが描きなおした完成画面 A（ch01-spring-kv3a）を承認 → その人だけの層（仕様書 §14 の4）。前の基準ポーズ（ch01-read-base）のかわり
- この層を Claude が顔・前髪・横の髪・うしろの髪・首のパーツに分ける（動き：まばたき・目線・口・呼吸・髪のゆれ・首のかたむき）。髪のゆれと首のかたむきで見える小さなすき間は Claude が描き足す
- 人の光は正面の一様な光のまま。窓の光・ふちの光・夜の明かりは Claude がゲームの中で足す
- 編集なので、英文は §11.2 の全文＋§11.3 の全文＋編集の指示

## Claude の確認（ここは依頼したチャットが書く）
- 12/2 合格（1回目・PR #440）。位置のずれなし（0px）。色は前と同じく形だけ使い、色は完成画面 kv3a からとる。元の絵として `sources/otomo/ch01-read-base2.png` に置いた（服の描きなおしに使う）
