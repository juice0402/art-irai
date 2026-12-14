# 動かした結果（#846・動かし係）

- ゲーム：juice0402/hoshikuzu（codex-843・0eac7bf）・見たもの：見た目・連打
- ブラウザ：GitHub Actions の chromium（swiftshader）。fps と時間は実機より遅めに出る（くらべる目安）

## ファイル
- 全部 2732KB（231こ）・index.html 29KB・base64 の絵と音 0こ
- 大きい順：docs/MAP.md 103KB・src/sim/world.js 101KB・src/view/land/critters.js 67KB・docs/concept/colony-window.webp 65KB・assets/js-bf45234c55/sim/world.js 58KB

## phone 390×844（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：phone.png・起動 0.38秒
- 見た目：ボタンにかぶる物・button.pb  かぶる物 b 「引力を生む」
- 見た目：ボタンにかぶる物・button.pb.gold  かぶる物 b 「岩」
- 見た目：小さいボタン・button.pb.corner 109×28 「写す」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb.corner  かぶる物 canvas#sky 「写す」
- 見た目：小さいボタン・button#snd 44×28
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・input  かぶる物 canvas#sky
- （前の大きさと同じ見た目の気になる所 25こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：small.png・起動 0.31秒
- 見た目：画面の外にかかる・i.spark  [211, 624, 432, 631]
- （前の大きさと同じ見た目の気になる所 31こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：landscape.png・起動 0.36秒
- 見た目：小さいボタン・button.pb.ready 180×30 「集める」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb.ready  かぶる物 div#turn 「集める」
- 見た目：画面の外にかかる・i.spark  [700, 371, 916, 381]
- 見た目：小さいボタン・button.pb 180×30 「引力を生む」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb  かぶる物 div#turn 「引力を生む」
- 見た目：小さいボタン・button.pb.gold 180×30 「岩」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb.gold  かぶる物 div#turn 「岩」
- （前の大きさと同じ見た目の気になる所 33こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：ipad.png・起動 0.36秒
- 見た目：画面の外にかかる・i.spark  [665, 1159, 892, 1174]
- （前の大きさと同じ見た目の気になる所 29こは省いた）

## phone 390×844（http://127.0.0.1:8123/index.html?era=civ&acts=1）
- スクショ：1-phone.png・起動 0.4秒
- （前の大きさと同じ見た目の気になる所 31こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?era=civ&acts=1）
- スクショ：1-small.png・起動 0.34秒
- （前の大きさと同じ見た目の気になる所 32こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?era=civ&acts=1）
- スクショ：1-landscape.png・起動 0.35秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?era=civ&acts=1）
- スクショ：1-ipad.png・起動 0.33秒
- 見た目：画面の外にかかる・i.spark  [665, 1159, 891, 1174]
- （前の大きさと同じ見た目の気になる所 29こは省いた）

## 連打（スマホ縦・http://127.0.0.1:8123/index.html?era=life&menu=life）
- 1回目：押した所 13こ（集める・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 2回目：押した所 14こ（集める・引力を生む・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 20こ（集める・引力を生む・岩・写す・星の あゆみ・音量・重さ・裏の数値・場面・閉じる・いつも60こまにする（はかる・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%）
- 最後の fps 60・スクショ renda-end.png
- セーブのキー：hoshikuzu.v1
- 変わった数字：40こ（hoshikuzu.v1.universe.tick 0→35・hoshikuzu.v1.universe.stardust 0→86.6・hoshikuzu.v1.universe.totalGathered 0→162・hoshikuzu.v1.universe.collectors 0→3・hoshikuzu.v1.universe.log[0].t None→2・hoshikuzu.v1.universe.log[1].t None→2・hoshikuzu.v1.universe.log[2].t None→2・hoshikuzu.v1.universe.log[3].t None→2・hoshikuzu.v1.universe.log[4].t None→3・hoshikuzu.v1.universe.log[5].t None→3・hoshikuzu.v1.universe.log[6].t None→3・hoshikuzu.v1.universe.log[7].t None→3）
- 開きなおし：スクショ reload.png・キーが同じ True・新しいエラー 0こ []

## 連打（スマホ縦・http://127.0.0.1:8123/index.html?era=civ&acts=1）
- 1回目：押した所 13こ（集める・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 2回目：押した所 14こ（集める・引力を生む・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 20こ（集める・引力を生む・岩・写す・星の あゆみ・音量・重さ・裏の数値・場面・閉じる・いつも60こまにする（はかる・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%）
- 最後の fps 60・スクショ 1-renda-end.png
- セーブのキー：hoshikuzu.v1
- 変わった数字：40こ（hoshikuzu.v1.universe.tick 0→35・hoshikuzu.v1.universe.stardust 0→86.6・hoshikuzu.v1.universe.totalGathered 0→162・hoshikuzu.v1.universe.collectors 0→3・hoshikuzu.v1.universe.log[0].t None→2・hoshikuzu.v1.universe.log[1].t None→2・hoshikuzu.v1.universe.log[2].t None→2・hoshikuzu.v1.universe.log[3].t None→2・hoshikuzu.v1.universe.log[4].t None→3・hoshikuzu.v1.universe.log[5].t None→3・hoshikuzu.v1.universe.log[6].t None→3・hoshikuzu.v1.universe.log[7].t None→3）
- 開きなおし：スクショ 1-reload.png・キーが同じ True・新しいエラー 0こ []
