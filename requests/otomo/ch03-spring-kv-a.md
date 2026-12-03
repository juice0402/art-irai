# あおい・春の午後の完成画面 A（高層階・うしろの壁ぜんぶが窓）（部屋を構造から新しく・カメラと机の線と人の大きさはしおりの完成画面のまま）

状態：依頼中
依頼日：2026-12-04
依頼したチャット：【otomo】
やり方：編集（カメラの高さと向き・机の上のふちの線・人の大きさと位置だけ元の絵のまま、部屋は構造から新しく描く）
元の絵：`sources/otomo/ch01-spring-kv3a.png`（承認済みの ch01 の完成画面（カメラ・机の線・人の大きさの正本。部屋は使わない））
参考の絵：`sources/otomo/ch03_ref.png`（承認済みの設定画のあおいの列）
大きさ：1536×1024（元の絵と同じ。位置もずらさない）
背景：元の絵のまま（緑にしない。完成画面）
年齢区分：全年齢
保存先：`out/otomo/ch03-spring-kv-a.png`
ブランチ：`art/otomo-ch03-spring-kv-a`（描きなおしは `-2`・`-3` と新しい名前に）
点検：カメラの高さ・机の上のふちの線（833 行）が元の絵と同じ／人の頭の高さ・はば・目の高さが元の絵の人と同じくらい（standard.json の scale）／部屋はしおりの部屋と構造からちがう（壁・窓・家具・窓の外）／遠近感がそろっている（たての線はたて・窓わくや棚はまっすぐで間がそろう・物が面にきちんとのる）／つながっていないコードがない／人は承認済みの設定画の顔・髪・体つき／人に窓からの光るふちがなく、はみ出した細い毛がない／文字がない／窓わくがまっすぐで格子の間がそろっている／つながっていないコードがない／望遠鏡・ランプ・棚が床や机にきちんとのり、遠近感がそろっている／ペンギンのぬいぐるみが机にのっている／しおり・こはるの部屋の物（桜の道・花びん・本棚のブランケット・ピンボード・イーゼル）がない／字がない

## 共通制作命令（仕様書 v0.3 §11.1・固定）

あなたは、あそび工房の生活共有型チルゲームを担当するゲーム美術制作エージェントです。
以下のアートディレクション、キャラクター設定、承認済み基準画像、素材仕様を厳守してください。
最優先事項は、単体イラストの華やかさではなく、ゲーム内で連続使用した際の美術品質と一貫性です。
既存の承認済み素材を独断で上書き、再設計、変更してはいけません。
画像生成機能が利用できない場合は、代替の簡易イラストを無断で作成せず、不足している機能と必要素材を報告してください。

## 発注票（仕様書 v0.3 §12）

- ASSET_ID：CH03_SPRING_AFTERNOON_KV_A
- ASSET_TYPE：背景＋キャラクター（完成画面）
- CHARACTER_ID：CH03（あおい）
- REFERENCE_FILES：sources/otomo/ch01-spring-kv3a.png・sources/otomo/ch03_ref.png
- BASE_POSE：机の向こうに座る（元の絵の人と同じ所・同じ距離・同じ目の高さ・同じ大きさ）
- REQUESTED_CHANGE：部屋を構造から新しく（壁・窓・窓の外・家具・机・小物）。人はあおい（設定画どおり・机の上のノートPC〔うしろが見える〕で仕事・手はPCのうしろでかくれる）。カメラの高さ・机の上のふちの線・人の大きさと位置はそのまま
- LOCKED_AREAS：カメラの高さと向き・机の上のふちの線（人の体がかくれる線・833 行）・人の大きさと位置（頭の高さ・はば・目の高さ）
- CAMERA：元の絵と完全に同じ（目の高さ・一人称で座った目線）
- LIGHTING：部屋は窓からのやわらかい午後の光（日なたは部屋にだけ）。人は正面からのやわらかい一様な光（人の窓の光はゲームで足す）
- OUTPUT_SIZE：1536×1024
- TRANSPARENCY：なし
- ANCHOR：元の絵と同じ座標。体の下は机のふち（833 行）
- FRAME_INDEX：なし
- OUTPUT_PATH：out/otomo/ch03-spring-kv-a.png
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

The person becomes Kashiwagi Aoi from the second image (the approved character design sheet for her): a 28-year-old woman with dark brown, shoulder-length, softly wavy hair with side-swept bangs, one side tucked behind her ear, drawn as neat bundled strands, small simple earrings, calm grey-brown eyes and a composed, gentle face. She wears a navy rib-knit crew-neck sweater with an open slate-blue cotton overshirt over it, and black over-ear headphones rest around her neck. She sits behind the desk working on a slim silver laptop that stands on the desk in front of her with its screen facing her, so we see only its plain silver back with one small round penguin sticker (no text, no logo, no cables). Her hands are on the keyboard behind the screen, hidden by the laptop; only her forearms are seen going down behind it. The top edge of the laptop screen is clearly above the far edge of the desk. She looks at the screen with a calm, focused, faintly soft smile. Natural adult proportions, calm and natural, not exaggerated. The room becomes her quiet apartment on a high floor of a city building, completely different from the previous room. The whole back wall behind her is a large floor-to-ceiling window with slim dark frames and evenly spaced straight vertical mullions; through it, a calm spring afternoon view over a modern city: distant office towers and apartment buildings under a pale blue sky with soft clouds. Thin sheer white curtains are gathered at the far left. In front of the window on the right: a small telescope on a tripod and a slim floor lamp with a warm, switched-off shade. On the left: a low dark-wood shelf with a few books, a small plain speaker and a potted plant. On the desk, besides the laptop: a matte black mug of black coffee, a small closed notebook, and a soft round penguin plush (grey back, white belly, small yellow beak and feet, about the size of the mug) sitting at the right end of the desk. Colors: light greige, warm grey, slate blue, deep navy and dark brown-grey; cool, calm and tidy, not oversaturated. Soft spring afternoon daylight comes in through the window, but not on her. No text anywhere, also not on the screen, the books or the buildings.

Keep only these from this image: the camera height and angle, the straight horizontal line where the top of the desk meets the character's body (at the same height), and the character's size and position (the same head size, the same head and eye height, sitting behind the desk at the same distance, the body hidden below that line). Everything else is newly designed: the walls, the window, the view outside, the furniture, the desk and every object. Draw the whole room with one consistent, correct perspective from this eye-level camera: vertical lines stay vertical, window frames, mullions and shelves are straight and evenly spaced, and every object sits naturally on its surface at the right scale. Every cable or cord is connected at both ends; avoid loose cords. Same size 1536x1024.

Avoid: exaggerated expressions or poses; unnatural hands, fingers or anatomy; extreme stylization or chibi proportions; oversaturated colors; other people; any object or furniture copied from the previous room; distorted perspective; crooked or uneven window frames; floating objects; loose or unconnected cables; a messy room; cables; a big monitor that hides her; text on anything; glowing hair edges or rim light; single loose flyaway hairs floating away from the hair; any text, logos, watermarks or UI; a style different from the approved images of this game; camera movement, zoom or composition changes.
```

## Claude のメモ
- 依頼書は otomo-game の `tools/art/make_order.py` で作った（依頼のメモ `art/orders/ch03-spring-kv-a.json`・種類 kv_room＝完成画面（新しいキャラ・新しい部屋））
- 届いたら：`python3 tools/check/check_look.py scene ch03-spring-kv-a --from ch01-spring-kv3a`（作品の基準 `art/standard.json` にそろっているか）
- 12/4 しょーくん「次はあおい」。A・B の2案から OK をもらう（こはるの C・D と同じ）
- 届いたら：机の線・頭の高さとはば・目の高さを standard.json の scale と見る。部屋が新しいので check_look.py scene（目印）は使えない
- 手は PC のうしろでかくれる形（机のふちより上は人の層・PC の下のほうは小物）。夜は窓の外が夜景・間接照明（夜の絵はあとで）

## Claude の確認（ここは依頼したチャットが書く）
- まだ
