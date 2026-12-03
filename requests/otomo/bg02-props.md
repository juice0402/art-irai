# こはるの机の小物（タブレットと台・マグだけ。ほかは緑）

状態：済
依頼日：2026-12-03
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch02-spring-kv-c.png`（12/3 夜 Claude が選んだこはるの完成画面 C（しょーくんの OK は朝））
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：無地の緑 #00FF00
年齢区分：全年齢
保存先：`out/otomo/bg02-props.png`
ブランチ：`art/otomo-bg02-props`（描きなおしは `-2`・`-3` と新しい名前に）
点検：タブレット（台ごと）とマグだけが元の絵と同じ位置・大きさ・形で残る／手・ペン・レースのコースターがない／ほかは全部まっすぐな緑／文字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG02_PROPS
- ASSET_TYPE：背景
- CHARACTER_ID：CH02（）
- REFERENCE_FILES：sources/otomo/ch02-spring-kv-c.png
- BASE_POSE：なし
- REQUESTED_CHANGE：タブレット（台ごと）とマグだけ残して、ほかは緑 #00FF00。タブレットの上の手とペンはけして、ふちを自然につなぐ
- LOCKED_AREAS：カメラ・構図・建物・窓わく・家具・机・机の上の物（変えるのは指定した所だけ）
- CAMERA：元の絵と完全に同じ
- LIGHTING：依頼のメモのとおり（季節・天気・時刻の光。部屋の日なたは描いてある所だけ）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし（緑で、取りこむときに抜く）
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg02-props.png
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

Edit this image. Keep only two objects on the desk, exactly as they are: the black drawing tablet in the middle, together with its stand, and the terracotta mug of cafe au lait on the right, without the lace coaster under it. Remove the woman's hands and the stylus from the tablet, and complete the top edge of the tablet naturally where her fingers were.

Replace everything else with flat solid pure green (#00FF00): the woman, the room, the walls, the window, the furniture, the desk and every other object. Keep these objects exactly where they are, with the same shapes, sizes, colors and lighting. No people. Same size 1536x1024, nothing moved.

Avoid: people or characters; oversaturated colors, strong glow or flashy effects; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/bg02-props.json`・種類 bg＝部屋・窓の外（季節・天気・時刻））
- 届いたら：`python3 tools/check/check_look.py scene bg02-props --from ch02-spring-kv-c`（作品の基準 `art/standard.json` にそろっているか）
- 形だけ使う（色は完成画面から）。タブレットは机のふちより下だけ（上は人の層）・マグは湯気の場所

## Claude の確認（ここは依頼したチャットが書く）
- 12/3 受けとった。机の所は 0.25px。タブレットは机のふちより下・マグは湯気の場所に使う。合格
