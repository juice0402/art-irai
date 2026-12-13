# 報告 #819：【デバッグ】【voxel】ぺたぺたアイランドの総点検（試運転2・動かし係あり）

- 調べたゲームのコミット：`36805b2`
- 見たもの：バグ／見た目のズレ／重さ／連打。動かし係の Chromium で、スマホ縦 390×844・小さいスマホ 360×640・スマホ横 844×390・iPad 820×1180 の `village`・`build`・`yukimatsuri`・`meisho`、30秒 monkey、セーブして開きなおす試験を確認し、関係するコードと照らした
- 見られなかったもの：iPad mini 5 実機の手ざわり。手元の環境には Python の Playwright がなく、動かし係と同じブラウザ試験の再実行はできなかった
- 数字：index.html 5KB・全部 1815KB（109こ）・base64 の絵と音 0こ。大きい順は `assets/three.c10ae547.js` 532KB・`assets/snd/day.1f5d3f04.mp3` 300KB・`assets/snd/night.8ddf2744.mp3` 268KB・`lab/penguin-lab.html` 55KB・`docs/MAP.md` 37KB。起動 0.24〜0.74秒。道具の計測は village 25回・yukimatsuri 40回・meisho 57回、計算 0.48〜0.54ms/こま、描画 3〜6ms（いずれも目標の描く回数60以内で、30fpsに必要な約33ms以内）。動かし係の画面上の fps 3〜10 は SwiftShader と計測処理を含む参考値

## 見つけたこと（重要度の高い順）

### 1. WebGL を消して戻すとシェーダーのエラーが1回出る（バグ／連打・重要度 中）

- どこ：`game/main.js:78-82`（`frame`）、`game/main.js:107-111`（WebGL context の見はり）
- 出し方・見え方：`python3 tools/monkey.py 30 --scene village`。途中で WebGL context を1.5秒消して戻したあともゲームは動いたが、コンソールに `Failed to execute 'shaderSource' on 'WebGL2RenderingContext': parameter 1 is not of type 'WebGLShader'.` が1回出た。`buildf` の同じ試験では出なかったため、毎回ではない
- 証拠：動かし係の `debug/voxel/819/dynamic.md` の village monkey 出力、終了画面 `debug/voxel/819/cmd-tools_out_monkey.png`。道具は `tools/monkey.py:50-57` で context の復帰直後から操作と描画を続け、`tools/monkey.py:47-48` で console error を拾っている
- 原因の見こみ：context が消えている間も `frame` が毎こま `vox.sync()` と `renderer.render()` を呼ぶ一方、見はりは秒数を数えるだけで描画を止めない。three.js がシェーダーを作り直す復帰処理と通常描画が重なる競合の見こみ
- 直し方の案：`webglcontextlost` から `webglcontextrestored` の復帰処理が終わるまでは `vox.sync()` と `renderer.render()` を呼ばず、復帰後の次の requestAnimationFrame から再開する。context 消失を30〜50回くり返して console error 0、3秒を越えた場合だけ今のセーブ→再読込になることを確かめる

### 2. iPad の広い島で「○○の おうち」が左端から切れる（見た目・重要度 低）

- どこ：`game/life.js:69-75`（`assignHomes`）、`engine/fx.js:35-39,72-79`（浮かぶ文字）、`game/style.css:119-120`（`#fx` と `.fl`）
- 出し方・見え方：iPad 820×1180 で `index.html?scene=yukimatsuri&dev=1` を開く。家を割り当てる起動時の文字のうち「モチの おうち」「ユキの おうち」「ハクの おうち」は全体が左端の外、「ルルの おうち」は左半分が外に出る。約1.2秒で消える一時表示だが、誰の家になったか読めない
- 証拠：`debug/voxel/819/2-ipad.png`。動かし係が測った左座標は順に -183・-126・-70・-20px。`#fx` は `overflow:hidden` で、投影した x 座標を画面内へ寄せずに `translate(-50%,-100%)` している
- 原因の見こみ：広い島全体を映す iPad の場面では、左端の仲間が画面の端に近い。浮かぶ文字の中心だけを3Dから投影し、文字幅を含めた左右の境界処理がないため
- 直し方の案：文字の幅を得たあと、表示 x を「幅の半分〜画面幅−幅の半分」に収める。世界の位置との関係が分かるよう、端へ寄せた場合は短い線や小さな三角を残す。4サイズの四辺に仲間を置き、普通・big・warn のすべてが切れないことを確かめる

## 今回は問題が見つからなかった所

- 30秒の乱暴な操作は village・buildf とも固まらず、buildf はエラー0。ボタン連打3周でも二重表示・固まり・セーブ数字の不正な変化は0こだった
- `yukimatsuri` はセーブ前後が「同じ」で、新しいエラー0。開きなおした場面も同じだった
- village・yukimatsuri・meisho は描く回数25・40・57で、指定の上限60以内。最大の meisho でも計算0.51ms/こま・描画6msだった。Actions の画面 fps はソフト描画の参考値なので、それだけを実機の30fps未達とは判定しない
- 動かし係が全サイズで挙げた50×30pxの「調整」は `?dev=1` だけに出る開発用ボタンなので、遊ぶ人の押しにくいボタンとしては数えなかった
