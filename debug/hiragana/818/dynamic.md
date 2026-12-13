# 動かした結果（#818・動かし係）

- ゲーム：juice0402/hiragana-balance（main・ea31347）・見たもの：見た目・連打・重さ
- ブラウザ：GitHub Actions の chromium（swiftshader）。fps と時間は実機より遅めに出る（くらべる目安）

## ファイル
- 全部 14741KB（57こ）・index.html 307KB・base64 の絵と音 0こ
- 大きい順：fonts/YujiSyuku-Regular.ttf 8180KB・docs/kobo/achievements/hiragana_plays_100.png 406KB・docs/kobo/achievements/hiragana_score_30.png 397KB・docs/kobo/achievements/hiragana_total_500.png 389KB・docs/kobo/achievements/hiragana_score_20.png 356KB

## phone 390×844（http://127.0.0.1:8123/index.html）
- 外のファイルを読もうとした（ここでは止めた・オフラインで動くか見る）：https://fonts.googleapis.com/css2?family=Klee+One:wght@400;600&display=swap
- スクショ：phone.png・起動 0.15秒
- fps 60・長い処理 1回（[72]ms）・DOM 118・メモリ 28MB・読みこみ {'count': 1, 'kb': 0}
- 見た目：小さいボタン・button#creditsBtn 45×22 「View」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button#creditsBtn  かぶる物 div#startOverlay.panel-overlay 「View」
- 見た目：小さいボタン・select#langSelect 115×21 「English 日本語 」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・select#langSelect  かぶる物 div#startOverlay.panel-overlay 「English 日本語 」

## small 360×640（http://127.0.0.1:8123/index.html）
- 外のファイルを読もうとした（ここでは止めた・オフラインで動くか見る）：https://fonts.googleapis.com/css2?family=Klee+One:wght@400;600&display=swap
- スクショ：small.png・起動 0.07秒
- （前の大きさと同じ見た目の気になる所 4こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html）
- 外のファイルを読もうとした（ここでは止めた・オフラインで動くか見る）：https://fonts.googleapis.com/css2?family=Klee+One:wght@400;600&display=swap
- スクショ：landscape.png・起動 0.07秒
- 見た目：ボタンにかぶる物・button#creditsBtn  かぶる物 div#startOverlay.panel-overlay 「View」
- 見た目：ボタンにかぶる物・select#langSelect  かぶる物 div#startOverlay.panel-overlay 「English 日本語 」
- （前の大きさと同じ見た目の気になる所 2こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html）
- 外のファイルを読もうとした（ここでは止めた・オフラインで動くか見る）：https://fonts.googleapis.com/css2?family=Klee+One:wght@400;600&display=swap
- スクショ：ipad.png・起動 0.07秒
- fps 60・長い処理 0回（[]ms）・DOM 118・メモリ 28MB・読みこみ {'count': 1, 'kb': 0}
- （前の大きさと同じ見た目の気になる所 4こは省いた）

## 連打（スマホ縦・http://127.0.0.1:8123/index.html）
- 1回目：押した所 11こ（View・Start・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 2回目：押した所 11こ（View・Play again・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 11こ（View・Play again・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 最後の fps 60・スクショ renda-end.png
- セーブのキー：hiraganaTowerBattle.achieve・hiraganaTowerBattle.highScore・hiraganaTowerBattle.playCount
- 変わった数字：3こ（hiraganaTowerBattle.playCount None→3・hiraganaTowerBattle.achieve.total None→3・hiraganaTowerBattle.highScore None→1）
- 開きなおし：スクショ reload.png・キーが同じ True・新しいエラー 0こ []
