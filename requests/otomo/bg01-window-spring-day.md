# しおりの部屋の窓の外・春の昼（外の景色だけ。画面いっぱいに広げる）

状態：済
依頼日：2026-12-01
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch01-spring-kv.png`（承認済みの完成画面）
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。窓から見える所の位置もずらさない）
背景：外の景色のまま（緑にしない）
年齢区分：全年齢
保存先：`out/otomo/bg01-window-spring-day.png`
ブランチ：`art/otomo-bg01-window-spring-day`（描きなおしは `-2`・`-3` と新しい名前に）
点検：部屋・人・家具・窓わく・窓辺の植物がなく、外の景色だけ／元の窓から見えていた所（右上の家並み・道・満開の桜・空）が同じ位置・大きさ・光で残っている（元の絵と重ねると窓の中がぴったり合う）／そのまわりが同じ景色の続きで画面いっぱい／春の午後の光／人・文字・看板の字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG01_WINDOW_SPRING_DAY
- ASSET_TYPE：背景（窓の外の景色。§14 の1）
- CHARACTER_ID：なし（CH01 の部屋）
- REFERENCE_FILES：sources/otomo/ch01-spring-kv.png
- BASE_POSE：なし
- REQUESTED_CHANGE：部屋の中のものを全部消して、窓から見える外の景色を画面いっぱいに描き広げる
- LOCKED_AREAS：元の窓から見えていた外の景色（位置・大きさ・遠近・光）
- CAMERA：元の絵と同じ
- LIGHTING：元の絵と同じ（春の午後）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし
- ANCHOR：元の絵と同じ座標（部屋の絵の緑の窓のうしろに重ねる）
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg01-window-spring-day.png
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

Edit this image. Keep the outdoor scene that is seen through the window exactly where it is: the quiet residential street, the houses, the fence, the cherry tree in full bloom and the soft spring afternoon sky, at the same position, scale, perspective and lighting.

Remove everything indoors: the woman, the room, the walls, the bookshelf, the furniture, the desk and everything on it, the window frame, the mullions, the window sill and the plants by the window. In their place, extend the same outdoor scene naturally so that it fills the entire image: more of the quiet street, neighboring houses, garden trees and the same cherry tree and sky, all seen from the same eye level and the same direction.

The scene inside the original window area must stay unchanged, so that it lines up perfectly when placed behind the window. Same size 1536x1024.

Avoid: any people; any text, logos, signs with letters, watermarks or UI; oversaturated colors, strong glow or flashy effects; a style different from the original image; camera movement, zoom or composition changes.
```

## Claude のメモ
- 窓の外の層（仕様書 §14 の1）。部屋の絵（`bg01-room-day`）の緑の窓のうしろに、同じ座標で重ねる
- 計画の表では「新しく描く（KV を参考）」だったが、窓の中の位置と遠近をぴったり合わせるため、KV からの編集にした
- 夜の窓（`bg01-window-night`）は、この絵が合格してから、この絵の編集で頼む
- 花びらの舞いはコードで描くので、空中の花びらは少しなら残ってもよい
- 背景なので、英文は §11.2 の全文＋編集の指示

## Claude の確認（ここは依頼したチャットが書く）
- 12/1 合格（1回目・PR #405）。窓の中の景色は元の絵と少しちがう（木の葉が多い）が、窓のうしろに重ねて自然。色は Claude が窓の所で元の絵に合わせる
- 取りこみ：otomo-game の art/source/ と tools/art/make_layers.py
