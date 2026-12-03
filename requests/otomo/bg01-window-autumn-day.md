# 窓の外・秋の昼（春の昼から季節だけ変える）

状態：済
依頼日：2026-12-03
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/bg01-window-spring-day.png`（承認済みの窓の外・春の昼）
参考の絵：なし
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま
年齢区分：全年齢
保存先：`out/otomo/bg01-window-autumn-day.png`
ブランチ：`art/otomo-bg01-window-autumn-day`（描きなおしは `-2`・`-3` と新しい名前に）
点検：カメラ・建物・窓わく・家具・机は元の絵と同じ位置（重ねて交互に出しても動かない）／変えるのは指定した所（季節・天気・時刻）だけ／色が強すぎない（ほかの絵とならべて浮かない）／人がいない／文字がない／右の木は同じ幹と枝の形で紅葉（花なし）／道の落ち葉は少し／色が強すぎない（春の絵とならべて浮かない）／影の向きが今と同じ

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：BG01_WINDOW_AUTUMN_DAY
- ASSET_TYPE：背景
- CHARACTER_ID：なし
- REFERENCE_FILES：sources/otomo/bg01-window-spring-day.png
- BASE_POSE：なし
- REQUESTED_CHANGE：秋の昼：右の桜は同じ木で紅葉（オレンジ・赤・黄・花なし）・ほかの木は黄色やオレンジ（少し緑も）・道の花びらを落ち葉に少し・空は高い秋の空とうすい雲・光は少し低く暖かく
- LOCKED_AREAS：カメラ・構図・建物・窓わく・家具・机・机の上の物（変えるのは指定した所だけ）
- CAMERA：元の絵と完全に同じ
- LIGHTING：依頼のメモのとおり（季節・天気・時刻の光。部屋の日なたは描いてある所だけ）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：元の絵のまま
- ANCHOR：元の絵と同じ座標
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/bg01-window-autumn-day.png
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

Edit this image. Change the season from spring to mid autumn, nothing else. The blossoming tree on the right becomes the same tree with the same trunk and branches, now with warm autumn leaves in orange, soft red and yellow, with no blossoms at all. The other trees turn warm yellow and orange, with some leaves still green. The pink and white flowering bushes become leafy shrubs without flowers in muted autumn greens and browns. Replace the fallen pink petals on the road with a few scattered fallen autumn leaves. The sky becomes a high, clear, pale-blue autumn sky with thin wispy clouds. Soft, warm autumn afternoon sunlight with gentle leaf shadows on the road, coming from the same direction as now. Calm, natural colors, not oversaturated.

Keep the camera angle, perspective, composition, every building, the window frame, all furniture and every object exactly the same and in exactly the same place. Change only what is described above. No people. Same size 1536x1024, nothing moved.

Avoid: people or characters; oversaturated colors, strong glow or flashy effects; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/bg01-window-autumn-day.json`・種類 bg＝部屋・窓の外（季節・天気・時刻））
- 届いたら：`python3 tools/check/check_look.py scene bg01-window-autumn-day --from bg01-window-spring-day`（作品の基準 `art/standard.json` にそろっているか）
- ゲームでは窓のガラスから見えるのは右上（右の桜の木・空・道の奥の家）。そこがいちばん大事
- 時間の色（朝・夕方・夜）と天気（くもり・雨・雪）は Claude がコードで足す。この絵は季節の昼だけ

## Claude の確認（ここは依頼したチャットが書く）
- 12/3 受けとった。check_look.py scene のカメラ ✅（0.25〜0.75px）。色の濃さの ⚠️ は季節・天気のちがい（目で見て OK）。しょーくんの OK はゲームの画面で
