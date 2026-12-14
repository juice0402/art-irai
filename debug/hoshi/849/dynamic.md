# 動かした結果（#849・動かし係）

- ゲーム：juice0402/hoshikuzu（names22・c196254）・見たもの：見た目・連打・重さ
- ブラウザ：GitHub Actions の chromium（swiftshader）。fps と時間は実機より遅めに出る（くらべる目安）

## ファイル
- 全部 2969KB（256こ）・index.html 30KB・base64 の絵と音 0こ
- 大きい順：docs/MAP.md 112KB・src/sim/world.js 103KB・src/view/land/critters.js 69KB・docs/concept/colony-window.webp 65KB・assets/js-f40a546f23/sim/world.js 59KB

## phone 390×844（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：phone.png・起動 0.47秒
- fps 60・長い処理 1回（[54]ms）・DOM 328・メモリ 10MB・読みこみ {'count': 88, 'kb': 831}
- 見た目：ボタンにかぶる物・button.pb  かぶる物 b 「引力を生む」
- 見た目：ボタンにかぶる物・button.pb.gold  かぶる物 b 「岩」
- 見た目：小さいボタン・button.pb.corner 109×28 「写す」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb.corner  かぶる物 canvas#sky 「写す」
- 見た目：小さいボタン・button#snd 44×28
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・input  かぶる物 canvas#sky
- （前の大きさと同じ見た目の気になる所 25こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：small.png・起動 0.37秒
- 見た目：画面の外にかかる・i.spark  [211, 624, 432, 631]
- （前の大きさと同じ見た目の気になる所 31こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：landscape.png・起動 0.39秒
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
- fps 60・長い処理 1回（[63]ms）・DOM 328・メモリ 10MB・読みこみ {'count': 88, 'kb': 831}
- 見た目：画面の外にかかる・i.spark  [665, 1159, 891, 1174]
- （前の大きさと同じ見た目の気になる所 29こは省いた）

## phone 390×844（http://127.0.0.1:8123/index.html?era=civ&acts=1&menu=civ）
- スクショ：1-phone.png・起動 0.37秒
- fps 60・長い処理 1回（[53]ms）・DOM 328・メモリ 10MB・読みこみ {'count': 88, 'kb': 831}
- （前の大きさと同じ見た目の気になる所 31こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?era=civ&acts=1&menu=civ）
- スクショ：1-small.png・起動 0.35秒
- （前の大きさと同じ見た目の気になる所 32こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?era=civ&acts=1&menu=civ）
- スクショ：1-landscape.png・起動 0.37秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?era=civ&acts=1&menu=civ）
- スクショ：1-ipad.png・起動 0.36秒
- fps 60・長い処理 1回（[67]ms）・DOM 328・メモリ 10MB・読みこみ {'count': 88, 'kb': 831}
- （前の大きさと同じ見た目の気になる所 30こは省いた）

## phone 390×844（http://127.0.0.1:8123/index.html?crisis=asteroid&stage=peak&cp=0.6）
- スクショ：2-phone.png・起動 0.37秒
- fps 60・長い処理 0回（[]ms）・DOM 328・メモリ 10MB・読みこみ {'count': 88, 'kb': 831}
- （前の大きさと同じ見た目の気になる所 31こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?crisis=asteroid&stage=peak&cp=0.6）
- スクショ：2-small.png・起動 0.36秒
- （前の大きさと同じ見た目の気になる所 32こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?crisis=asteroid&stage=peak&cp=0.6）
- スクショ：2-landscape.png・起動 0.39秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?crisis=asteroid&stage=peak&cp=0.6）
- スクショ：2-ipad.png・起動 0.37秒
- fps 60・長い処理 1回（[75]ms）・DOM 328・メモリ 10MB・読みこみ {'count': 88, 'kb': 831}
- （前の大きさと同じ見た目の気になる所 30こは省いた）

## phone 390×844（http://127.0.0.1:8123/index.html?under=deep&season=0.75）
- スクショ：3-phone.png・起動 0.36秒
- fps 60・長い処理 1回（[50]ms）・DOM 328・メモリ 10MB・読みこみ {'count': 88, 'kb': 831}
- （前の大きさと同じ見た目の気になる所 31こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?under=deep&season=0.75）
- スクショ：3-small.png・起動 0.36秒
- （前の大きさと同じ見た目の気になる所 32こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?under=deep&season=0.75）
- スクショ：3-landscape.png・起動 0.37秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?under=deep&season=0.75）
- スクショ：3-ipad.png・起動 0.39秒
- fps 60・長い処理 1回（[73]ms）・DOM 328・メモリ 10MB・読みこみ {'count': 88, 'kb': 831}
- （前の大きさと同じ見た目の気になる所 30こは省いた）

## 連打（スマホ縦・http://127.0.0.1:8123/index.html?era=life&menu=life）
- 1回目：押した所 13こ（集める・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 2回目：押した所 15こ（集める・引力を生む・岩・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 17こ（集める・引力を生む・岩・かたむける・火山・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%）
- 最後の fps 60・スクショ renda-end.png
- セーブのキー：hoshikuzu.v1
- あやしい数字：hoshikuzu.v1.universe.planet.hue = None → -12
- あやしい数字：hoshikuzu.v1.universe.planet.regions[0].offset = None → -32
- あやしい数字：hoshikuzu.v1.universe.planet.regions[3].offset = None → -3
- あやしい数字：hoshikuzu.v1.universe.planet.regions[4].offset = None → -26
- あやしい数字：hoshikuzu.v1.universe.planet.regions[7].offset = None → -6
- 変わった数字：40こ（hoshikuzu.v1.universe.tick 0→74・hoshikuzu.v1.universe.stardust 0→122・hoshikuzu.v1.universe.totalGathered 0→207・hoshikuzu.v1.universe.planet.formedAt None→84・hoshikuzu.v1.universe.planet.mass None→0.93・hoshikuzu.v1.universe.planet.radius None→0.925・hoshikuzu.v1.universe.planet.luminosity None→1.013・hoshikuzu.v1.universe.planet.distance None→1.056・hoshikuzu.v1.universe.planet.internalHeat None→0.87・hoshikuzu.v1.universe.planet.magnetic None→0.458・hoshikuzu.v1.universe.planet.oxygen None→0・hoshikuzu.v1.universe.planet.co2 None→1.703）
- 開きなおし：スクショ reload.png・キーが同じ True・新しいエラー 0こ []

## 連打（スマホ縦・http://127.0.0.1:8123/index.html?era=civ&acts=1&menu=civ）
- 1回目：押した所 13こ（集める・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 2回目：押した所 15こ（集める・引力を生む・岩・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 17こ（集める・引力を生む・岩・かたむける・火山・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%）
- 最後の fps 60・スクショ 1-renda-end.png
- セーブのキー：hoshikuzu.v1
- あやしい数字：hoshikuzu.v1.universe.planet.hue = None → -2
- あやしい数字：hoshikuzu.v1.universe.planet.regions[0].offset = None → -32
- あやしい数字：hoshikuzu.v1.universe.planet.regions[3].offset = None → -3
- あやしい数字：hoshikuzu.v1.universe.planet.regions[4].offset = None → -26
- あやしい数字：hoshikuzu.v1.universe.planet.regions[7].offset = None → -6
- 変わった数字：40こ（hoshikuzu.v1.universe.tick 0→74・hoshikuzu.v1.universe.stardust 0→122・hoshikuzu.v1.universe.totalGathered 0→207・hoshikuzu.v1.universe.planet.formedAt None→84・hoshikuzu.v1.universe.planet.mass None→0.932・hoshikuzu.v1.universe.planet.radius None→1.04・hoshikuzu.v1.universe.planet.luminosity None→0.962・hoshikuzu.v1.universe.planet.distance None→1.011・hoshikuzu.v1.universe.planet.internalHeat None→0.889・hoshikuzu.v1.universe.planet.magnetic None→0.476・hoshikuzu.v1.universe.planet.oxygen None→0・hoshikuzu.v1.universe.planet.co2 None→1.678）
- 開きなおし：スクショ 1-reload.png・キーが同じ True・新しいエラー 0こ []

## コマンド `node tools/balance.mjs --seeds 20 --ticks 9000 --player none`（終わり 0・58秒）
```
bal-0 命3 陸11 賢32 町132分 体型4(窓5) floater 0.49 偏0.34 町1 four 174KB 4.1s 押0
bal-1 命3 陸- 賢- 町-分 体型1(窓4) blob 1 偏0.99 町0 four 77KB 1.2s 押0
bal-2 命3 陸62 賢79 町113分 体型4(窓6) serpent 0.55 偏0.5 町6 four 188KB 4s 押0
bal-3 命3 陸4 賢9 町90分 体型5(窓9) quad 0.72 偏0.12 町8 four 198KB 4.1s 押0
bal-4 命3 陸13 賢18 町88分 体型6(窓7) floater 0.42 偏0.18 町10 polar 207KB 3.8s 押0
bal-5 命3 陸4 賢13 町84分 体型5(窓4) floater 0.66 偏0.09 町3 four 190KB 3.6s 押0
bal-6 命3 陸16 賢22 町58分 体型6(窓5) biped 0.44 偏0.27 町10 polar 264KB 3.5s 押0
bal-7 命3 陸88 賢70 町96分 体型3(窓5) plantoid 0.55 偏0.77 町10 orbit 212KB 2.7s 押0
bal-8 命3 陸22 賢26 町150分 体型3(窓6) quad 0.76 偏0.31 町1 polar 189KB 3.3s 押0
bal-9 命3 陸5 賢- 町-分 体型1(窓1) blob 1 偏1 町0 polar 56KB 0.8s 押0
bal-10 命3 陸6 賢34 町134分 体型5(窓8) floater 0.32 偏0.37 町2 four 194KB 2.9s 押0
bal-11 命3 陸5 賢- 町-分 体型1(窓1) floater 1 偏1 町0 four 38KB 0.7s 押0
bal-12 命4 陸7 賢30 町116分 体型6(窓6) biped 0.5 偏0.25 町1 none 188KB 3s 押0
bal-13 命3 陸8 賢47 町65分 体型6(窓6) blob 0.35 偏0.35 町3 wetdry 189KB 3.1s 押0
bal-14 命3 陸4 賢14 町55分 体型5(窓4) fish 0.43 偏0.34 町4 none 198KB 2.9s 押0
bal-15 命3 陸12 賢- 町-分 体型1(窓2) blob 1 偏1 町0 four 97KB 1.1s 押0
bal-16 命5 陸11 賢81 町111分 体型4(窓3) fluff 0.47 偏0.59 町5 polar 184KB 2.3s 押0
bal-17 命3 陸20 賢48 町62分 体型5(窓3) floater 0.54 偏0.23 町8 four 214KB 3.4s 押0
bal-18 命3 陸4 賢8 町10分 体型6(窓8) blob 0.32 偏0.21 町9 wetdry 232KB 4.1s 押0
bal-19 命3 陸5 賢73 町-分 体型6(窓7) insect 0.71 偏0.52 町0 four 176KB 2.1s 押0

none・20星・9000 tick：町ができた星 15（はじめの町の中央値 90分）・かしこい命 16（30分）・陸 19（8分）・命 3分・できあがり 3分
体型：星ごとの数の中央値 5・窓に出た体型 5・1つの体型が7割以上の時間の中央値 0.34・7割以上が半分より長い星 7・窓の2〜3つが同じ体型の時間 中央値 0.21・それが半分より長い星 5・いちばん多い体型 floater6 blob5 quad2 biped2 serpent1 plantoid1 fish1 fluff1 insect1
体型の数の割合（星の平均）：blob 0.25・floater 0.25・quad 0.13・biped 0.08・fish 0.06・plantoid 0.05・crystal 0.05・insect 0.05・serpent 0.04・fluff 0.02・avian 0.01・digger 0.00／はじめが浮遊 10星→いちばん多い floater4 blob3 plantoid1 quad1 fish1／はじめが軟体→ floater2 biped2 blob2 serpent1 quad1 fluff1 insect1／絵に出ない首・くちばしの系統 0（0星）
季節：両方に命 7星・強い地域が高い 5・平均 0.72 と 赤道 0.46・終わった町の長さ 中央値 30分・セーブ中央値 189KB・1星 3秒
季節（後半の時間でならす）：両方に命 7星・強い地域が高い 7・平均 0.67 と 赤道 0.34・季節の強い陸の冬のきびしさ W 平均 0.605（16星）・温める／冷やすの名残 heatBias 中央値 0
```

## コマンド `node tools/balance.mjs --seeds 20 --ticks 9000 --player mix`（終わり 0・84秒）
```
bal-0 命3 陸6 賢12 町18分 体型3(窓3) blob 0.45 偏0.14 町10 four 315KB 5.8s 押76
bal-1 命3 陸8 賢27 町100分 体型5(窓6) blob 0.24 偏0.3 町8 four 210KB 4.8s 押73
bal-2 命3 陸7 賢12 町66分 体型6(窓8) blob 0.36 偏0.21 町10 four 250KB 4.4s 押76
bal-3 命3 陸5 賢12 町22分 体型3(窓8) crystal 0.66 偏0.29 町10 four 317KB 4.8s 押78
bal-4 命3 陸13 賢6 町62分 体型5(窓6) serpent 0.32 偏0.48 町6 polar 257KB 4.2s 押73
bal-5 命3 陸4 賢14 町16分 体型4(窓5) fish 0.4 偏0.1 町10 four 313KB 4.8s 押77
bal-6 命3 陸6 賢39 町79分 体型6(窓8) avian 0.53 偏0.04 町10 polar 232KB 3.9s 押73
bal-7 命3 陸13 賢80 町107分 体型8(窓8) digger 0.34 偏0.25 町2 orbit 194KB 3.2s 押73
bal-8 命3 陸4 賢47 町73分 体型3(窓5) floater 0.52 偏0.31 町4 polar 209KB 3s 押75
bal-9 命3 陸5 賢28 町53分 体型6(窓7) fish 0.41 偏0.15 町9 wetdry 232KB 4.3s 押75
bal-10 命3 陸6 賢31 町39分 体型9(窓9) floater 0.32 偏0.4 町10 mild 313KB 4.1s 押77
bal-11 命3 陸5 賢17 町31分 体型5(窓10) blob 0.49 偏0.15 町10 four 317KB 4.9s 押75
bal-12 命4 陸9 賢27 町43分 体型6(窓4) quad 0.33 偏0.53 町10 none 308KB 4s 押73
bal-13 命3 陸5 賢11 町43分 体型5(窓8) quad 0.37 偏0.1 町10 wetdry 308KB 4.4s 押72
bal-14 命3 陸4 賢8 町41分 体型6(窓7) biped 0.35 偏0.59 町10 none 313KB 4s 押76
bal-15 命3 陸7 賢12 町43分 体型5(窓5) plantoid 0.5 偏0.36 町10 four 309KB 4s 押73
bal-16 命5 陸8 賢62 町105分 体型4(窓8) plantoid 0.86 偏0.56 町10 polar 272KB 3.1s 押76
bal-17 命3 陸8 賢18 町46分 体型4(窓5) blob 0.39 偏0.25 町10 four 304KB 3.8s 押78
bal-18 命3 陸3 賢25 町32分 体型3(窓9) quad 0.39 偏0.1 町10 wetdry 314KB 4.3s 押76
bal-19 命3 陸5 賢17 町59分 体型3(窓8) crystal 0.83 偏0.57 町10 four 315KB 3.8s 押80

mix・20星・9000 tick：町ができた星 20（はじめの町の中央値 43分）・かしこい命 20（17分）・陸 20（6分）・命 3分・できあがり 3分
体型：星ごとの数の中央値 5・窓に出た体型 7・1つの体型が7割以上の時間の中央値 0.25・7割以上が半分より長い星 4・窓の2〜3つが同じ体型の時間 中央値 0.2・それが半分より長い星 2・いちばん多い体型 blob5 quad3 crystal2 fish2 floater2 plantoid2 serpent1 avian1 digger1 biped1
体型の数の割合（星の平均）：blob 0.19・floater 0.16・quad 0.13・plantoid 0.12・crystal 0.12・fish 0.08・serpent 0.06・biped 0.05・avian 0.05・digger 0.05・insect 0.00・theropod 0.00／はじめが浮遊 10星→いちばん多い blob4 floater2 quad2 digger1 biped1／はじめが軟体→ crystal2 fish2 plantoid2 blob1 serpent1 avian1 quad1／絵に出ない首・くちばしの系統 0（0星）
季節：両方に命 2星・強い地域が高い 2・平均 0.39 と 赤道 0.14・終わった町の長さ 中央値 30分・セーブ中央値 308KB・1星 4.1秒
季節（後半の時間でならす）：両方に命 7星・強い地域が高い 6・平均 0.69 と 赤道 0.64・季節の強い陸の冬のきびしさ W 平均 0.567（16星）・温める／冷やすの名残 heatBias 中央値 -0.3
```

## コマンド `node tools/build.mjs`（終わり 0・0秒）
```
書いた：assets/js-f40a546f23（89 モジュール・808KB ← 元 1336KB）
```
