# 動かした結果（#837・動かし係）

- ゲーム：juice0402/penguin-island（claude/codex-833・0b676f9）・見たもの：見た目・連打
- ブラウザ：GitHub Actions の chromium（swiftshader）。fps と時間は実機より遅めに出る（くらべる目安）

## ファイル
- 全部 1816KB（109こ）・index.html 5KB・base64 の絵と音 0こ
- 大きい順：assets/three.c10ae547.js 532KB・assets/snd/day.1f5d3f04.mp3 300KB・assets/snd/night.8ddf2744.mp3 268KB・lab/penguin-lab.html 55KB・docs/MAP.md 37KB

## phone 390×844（http://127.0.0.1:8123/index.html?scene=buildf&dev=1）
- スクショ：phone.png・起動 0.67秒
- 見た目：小さいボタン・button#tuneBtn.glass 50×30 「調整」

## small 360×640（http://127.0.0.1:8123/index.html?scene=buildf&dev=1）
- スクショ：small.png・起動 0.53秒
- （前の大きさと同じ見た目の気になる所 1こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?scene=buildf&dev=1）
- スクショ：landscape.png・起動 0.52秒
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.bc  かぶる物 canvas 「苗木 1 2日で 木に」
- （前の大きさと同じ見た目の気になる所 1こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?scene=buildf&dev=1）
- スクショ：ipad.png・起動 0.61秒
- （前の大きさと同じ見た目の気になる所 2こは省いた）

## phone 390×844（http://127.0.0.1:8123/index.html?scene=build&dev=1）
- スクショ：1-phone.png・起動 0.47秒
- （前の大きさと同じ見た目の気になる所 1こは省いた）

## small 360×640（http://127.0.0.1:8123/index.html?scene=build&dev=1）
- スクショ：1-small.png・起動 0.44秒
- （前の大きさと同じ見た目の気になる所 1こは省いた）

## landscape 844×390（http://127.0.0.1:8123/index.html?scene=build&dev=1）
- スクショ：1-landscape.png・起動 0.42秒
- （前の大きさと同じ見た目の気になる所 1こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?scene=build&dev=1）
- スクショ：1-ipad.png・起動 0.44秒
- （前の大きさと同じ見た目の気になる所 1こは省いた）

## 連打（スマホ縦・http://127.0.0.1:8123/index.html?scene=buildf&dev=1）
- 1回目：押した所 22こ（Lv 6 6 6 8 10 ・せってい・調整・くらし・工房・かざり・大工事・ゆきだるま 2 みんなが お・ランタン 1 夜を てらす・あそびの すべり台 3 1 ・移す・こわす・とじる・canvas 20%,25%・canvas 20%,50%）
- 2回目：押した所 13こ（Lv 6 0 4 8 0 3・せってい・調整・建てる・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 19こ（Lv 7 3 8 10 8 ・せってい・調整・くらし・工房・かざり・大工事・移す・こわす・とじる・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%）
- 最後の fps 5・スクショ renda-end.png
- セーブのキー：
- 変わった数字：0こ（）
- 開きなおし：スクショ reload.png・キーが同じ True・新しいエラー 0こ []

## 連打（スマホ縦・http://127.0.0.1:8123/index.html?scene=build&dev=1）
- 1回目：押した所 20こ（Lv 5 5 6 3 4 0・せってい・調整・くらし・工房・かざり・大工事・イグルー 6 2人の おうち・回す・やめる・決める・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%）
- 2回目：押した所 13こ（Lv 6 3 13 3 1 ・せってい・調整・建てる NEW・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 20こ（Lv 6 8 18 3 1 ・せってい・調整・くらし・工房・かざり・大工事・たき火の広場 30 20 1・移す・こわす・とじる・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%）
- 最後の fps 6・スクショ 1-renda-end.png
- セーブのキー：
- 変わった数字：0こ（）
- 開きなおし：スクショ 1-reload.png・キーが同じ True・新しいエラー 0こ []

## コマンド `python3 tools/monkey.py 30 --size 844x390 --scene buildf`（終わり 0・44秒）
```
tools/out/monkey.png 844x390 buildf tap854 btn320 drag198 pinch135 cancel62 動いている
エラーなし
```
- できた画像：cmd-tools_out_monkey.png

## コマンド `python3 tools/monkey.py 30 --size 360x640 --scene buildf`（終わり 0・42秒）
```
tools/out/monkey.png 360x640 buildf tap1048 btn396 drag246 pinch161 cancel66 動いている
エラーなし
```
