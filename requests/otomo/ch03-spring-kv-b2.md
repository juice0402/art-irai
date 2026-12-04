# あおい・春の午後の完成画面 B2（B の左の壁だけ直す：目の高さ・花びん・昼は照明を消す）

状態：依頼中
依頼日：2026-12-04
依頼したチャット：【otomo】
やり方：編集（元の絵を直す）
元の絵：`sources/otomo/ch03-spring-kv-b.png`（12/4 しょーくんがえらんだ完成画面 B（左の壁のほかはそのまま））
参考の絵：`sources/otomo/ch03_ref.png`（承認済みの設定画のあおいの列）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま（緑にしない。完成画面）
年齢区分：全年齢
保存先：`out/otomo/ch03-spring-kv-b2.png`
ブランチ：`art/otomo-ch03-spring-kv-b2`（描きなおしは `-2`・`-3` と新しい名前に）
点検：部屋・窓・机・小物・カメラは元の絵と同じ位置（重ねて交互に出しても動かない）／人は承認済みの設定画の顔・髪・体つき／人に窓からの光るふちがなく、はみ出した細い毛がない／机のふちの線が元の絵と同じ／文字がない／上の棚は下の面が少し見え、上の面は見えない／下の棚・低い棚は上の面が少し見える／ランプはほぼ真横から（笠の中はほんの少し）／棚と低い棚はまっすぐで壁にぴったり／花びんがなく、スピーカーと本がある／ランプと間接照明が消えている／左の壁のほかは B と重ねても動かない／字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH03_SPRING_AFTERNOON_KV_B2
- ASSET_TYPE：背景＋キャラクター（完成画面）
- CHARACTER_ID：CH03（あおい）
- REFERENCE_FILES：sources/otomo/ch03-spring-kv-b.png・sources/otomo/ch03_ref.png
- BASE_POSE：机の向こうに座る（元の絵の人と同じ所・同じ距離・同じ目の高さ）
- REQUESTED_CHANGE：左の壁だけ：棚・ランプ・低い棚の遠近感をあおいの目の高さにそろえる（上の棚は下から少し・下の棚と低い棚は上から少し見える）／花びん → 小さな木のスピーカーと本2冊／昼なのでランプと棚の下の間接照明を消す。人・椅子・机・机の上・窓・望遠鏡・外の景色はそのまま
- LOCKED_AREAS：人・椅子・机・机の上の物・窓・ブラインド・望遠鏡・外の景色・カメラ
- CAMERA：元の絵と完全に同じ（目の高さ・一人称で座った目線）
- LIGHTING：人は正面からのやわらかい一様な光（窓の光は部屋の日なたにだけ残す。人の窓の光はゲームで足す）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし
- ANCHOR：元の絵と同じ座標。体の下は机のふち（833 行）
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch03-spring-kv-b2.png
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

Look rules for every character image in this game (for the character only, these come before any lighting seen on the character in the reference images):
Light the character with soft, even, diffused light from the front, like gentle light bouncing around the room. No directional light from the window on the character: no rim light, no backlight, no glowing or bright golden or white edges on the hair, shoulders or clothing, and no light patches on the hair. The left and right sides of the hair are lit about equally, with soft natural shading. The light from the window is added later by the game.
Draw the hair as soft, gathered locks with soft layered tips. No single thin hairs or thin loops of hair floating away from the hair.
Keep a clean outline around the hair and the body, with no leftover background color at the edges.
Keep the same line quality, level of detail, color saturation and soft shading as the approved images of this game.

Edit this image. Change only the left part of the room behind her (the navy wall area to the left of her head, the floating shelves, the floor lamp, the low cabinet and what stands on them); keep her, the chair, the desk, everything on the desk, the window, the telescope and the view outside exactly the same. 1) Fix the perspective so the whole left wall matches one eye level: the camera eye level is at the height of her eyes. The upper floating shelf is above eye level, so we see a little of its underside and not its top; the objects on it are seen slightly from below. The lower floating shelf is just below eye level, so we see only a thin sliver of its top surface. The top of the low cabinet is below eye level and shows its top surface a little more. The floor lamp shade is at about eye level, so we see it almost straight from the side, with only a very thin glimpse of its opening. All shelves and the cabinet stay perfectly horizontal and parallel to the wall, resting firmly against the wall with soft contact shadows. 2) Replace the vase of flowers on the cabinet with a small plain wooden bluetooth speaker and a short stack of two hardcover books (no text on them). 3) It is daytime: the floor lamp is switched off and the LED strips under the shelves are off, so there is no warm glow on the wall; the room is lit only by soft spring afternoon daylight from the window.

Keep her face, hair, clothes, headphones and pose, the chair, the desk and every object on the desk, the window, the blind, the telescope and the view outside exactly the same as in this image, in the same positions. Same size 1536x1024, nothing else moved.

Avoid: changes to the room or the objects; exaggerated expressions or poses; unnatural hands, fingers or anatomy; extreme stylization or chibi proportions; oversaturated colors; other people; changes to her, the chair, the desk or the objects on the desk; changes to the window or the view; tilted shelves; glowing lamps; text on anything; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch03-spring-kv-b2.json`・種類 kv＝完成画面（新しいキャラ・新しい場面））
- 届いたら：`python3 tools/check/check_look.py scene ch03-spring-kv-b2 --from ch03-spring-kv-b`（作品の基準 `art/standard.json` にそろっているか）
- 届いたら check_look.py scene ch03-spring-kv-b2 --from ch03-spring-kv-b（左の壁のほかが動いていないか）＋左の壁を目で見る
- しょーくんの OK のあと、人だけ・部屋だけ・窓の外だけ・小物を頼む

## Claude の確認（ここは依頼したチャットが書く）
- まだ
