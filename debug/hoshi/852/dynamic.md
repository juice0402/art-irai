# 動かした結果（#852・動かし係）

- ゲーム：juice0402/hoshikuzu（rule23・39e9dd6）・見たもの：見た目・連打・重さ
- ブラウザ：GitHub Actions の chromium（swiftshader）。fps と時間は実機より遅めに出る（くらべる目安）

## ファイル
- 全部 2997KB（261こ）・index.html 31KB・base64 の絵と音 0こ
- 大きい順：docs/MAP.md 115KB・src/sim/world.js 103KB・src/view/land/critters.js 69KB・docs/concept/colony-window.webp 65KB・assets/js-c41dbb6cde/sim/world.js 59KB

## phone 390×844（http://127.0.0.1:8123/index.html）
- スクショ：phone.png・起動 0.3秒
- fps 60・長い処理 0回（[]ms）・DOM 329・メモリ 10MB・読みこみ {'count': 89, 'kb': 837}
- 見た目：ボタンにかぶる物・button.pb  かぶる物 b 「引力を生む」
- 見た目：ボタンにかぶる物・button.pb.gold  かぶる物 b 「岩」
- 見た目：小さいボタン・button.pb.corner 109×28 「写す」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb.corner  かぶる物 canvas#sky 「写す」
- 見た目：小さいボタン・button#snd 44×28
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・input  かぶる物 canvas#sky
- （前の大きさと同じ見た目の気になる所 25こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html）
- スクショ：small.png・起動 0.28秒
- 見た目：画面の外にかかる・i.spark  [212, 624, 432, 631]
- （前の大きさと同じ見た目の気になる所 31こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html）
- スクショ：landscape.png・起動 0.3秒
- 見た目：小さいボタン・button.pb.ready 180×30 「集める」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb.ready  かぶる物 div#turn 「集める」
- 見た目：画面の外にかかる・i.spark  [700, 371, 916, 381]
- 見た目：小さいボタン・button.pb 180×30 「引力を生む」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb  かぶる物 div#turn 「引力を生む」
- 見た目：小さいボタン・button.pb.gold 180×30 「岩」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb.gold  かぶる物 div#turn 「岩」
- （前の大きさと同じ見た目の気になる所 33こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html）
- スクショ：ipad.png・起動 0.27秒
- fps 60・長い処理 1回（[54]ms）・DOM 329・メモリ 10MB・読みこみ {'count': 89, 'kb': 837}
- 見た目：画面の外にかかる・i.spark  [665, 1159, 891, 1174]
- （前の大きさと同じ見た目の気になる所 29こは省いた）

## phone 390×844（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：1-phone.png・起動 0.29秒
- fps 60・長い処理 0回（[]ms）・DOM 329・メモリ 10MB・読みこみ {'count': 89, 'kb': 837}
- （前の大きさと同じ見た目の気になる所 31こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：1-small.png・起動 0.27秒
- 見た目：画面の外にかかる・i.spark  [211, 624, 432, 631]
- （前の大きさと同じ見た目の気になる所 31こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：1-landscape.png・起動 0.28秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：1-ipad.png・起動 0.27秒
- fps 60・長い処理 1回（[56]ms）・DOM 329・メモリ 10MB・読みこみ {'count': 89, 'kb': 837}
- （前の大きさと同じ見た目の気になる所 30こは省いた）

## phone 390×844（http://127.0.0.1:8123/index.html?era=civ&acts=1）
- スクショ：2-phone.png・起動 0.27秒
- fps 60・長い処理 0回（[]ms）・DOM 329・メモリ 10MB・読みこみ {'count': 89, 'kb': 837}
- （前の大きさと同じ見た目の気になる所 31こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?era=civ&acts=1）
- スクショ：2-small.png・起動 0.27秒
- （前の大きさと同じ見た目の気になる所 32こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?era=civ&acts=1）
- スクショ：2-landscape.png・起動 0.32秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?era=civ&acts=1）
- スクショ：2-ipad.png・起動 0.3秒
- fps 60・長い処理 1回（[54]ms）・DOM 329・メモリ 10MB・読みこみ {'count': 89, 'kb': 837}
- 見た目：画面の外にかかる・i.spark  [665, 1159, 892, 1174]
- （前の大きさと同じ見た目の気になる所 29こは省いた）

## 連打（スマホ縦・http://127.0.0.1:8123/index.html）
- 1回目：押した所 13こ（集める・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 2回目：押した所 15こ（集める・引力を生む・岩・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 17こ（集める・引力を生む・岩・かたむける・火山・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%）
- 最後の fps 60・スクショ renda-end.png
- セーブのキー：hoshikuzu.v1
- あやしい数字：hoshikuzu.v1.universe.planet.regions[0].offset = None → -32
- あやしい数字：hoshikuzu.v1.universe.planet.regions[3].offset = None → -3
- あやしい数字：hoshikuzu.v1.universe.planet.regions[4].offset = None → -26
- あやしい数字：hoshikuzu.v1.universe.planet.regions[7].offset = None → -6
- 変わった数字：40こ（hoshikuzu.v1.universe.tick 0→74・hoshikuzu.v1.universe.stardust 0→122・hoshikuzu.v1.universe.totalGathered 0→207・hoshikuzu.v1.universe.planet.formedAt None→84・hoshikuzu.v1.universe.planet.mass None→1.005・hoshikuzu.v1.universe.planet.radius None→1.023・hoshikuzu.v1.universe.planet.luminosity None→0.983・hoshikuzu.v1.universe.planet.distance None→0.969・hoshikuzu.v1.universe.planet.internalHeat None→0.906・hoshikuzu.v1.universe.planet.magnetic None→0.375・hoshikuzu.v1.universe.planet.oxygen None→0・hoshikuzu.v1.universe.planet.co2 None→1.563）
- 開きなおし：スクショ reload.png・キーが同じ True・新しいエラー 0こ []

## 連打（スマホ縦・http://127.0.0.1:8123/index.html?era=life&menu=life）
- 1回目：押した所 13こ（集める・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 2回目：押した所 15こ（集める・引力を生む・岩・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 17こ（集める・引力を生む・岩・かたむける・火山・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%）
- 最後の fps 60・スクショ 1-renda-end.png
- セーブのキー：hoshikuzu.v1
- あやしい数字：hoshikuzu.v1.universe.planet.hue = None → -1
- あやしい数字：hoshikuzu.v1.universe.planet.regions[0].offset = None → -32
- あやしい数字：hoshikuzu.v1.universe.planet.regions[3].offset = None → -3
- あやしい数字：hoshikuzu.v1.universe.planet.regions[4].offset = None → -26
- あやしい数字：hoshikuzu.v1.universe.planet.regions[7].offset = None → -6
- 変わった数字：40こ（hoshikuzu.v1.universe.tick 0→74・hoshikuzu.v1.universe.stardust 0→122・hoshikuzu.v1.universe.totalGathered 0→207・hoshikuzu.v1.universe.planet.formedAt None→85・hoshikuzu.v1.universe.planet.mass None→0.943・hoshikuzu.v1.universe.planet.radius None→0.916・hoshikuzu.v1.universe.planet.luminosity None→1.014・hoshikuzu.v1.universe.planet.distance None→1.024・hoshikuzu.v1.universe.planet.internalHeat None→0.986・hoshikuzu.v1.universe.planet.magnetic None→0.453・hoshikuzu.v1.universe.planet.oxygen None→0・hoshikuzu.v1.universe.planet.co2 None→1.581）
- 開きなおし：スクショ 1-reload.png・キーが同じ True・新しいエラー 0こ []
