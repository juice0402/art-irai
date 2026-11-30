# アプリのアイコン 案 A の直し：力士2人のまわしを本物の形に（ふんどしに見えないように）

状態：済
依頼日：2026-11-30
依頼したチャット：【sumo】
やり方：編集（元の絵を直す）
元の絵：`sources/sumo/app-icon-src.png`
参考の絵：なし
大きさ：1024×1024
背景：なし（全面の絵・元の絵のまま）
年齢区分：全年齢
保存先：`out/sumo/app-icon-2.png`
ブランチ：`art/sumo-app-icon-2`
点検：2人とも、腰のまわしが太くてかたい帯になっている（腰にきつく巻いて股を通す・深い藍の和紙を切った色で体の色と分かれる）／前に短いかたいひもの房（さがり）が下がっている／ひらひらたれる布・リボンのように横や後ろにはねる帯の端がない（ふんどしや帯の結び目に見えない）／ほかは元の絵と同じ（墨黒の地・まん中より少し上の朱の丸・正面からぶつかる2人の形と向き・墨のしぶき・生成りの和紙の切り絵の質感）／字・数字・印が入っていない

## 画像への指示（このまま使う）

1.
```
Edit this image. Change only the waist garments of both paper wrestlers into proper thick sumo belts: each is a wide, firm, heavy belt wrapped tightly around the waist and passing between the legs, cut from deep indigo blue washi paper so it clearly stands apart from the ivory body, with a short fringe of stiff straight cords hanging down in front. Remove all loose hanging cloth flaps and all ribbon-like belt ends sticking out to the sides or back, so nothing looks like a loincloth or a tied sash. Keep everything else exactly the same: the deep ink black background, the large vermilion red sun disc slightly above the center, the two wrestlers' shapes, poses and head-on clash, the black ink brush splashes, and the ivory washi papercut texture with visible fibers. No text, no letters, no kanji, no logos.
```

## Claude のメモ
- 11/30 しょーくん「A ね、デザインはとても好きなんだけど」「まわしのデザインおかしくない？ふんどしに見えるの」。元の絵の帯は細い帯に、横や後ろにはねる布の端と、前にたれる布がついていて、帯の結び目やふんどしに見える
- 本物のまわし：太くかたい帯を腰に巻いて股を通す・関取は前に「さがり」（かたいひもの房）。体と同じ生成りだと分かりにくいので、深い藍の和紙にした
- 取りこみは 1024×1024 の RGB（透明なし）。iOS の角の丸みで左右の足先が切れないよう、絵を 9割くらいに小さくしてまわりを地の色でうめる → sumo-game の docs/kobo/icon.png（しょーくんの OK のあと）

## Claude の確認（ここは依頼したチャットが書く）
- 合格（11/30）。まわしは本物の形になった。紺は黒の地に見づらいので、取りこむときにコードで朱にぬりかえた（しょーくん「赤にしよう」）。93% に小さくしてまわりを地の色でうめ、sumo-game の docs/kobo/icon.png に（sumo-game #66）
