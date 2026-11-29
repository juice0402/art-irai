# 本場所の会場：金の飾り3つ（しめ縄・房飾り・扇）

状態：済
依頼日：2026-11-29
依頼したチャット：【sumo】
やり方：新しく描く
元の絵：なし
参考の絵：なし
大きさ：1536×1024
背景：無地の緑 #00FF00
年齢区分：全年齢
保存先：`out/sumo/kaijo-kin.png`
ブランチ：`art/sumo-kaijo-kin`
点検：上の段＝横にほぼいっぱいの金のしめ縄（ねじった縄が1つのゆるい曲線で下がる）と、そこから下がる白い紙垂（ぎざぎざの紙）5つ／中の段＝左と右に同じ形の房飾り2つ（金の短い紐・飾り結び・長い金の房）／下の段＝まん中に開いた金の扇1つ（波の模様・要は濃い色）／金箔の紙の切り絵（金箔のしわ・墨の細いふち）／3つの段と左右の房飾りは、はなれていてふれていない／字・紋・印・人が入っていない／飾りに緑がない／背景は無地の緑だけ

## 画像への指示（このまま使う）

1.
```
A game asset sheet on a flat solid pure green background (#00FF00): separate gold decorations for a traditional Japanese sumo hall, arranged in three rows with wide even spacing, none touching each other. Row 1 (top, spanning almost the full width): a long twisted gold rope garland that sags gently in one shallow curve, with five white zigzag paper streamers hanging from it at even intervals. Row 2: two matching hanging ornaments, one on the left and one on the right, each a short gold cord with a decorative knot and a long fringed gold tassel below it. Row 3 (center): one opened Japanese folding fan made of gold leaf paper with a subtle wave pattern and a dark rivet. Style: Japanese paper-cut craft, crinkled gold leaf paper with fine texture and soft warm highlights, a thin dark sumi-ink outline, elegant and premium, flat cut-paper look. No text, no letters, no crests, no logos, no people, no green on the decorations, no shadows on the background.
```

## Claude のメモ
- 11/29 夜 しょーくん「AもBもやってみようか」（B＝会場の見直し）。十両〜横綱の会場に金の飾りを足す（番付が上がるほど賑やかに・うるさくなりすぎないように）。案：小結・関脇＝扇／大関＝房飾りも／横綱＝しめ縄の飾りも（いまは金雲だけ）
- 取りこむときは tools/kaijo_cut.py crowd でシートのまま（kaijo-kin・しめ縄・房飾り2つ・扇の4つの四角）。金の色はコードで少しおさえて使う（金雲と同じ）

## Claude の確認（ここは依頼したチャットが書く）
- 合格（11/29）。4つとも取りこんだ（シートのまま kaijo-kin・しめ縄・房飾り左・右・扇）。房飾りはしめ縄の四角に入らないよう 10px 下げた。小結から扇・大関で房飾り・横綱でしめ縄（幕の下）。金の色はコードで少しおさえて使う（sumo-game #44）
