# 動かした結果（#828・動かし係）

- ゲーム：juice0402/game-hinagata（main・be6beaf）・見たもの：見た目・連打・重さ
- ブラウザ：GitHub Actions の chromium（swiftshader）。fps と時間は実機より遅めに出る（くらべる目安）

## ファイル
- 全部 225KB（61こ）・index.html 64KB・base64 の絵と音 0こ
- 大きい順：index.html 64KB・tools/build.mjs 11KB・tools/mash.py 8KB・tests/save.test.mjs 8KB・src/core/sound.js 8KB

## phone 390×844（http://127.0.0.1:8123/index.html?scene=play&seed=7）
- スクショ：phone.png・起動 0.27秒
- fps 60・長い処理 1回（[240]ms）・DOM 82・メモリ 10MB・読みこみ {'count': 0, 'kb': 0}

## small 360×640（http://127.0.0.1:8123/index.html?scene=play&seed=7）
- スクショ：small.png・起動 0.1秒

## landscape 844×390（http://127.0.0.1:8123/index.html?scene=play&seed=7）
- スクショ：landscape.png・起動 0.04秒
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.btn.small  かぶる物 div#rotate 「やめる」

## ipad 820×1180（http://127.0.0.1:8123/index.html?scene=play&seed=7）
- スクショ：ipad.png・起動 0.04秒
- fps 60・長い処理 0回（[]ms）・DOM 82・メモリ 10MB・読みこみ {'count': 0, 'kb': 0}

## phone 390×844（http://127.0.0.1:8123/index.html?scene=shop）
- スクショ：1-phone.png・起動 0.03秒
- fps 60・長い処理 0回（[]ms）・DOM 89・メモリ 10MB・読みこみ {'count': 0, 'kb': 0}

## small 360×640（http://127.0.0.1:8123/index.html?scene=shop）
- スクショ：1-small.png・起動 0.04秒

## landscape 844×390（http://127.0.0.1:8123/index.html?scene=shop）
- スクショ：1-landscape.png・起動 0.03秒
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.btn  かぶる物 div#rotate 「もどる」
- （前の大きさと同じ見た目の気になる所 3こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?scene=shop）
- スクショ：1-ipad.png・起動 0.04秒
- fps 60・長い処理 0回（[]ms）・DOM 89・メモリ 10MB・読みこみ {'count': 0, 'kb': 0}

## phone 390×844（http://127.0.0.1:8123/index.html?scene=settings）
- スクショ：2-phone.png・起動 0.03秒
- fps 60・長い処理 0回（[]ms）・DOM 80・メモリ 10MB・読みこみ {'count': 0, 'kb': 0}

## small 360×640（http://127.0.0.1:8123/index.html?scene=settings）
- スクショ：2-small.png・起動 0.03秒

## landscape 844×390（http://127.0.0.1:8123/index.html?scene=settings）
- スクショ：2-landscape.png・起動 0.03秒
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・input  かぶる物 div#rotate
- （前の大きさと同じ見た目の気になる所 5こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?scene=settings）
- スクショ：2-ipad.png・起動 0.03秒
- fps 60・長い処理 0回（[]ms）・DOM 80・メモリ 10MB・読みこみ {'count': 0, 'kb': 0}

## phone 390×844（http://127.0.0.1:8123/index.html?scene=result）
- スクショ：3-phone.png・起動 0.03秒
- fps 60・長い処理 0回（[]ms）・DOM 80・メモリ 10MB・読みこみ {'count': 0, 'kb': 0}

## small 360×640（http://127.0.0.1:8123/index.html?scene=result）
- スクショ：3-small.png・起動 0.04秒

## landscape 844×390（http://127.0.0.1:8123/index.html?scene=result）
- スクショ：3-landscape.png・起動 0.03秒
- 見た目：ボタンが画面いっぱいの物の下（前の画面に隠れている？）・button.btn.big  かぶる物 div#rotate 「もう一回」
- （前の大きさと同じ見た目の気になる所 1こは省いた）

## ipad 820×1180（http://127.0.0.1:8123/index.html?scene=result）
- スクショ：3-ipad.png・起動 0.03秒
- fps 60・長い処理 0回（[]ms）・DOM 80・メモリ 10MB・読みこみ {'count': 0, 'kb': 0}

## 連打（スマホ縦・http://127.0.0.1:8123/index.html?scene=play&seed=7）
- 1回目：押した所 10こ（やめる・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 2回目：押した所 10こ（やめる・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 3回目：押した所 10こ（やめる・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 最後の fps 60・スクショ renda-end.png
- セーブのキー：
- 変わった数字：0こ（）
- 開きなおし：スクショ reload.png・キーが同じ True・新しいエラー 0こ []

## 連打（スマホ縦・http://127.0.0.1:8123/index.html?scene=shop）
- 1回目：押した所 3こ（30 コイン・120 コイン・もどる）
- 2回目：押した所 4こ（はじめる・お店・遊び方・設定）
- 3回目：押した所 10こ（やめる・canvas 20%,25%・canvas 20%,50%・canvas 20%,75%・canvas 50%,25%・canvas 50%,50%・canvas 50%,75%・canvas 80%,25%・canvas 80%,50%・canvas 80%,75%）
- 最後の fps 60・スクショ 1-renda-end.png
- セーブのキー：
- 変わった数字：0こ（）
- 開きなおし：スクショ 1-reload.png・キーが同じ True・新しいエラー 0こ []

## コマンド `npm test`（終わり 0・6秒）
```
✔ resetAll で .broken と前の版も消して opt は残す (0.196607ms)
✔ markDirty を何回呼んでも1秒の中に書くのは1回 (1050.260278ms)
✔ int に NaN・Infinity・字を入れたら既定の値になる (1.602331ms)
✔ int に範囲の外と小数を入れたら範囲内の整数になる (0.19244ms)
✔ num に NaN・Infinity・字を入れたら既定の値になる (0.246502ms)
✔ num に範囲の外と小数を入れたら範囲内の数になる (0.15869ms)
✔ bool に真偽値でない物を入れたら既定の値になる (0.212541ms)
✔ str に長い字を入れたら決めた長さで切る (0.175245ms)
✔ str に choices にない字を入れたら既定の値になる (0.109366ms)
✔ list に長い並びを入れたら頭から決めた数だけ残す (0.795281ms)
✔ list の中にこわれた値を入れたら中の形でそろえる (0.193432ms)
✔ map に多く入れたら新しい方を残す (0.39081ms)
✔ map に使えない名前を入れたら残さない (0.196307ms)
✔ 入れ子にこわれた値を入れたら奥の形までそろえる (0.123427ms)
✔ fresh を呼んだら既定の値だけの新しい物を返す (0.207073ms)
03:50:35 error 買う：x（お金はもどした）
03:50:35 error ごほうび run-2：x
03:50:35 error grant の id が使えない：aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
03:50:35 error grant の id が使えない：bad id!
✔ add：正の整数だけ足す（マイナス・NaN・Infinity・字は足さない・小数は切る） (1.151169ms)
✔ add：上限をこえない (0.157147ms)
✔ spend：足りないときは引かない・give も呼ばない (0.167443ms)
✔ spend：give がエラーなら、引いた分をもどす (0.749422ms)
✔ grant：同じ id は1回だけ（連打・二重の enter） (0.333584ms)
✔ grant：fn がエラーなら印を残さない（もう一度もらえる） (0.248446ms)
✔ add(0) を呼んだら足さない (0.13214ms)
✔ spend(0) を呼んだら引かない (0.142976ms)
✔ spend にマイナスや NaN を渡したら引かない (0.168014ms)
✔ spend に give がなくてもお金を引く (0.21844ms)
✔ grant の id が長すぎたら受けない (0.208705ms)
✔ grant の id に使えない字があったら受けない (0.193693ms)
✔ grant の印が500をこえたら古い方から消す (6.508291ms)
ℹ tests 78
ℹ suites 0
ℹ pass 78
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 5266.896003
```

## コマンド `python3 tools/mash.py 20`（終わり 0・86秒）
```
820x1180 round 1 さわった btn2416 tap2310 two727 swipe811 cancel405・動いている・セーブの数 OK・もどれた
820x1180 round 2 さわった btn2434 tap2303 two717 swipe822 cancel401・動いている・セーブの数 OK・もどれた
390x844 round 1 さわった btn2419 tap2313 two730 swipe818 cancel404・動いている・セーブの数 OK・もどれた
390x844 round 2 さわった btn2435 tap2307 two718 swipe823 cancel402・動いている・セーブの数 OK・もどれた
エラーなし
```
- できた画像：cmd-tools_out_mash-390x844.png・cmd-tools_out_mash-820x1180.png

## コマンド `python3 tools/savecheck.py`（終わり 0・13秒）
```
開きなおし 同じ
前の版 OK
こわれたセーブ OK
```

## コマンド `python3 tools/perf.py`（終わり 0・17秒）
```
title 起動 22ms・60fps・長い処理 0こ 最大 0ms・DOM 80
play 起動 19ms・60fps・長い処理 0こ 最大 0ms・DOM 82
result 起動 21ms・60fps・長い処理 0こ 最大 0ms・DOM 80
shop 起動 17ms・60fps・長い処理 0こ 最大 0ms・DOM 89
settings 起動 21ms・60fps・長い処理 0こ 最大 0ms・DOM 80
出口 index.html 64KB・assets 0KB
エラーなし
```
