# 動かした結果（#843・動かし係）

- ゲーム：juice0402/hoshikuzu（main・834b8ab）・見たもの：見た目・連打・重さ
- ブラウザ：GitHub Actions の chromium（swiftshader）。fps と時間は実機より遅めに出る（くらべる目安）

## ファイル
- 全部 2719KB（228こ）・index.html 27KB・base64 の絵と音 0こ
- 大きい順：docs/MAP.md 102KB・src/sim/world.js 101KB・src/view/land/critters.js 67KB・docs/concept/colony-window.webp 65KB・assets/js-d5bf775935/sim/world.js 58KB

## phone 390×844（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：phone.png・起動 0.23秒
- fps 60・長い処理 0回（[]ms）・DOM 320・メモリ 10MB・読みこみ {'count': 80, 'kb': 773}
- 見た目：小さいボタン・button.pb.ready 186×28 「集める」
- 見た目：画面の外にかかる・i.spark  [241, 823, 462, 835]
- 見た目：小さいボタン・button.pb 186×28 「引力を生む」
- 見た目：ボタンにかぶる物・button.pb  かぶる物 b 「引力を生む」
- 見た目：小さいボタン・button.pb.gold 186×28 「岩」
- 見た目：ボタンにかぶる物・button.pb.gold  かぶる物 b 「岩」
- （前の大きさと同じ見た目の気になる所 34こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：small.png・起動 0.2秒
- 見た目：画面の外にかかる・i.spark  [211, 619, 432, 631]
- （前の大きさと同じ見た目の気になる所 39こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：landscape.png・起動 0.21秒
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb.ready  かぶる物 div#turn 「集める」
- 見た目：画面の外にかかる・i.spark  [700, 369, 916, 381]
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb  かぶる物 div#turn 「引力を生む」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb.gold  かぶる物 div#turn 「岩」
- （前の大きさと同じ見た目の気になる所 36こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?era=life&menu=life）
- スクショ：ipad.png・起動 0.2秒
- fps 60・長い処理 1回（[53]ms）・DOM 320・メモリ 10MB・読みこみ {'count': 80, 'kb': 773}
- 見た目：画面の外にかかる・i.spark  [665, 1156, 891, 1174]
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.pb.corner  かぶる物 canvas#sky 「写す」
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・input  かぶる物 canvas#sky
- （前の大きさと同じ見た目の気になる所 27こは省いた）

## phone 390×844（http://127.0.0.1:8123/index.html?era=civ&acts=1&menu=civ）
- スクショ：1-phone.png・起動 0.22秒
- fps 60・長い処理 0回（[]ms）・DOM 320・メモリ 10MB・読みこみ {'count': 80, 'kb': 773}
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?era=civ&acts=1&menu=civ）
- スクショ：1-small.png・起動 0.2秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?era=civ&acts=1&menu=civ）
- スクショ：1-landscape.png・起動 0.21秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?era=civ&acts=1&menu=civ）
- スクショ：1-ipad.png・起動 0.21秒
- fps 60・長い処理 1回（[53]ms）・DOM 320・メモリ 10MB・読みこみ {'count': 80, 'kb': 773}
- （前の大きさと同じ見た目の気になる所 30こは省いた）

## phone 390×844（http://127.0.0.1:8123/index.html?crisis=asteroid&stage=peak&cp=0.6）
- スクショ：2-phone.png・起動 0.2秒
- fps 60・長い処理 0回（[]ms）・DOM 320・メモリ 10MB・読みこみ {'count': 80, 'kb': 773}
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?crisis=asteroid&stage=peak&cp=0.6）
- スクショ：2-small.png・起動 0.2秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?crisis=asteroid&stage=peak&cp=0.6）
- スクショ：2-landscape.png・起動 0.2秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?crisis=asteroid&stage=peak&cp=0.6）
- スクショ：2-ipad.png・起動 0.23秒
- fps 60・長い処理 1回（[50]ms）・DOM 320・メモリ 10MB・読みこみ {'count': 80, 'kb': 773}
- （前の大きさと同じ見た目の気になる所 30こは省いた）

## phone 390×844（http://127.0.0.1:8123/index.html?under=deep&season=0.75）
- スクショ：3-phone.png・起動 0.2秒
- fps 60・長い処理 0回（[]ms）・DOM 320・メモリ 10MB・読みこみ {'count': 80, 'kb': 773}
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?under=deep&season=0.75）
- スクショ：3-small.png・起動 0.2秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?under=deep&season=0.75）
- スクショ：3-landscape.png・起動 0.21秒
- （前の大きさと同じ見た目の気になる所 40こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?under=deep&season=0.75）
- スクショ：3-ipad.png・起動 0.2秒
- fps 60・長い処理 1回（[51]ms）・DOM 320・メモリ 10MB・読みこみ {'count': 80, 'kb': 773}
- 見た目：画面の外にかかる・i.spark  [665, 1156, 892, 1174]
- （前の大きさと同じ見た目の気になる所 29こは省いた）

## 連打（スマホ縦・http://127.0.0.1:8123/index.html?era=life&menu=life）
- 1回目：押した所 13こ（集める・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 2回目：押した所 14こ（集める・引力を生む・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 20こ（集める・引力を生む・岩・写す・星の あゆみ・音量・重さ・裏の数値・場面・閉じる・いつも60こまにする（はかる・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%）
- 最後の fps 60・スクショ renda-end.png
- セーブのキー：hoshikuzu.v1
- 変わった数字：40こ（hoshikuzu.v1.universe.tick 0→35・hoshikuzu.v1.universe.stardust 0→86.6・hoshikuzu.v1.universe.totalGathered 0→162・hoshikuzu.v1.universe.collectors 0→3・hoshikuzu.v1.universe.log[0].t None→2・hoshikuzu.v1.universe.log[1].t None→2・hoshikuzu.v1.universe.log[2].t None→2・hoshikuzu.v1.universe.log[3].t None→2・hoshikuzu.v1.universe.log[4].t None→3・hoshikuzu.v1.universe.log[5].t None→3・hoshikuzu.v1.universe.log[6].t None→3・hoshikuzu.v1.universe.log[7].t None→3）
- 開きなおし：スクショ reload.png・キーが同じ True・新しいエラー 0こ []

## 連打（スマホ縦・http://127.0.0.1:8123/index.html?era=civ&acts=1&menu=civ）
- 1回目：押した所 13こ（集める・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 2回目：押した所 14こ（集める・引力を生む・写す・星の あゆみ・音量・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 20こ（集める・引力を生む・岩・写す・星の あゆみ・音量・重さ・裏の数値・場面・閉じる・いつも60こまにする（はかる・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%）
- 最後の fps 60・スクショ 1-renda-end.png
- セーブのキー：hoshikuzu.v1
- 変わった数字：40こ（hoshikuzu.v1.universe.tick 0→34・hoshikuzu.v1.universe.stardust 0→85.4・hoshikuzu.v1.universe.totalGathered 0→162・hoshikuzu.v1.universe.collectors 0→3・hoshikuzu.v1.universe.log[0].t None→2・hoshikuzu.v1.universe.log[1].t None→2・hoshikuzu.v1.universe.log[2].t None→2・hoshikuzu.v1.universe.log[3].t None→2・hoshikuzu.v1.universe.log[4].t None→2・hoshikuzu.v1.universe.log[5].t None→3・hoshikuzu.v1.universe.log[6].t None→3・hoshikuzu.v1.universe.log[7].t None→3）
- 開きなおし：スクショ 1-reload.png・キーが同じ True・新しいエラー 0こ []

## コマンド `node tools/balance.mjs --seeds 20 --ticks 9000 --player none`（終わり 0・43秒）
```
bal-0 命4 陸6 賢30 町-分 体型6(窓5) hopper 0.45 偏0.22 町0 four 186KB 2.9s 押0
bal-1 命7 陸32 賢34 町58分 体型5(窓7) floater 0.68 偏0.1 町5 four 175KB 2.9s 押0
bal-2 命5 陸12 賢126 町148分 体型4(窓5) floater 0.62 偏0.76 町3 polar 159KB 1s 押0
bal-3 命4 陸13 賢59 町103分 体型6(窓4) blob 0.51 偏0.18 町3 four 165KB 2s 押0
bal-4 命6 陸7 賢37 町-分 体型6(窓8) blob 0.55 偏0.04 町0 polar 174KB 2.1s 押0
bal-5 命4 陸5 賢16 町108分 体型4(窓7) floater 0.6 偏0.06 町1 four 162KB 2.2s 押0
bal-6 命5 陸67 賢65 町68分 体型8(窓3) floater 0.33 偏0.46 町10 polar 210KB 2.6s 押0
bal-7 命4 陸42 賢43 町95分 体型5(窓4) insect 0.51 偏0.49 町10 orbit 218KB 2.1s 押0
bal-8 命5 陸8 賢12 町-分 体型6(窓5) floater 0.37 偏0.19 町0 polar 160KB 2.3s 押0
bal-9 命4 陸20 賢38 町62分 体型5(窓4) floater 0.44 偏0.17 町4 polar 165KB 2.3s 押0
bal-10 命4 陸6 賢43 町138分 体型4(窓6) blob 0.41 偏0.14 町1 four 176KB 2s 押0
bal-11 命4 陸7 賢52 町97分 体型6(窓7) blob 0.31 偏0.31 町10 four 177KB 1.6s 押0
bal-12 命4 陸5 賢22 町43分 体型7(窓7) insect 0.3 偏0.4 町10 mild 208KB 2.3s 押0
bal-13 命4 陸32 賢36 町109分 体型4(窓5) serpent 0.34 偏0.29 町4 wetdry 162KB 1.4s 押0
bal-14 命4 陸6 賢109 町-分 体型6(窓6) fish 0.71 偏0.37 町0 mild 153KB 1.7s 押0
bal-15 命4 陸6 賢42 町-分 体型5(窓4) floater 0.42 偏0.11 町0 four 155KB 1.8s 押0
bal-16 命5 陸8 賢59 町-分 体型3(窓4) fish 0.41 偏0.33 町0 four 163KB 1.7s 押0
bal-17 命4 陸7 賢82 町99分 体型7(窓3) floater 0.52 偏0.8 町10 four 190KB 1.2s 押0
bal-18 命5 陸7 賢30 町114分 体型5(窓6) fish 0.69 偏0.28 町4 four 174KB 1.7s 押0
bal-19 命4 陸20 賢20 町97分 体型5(窓5) blob 0.34 偏0.14 町8 four 178KB 1.8s 押0

none・20星・9000 tick：町ができた星 14（はじめの町の中央値 97分）・かしこい命 20（38分）・陸 20（7分）・命 4分・できあがり 4分
体型：星ごとの数の中央値 5・窓に出た体型 5・1つの体型が7割以上の時間の中央値 0.22・7割以上が半分より長い星 2・窓の2〜3つが同じ体型の時間 中央値 0.19・それが半分より長い星 4・いちばん多い体型 floater8 blob5 fish3 insect2 hopper1 serpent1
体型の数の割合（星の平均）：floater 0.22・blob 0.15・fish 0.12・serpent 0.09・quad 0.09・biped 0.08・plantoid 0.06・avian 0.05・insect 0.04・hopper 0.03・crystal 0.03・theropod 0.01・digger 0.01・bat 0.00・fluff 0.00／はじめが浮遊 13星→いちばん多い floater4 blob4 insect2 fish2 hopper1／はじめが軟体→ floater4 serpent1 fish1 blob1／絵に出ない首・くちばしの系統 0（0星）
季節：両方に命 6星・強い地域が高い 5・平均 0.72 と 赤道 0.39・終わった町の長さ 中央値 24分・セーブ中央値 174KB・1星 2秒
季節（後半の時間でならす）：両方に命 6星・強い地域が高い 4・平均 0.64 と 赤道 0.33・季節の強い陸の冬のきびしさ W 平均 0.593（16星）・温める／冷やすの名残 heatBias 中央値 0
```

## コマンド `node tools/balance.mjs --seeds 20 --ticks 9000 --player mix`（終わり 0・51秒）
```
bal-0 命4 陸6 賢12 町33分 体型5(窓6) biped 0.59 偏0.3 町10 four 295KB 4.2s 押75
bal-1 命7 陸13 賢29 町73分 体型6(窓6) blob 0.38 偏0.5 町10 four 231KB 3.2s 押73
bal-2 命5 陸9 賢22 町37分 体型7(窓6) insect 0.42 偏0.07 町10 four 307KB 3.3s 押75
bal-3 命4 陸8 賢42 町113分 体型7(窓5) serpent 0.38 偏0.66 町3 four 180KB 1.8s 押77
bal-4 命6 陸6 賢20 町28分 体型5(窓10) blob 0.43 偏0.3 町10 polar 312KB 3s 押73
bal-5 命4 陸6 賢10 町50分 体型4(窓2) crystal 0.84 偏0.99 町10 four 277KB 3.1s 押76
bal-6 命5 陸38 賢37 町117分 体型6(窓5) serpent 0.35 偏0.26 町3 polar 171KB 1.8s 押73
bal-7 命4 陸31 賢59 町-分 体型3(窓6) blob 0.76 偏0.67 町0 orbit 178KB 1.5s 押72
bal-8 命5 陸6 賢15 町43分 体型5(窓6) quad 0.3 偏0.27 町10 polar 287KB 2.7s 押74
bal-9 命4 陸15 賢31 町40分 体型5(窓6) biped 0.45 偏0.2 町3 four 183KB 2.5s 押74
bal-10 命4 陸4 賢58 町63分 体型8(窓11) plantoid 0.21 偏0.09 町7 wetdry 193KB 2.3s 押76
bal-11 命4 陸7 賢55 町92分 体型4(窓5) serpent 0.64 偏0.61 町10 four 234KB 2s 押73
bal-12 命4 陸5 賢48 町139分 体型7(窓7) crystal 0.4 偏0.58 町3 mild 178KB 2.1s 押72
bal-13 命4 陸8 賢37 町67分 体型4(窓5) crystal 0.86 偏0.41 町10 wetdry 274KB 2.7s 押72
bal-14 命4 陸6 賢16 町57分 体型5(窓8) quad 0.44 偏0.2 町10 mild 262KB 2.4s 押75
bal-15 命4 陸8 賢23 町48分 体型4(窓5) serpent 0.8 偏0.56 町10 four 283KB 2.4s 押72
bal-16 命5 陸8 賢9 町60分 体型6(窓4) blob 0.5 偏0.87 町9 wetdry 278KB 2.3s 押75
bal-17 命4 陸13 賢11 町15分 体型6(窓7) fish 0.46 偏0.14 町10 four 290KB 2.7s 押78
bal-18 命5 陸6 賢28 町92分 体型4(窓6) fish 0.39 偏0.11 町4 wetdry 202KB 2.2s 押75
bal-19 命4 陸8 賢28 町57分 体型6(窓6) serpent 0.53 偏0.45 町10 wetdry 285KB 2.4s 押79

mix・20星・9000 tick：町ができた星 19（はじめの町の中央値 57分）・かしこい命 20（28分）・陸 20（8分）・命 4分・できあがり 4分
体型：星ごとの数の中央値 5・窓に出た体型 6・1つの体型が7割以上の時間の中央値 0.3・7割以上が半分より長い星 7・窓の2〜3つが同じ体型の時間 中央値 0.31・それが半分より長い星 4・いちばん多い体型 serpent5 blob4 crystal3 biped2 quad2 fish2 insect1 plantoid1
体型の数の割合（星の平均）：serpent 0.20・blob 0.18・crystal 0.13・floater 0.13・fish 0.12・quad 0.10・biped 0.07・insect 0.02・plantoid 0.02・avian 0.02・digger 0.01・hopper 0.00・theropod 0.00・bat 0.00／はじめが浮遊 13星→いちばん多い serpent4 blob3 fish2 biped1 plantoid1 crystal1 quad1／はじめが軟体→ crystal2 insect1 quad1 biped1 blob1 serpent1／絵に出ない首・くちばしの系統 0（0星）
季節：両方に命 3星・強い地域が高い 3・平均 0.65 と 赤道 0.49・終わった町の長さ 中央値 31分・セーブ中央値 262KB・1星 2.4秒
季節（後半の時間でならす）：両方に命 7星・強い地域が高い 4・平均 0.61 と 赤道 0.54・季節の強い陸の冬のきびしさ W 平均 0.484（17星）・温める／冷やすの名残 heatBias 中央値 -0.2
```

## コマンド `node tools/build.mjs`（終わり 0・0秒）
```
書いた：assets/js-d5bf775935（81 モジュール・751KB ← 元 1238KB）
```
