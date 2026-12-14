# 報告 #846：【デバッグ】【hoshi】たしかめ：#843
- 状態：見つけつくした
- 調べたゲームのコミット：0eac7bf
- 見たもの：前の報告 #843 の 1・2・3 のたしかめ／バグ／見た目のズレ／連打（変更された `src/main.js`・`src/view/ui.js`・`src/view/room.js`・`src/sim/save-check.js`・`src/index.html` とそのまわり、390×844・360×640・844×390・820×1180）
- 見られなかったもの：OS が実際にアプリを閉じる経路、Android・iOS 実機の親指での手ざわり
- 数字：全部 2732KB（231こ）・index.html 29KB・base64 の絵と音 0こ・起動 0.31〜0.40秒・連打後 60fps。大きい順は docs/MAP.md 103KB、src/sim/world.js 101KB、src/view/land/critters.js 67KB、docs/concept/colony-window.webp 65KB、assets/js-bf45234c55/sim/world.js 58KB
- 動かし係：2 URL でエラー 0こ・連打で固まり 0回・開きなおし後もセーブ一致。機械的な見た目候補 306こは、横向きの覆い・全面 canvas とその上の UI・画面外まで流れて消える光の粒・同じ要素の重複検出で、スクショと CSS による確認で新しいズレなし

## 見る所の表
| 画面・場面／ファイル | バグ | 見た目 | 重さ | 連打 |
|---|---|---|---|---|
| #843-1 pagehide 保存／`main.js` | 直った | 対象外 | 対象外 | 見た・なし |
| #843-2 こわれたセーブ／`main.js`・`save-check.js` | 直った | 見た・なし | 見た・なし | 見た・なし |
| #843-3 下のボタン／`room.js`・`index.html` | 見た・なし | 直った | 対象外 | 見た・なし |
| U1 親から中への光／`main.js`・`ui.js`・`index.html` | 見た・なし | 見た・なし | 見た・なし | 見た・なし |
| 2回目：開閉の途中・親の切りかえ・連打・画面を隠す→戻す・開きなおし | 新規なし | 新規なし | 新規なし | 新規なし |

## 前の報告のたしかめ
### 1. `pagehide` の保存条件が閉じる時と逆：直った
- `src/main.js:559` は `pagehide` で条件なしに `save` を呼ぶ。`save` は隠れている時に `last` だけ動かさず、`persist` 自体は必ず行うため、#843-1 で指摘した `document.hidden === true` の閉じ方でも保存する。
- すぐ確かめる方法：操作直後に `window.dispatchEvent(new PageTransitionEvent('pagehide'))` だけを送り、`hoshikuzu.v1` の中身が更新されるか見る。

### 2. 形のこわれた「版1」セーブ：直った
- `src/main.js:53-65` が `usableUniverse` で使えるか調べ、使えない時は元の文字を `hoshikuzu.v1.broken` にとってから新しい宇宙を作る。`src/sim/save-check.js:7-17` は必須の種・時間・星屑を見たうえ、写しで1歩だけ進めて `view` まで通るかを見る。
- 指定のこわれた形はテストで使用不可になり、動かし係でも新しいエラーは 0こ。
- すぐ確かめる方法：`localStorage.setItem('hoshikuzu.v1','{"universe":{"schemaVersion":1},"mode":"window"}')` のあとに開きなおし、新しい宇宙になることと `hoshikuzu.v1.broken` に元の文字があることを見る。

### 3. 主操作ボタンの押せる高さ 28px：直った
- `src/view/room.js:14-18` と `src/main.js:103-106` は、窓の下に入る範囲で行の間を 44px まで広げる。`src/index.html:37-44` は見える文字と線の高さを変えず、透明な上側だけを足してボタンの高さを行間と同じにする。
- 390×844 は 44px、場所の少ない寸法も前の高さ＋すき間より狭くならず、隣の当たり判定とは重ならない。
- すぐ確かめる方法：390×844 で `index.html?era=life&menu=life` を開き、下の `.pb.in` それぞれの `getBoundingClientRect()` が高さ 44px で、隣と交わらないことを見る。

## 見つけたこと
- 新しいものは見つからなかった。
- U1 は `src/main.js:124-130,196-199` で、親ごとの済みを `hoshikuzu.taught` の配列に保存し、本当に開いた時だけ光を予約する。`src/view/ui.js:85-103` は中ボタンの行だけへ枝を作り、終わった DOM を消す。素早い開閉では閉じた画面へ出さず、親の切りかえでは最後に開いた親だけを候補にするため、二重に出る経路は見つからなかった。
- `src/index.html:110-121` の光は `pointer-events: none`、後始末つきの短い CSS animation で、押す場所を塞がない。`prefers-reduced-motion` では出さない。動かし係の連打後もエラー 0こ・60fps・開きなおし成功だった。

— 報告おわり（見つけたこと 0こ・助言 0こ・見つけつくした）
