# 報告 #815：【デバッグ】【voxel】ぺたぺたアイランドの総点検（試運転・バグ・見た目・重さ・連打）

- 調べたゲームのコミット：`107d1dd`
- 見たもの：バグ／見た目のズレ／重さ／連打。指定された `claude/hontou` を取り、`start`・`village`・`build`・`craft`・`trade`・`yuge`・`yukimatsuri`・`meisho`・`rndland`・`buildf` を中心に、地図とコードを点検した。画面の決まりは 390×844 と 820×1180 の CSS を点検した。
- 見られなかったもの：作業場に Python の Playwright と Pillow がなかったため、画面撮影、実際の連打、セーブの開き直し、起動時間・fps・描画回数は実行できなかった。決まりに従って追加インストールはしていない。したがって実機の手ざわりと、360×640・844×390・820×1180 での実画面の崩れは未確認。
- 数字：出口（index.html＋engine＋game＋assets の js・css）993.4KB・assets 全体 1222.5KB。大きい5つは `assets/three.c10ae547.js` 531.8KB、`assets/snd/day.1f5d3f04.mp3` 300.5KB、`assets/snd/night.8ddf2744.mp3` 268.4KB、`assets/snd/friend.490be7cd.mp3` 33.1KB、`assets/snd/lvup.4e2429f6.mp3` 27.8KB。base64 の絵 4個（`game/style.css` 内の小さい UI 用 SVG）。起動・こま数は未計測。

## 見つけたこと（重要度の高い順）

### 1. 係がないなかまが釣り大会のあとも「つり係」のままになる（バグ／重要度 中）

- どこ：`game/contest.js:16-23`（`contestStart`）、`game/contest.js:29-32`（`contestEnd`）、`game/penguins.js:12-26`（`mkEnt`・`mkHelper`）
- 出し方・見え方：係が `null` のなかまがいるセーブ（または `mkHelper` に係を渡さず作った状態）で、釣り大会を9時から終了まで進める。大会開始時は元の係を `h.cRole` に控えて全員を `fish` にするが、終了時は `if (h.cRole)` が真の子だけを戻す。その子は大会後もつり係のまま働く。係なしを表す `null` は、なかまの共通の初期値として実際に使われている。
- 証拠：`mkEnt` は `role: null` で作る。`contestStart` は `h.cRole = h.role` のあと `setRole(h, 'fish')` を行う。一方 `contestEnd` は `if (h.cRole)` を条件にするため、控えが `null` の場合は `setRole` も `delete h.cRole` も行われない。これは値の組み合わせだけで通る確定したコード経路。画面実行は上記の環境不足により未実施。
- 原因の見こみ：元の係が保存されたかどうかを、保存した値の truthy / falsy で判定している。`null` は正しい「係なし」の値だが falsy なので、「控えがない」と取り違える。
- 直し方の案：`cRole` というプロパティを持っているかで大会参加中を判定し、終了時は値が `null` でも `setRole(h, h.cRole)` してからプロパティを消す。開始時の二重実行防止も同じくプロパティの有無で判定する。

## 見つからなかった範囲

- `game/craft.js` の道具作成と交換は、決定のたびに材料・作成済み・交換済みを処理直前にも再確認しており、同期的な連打で二重取得する経路はコード点検では見つからなかった。
- `game/buildui.js` の決定は、建物を置いた直後に見本を消すため、同じ決定ボタンの連打で同じ建物を重ねて置く経路はコード点検では見つからなかった。
- `game/drift.js`・`game/lands.js`・`game/way.js` の、流氷を歩いて行ける岸へ付ける処理、予約マス、道をふさぐ判定を追った範囲では、新しい閉じ込め・海上立ち・重なりの確定経路は見つからなかった。
- JavaScript 全ファイルの構文検査は通った。見た目・fps・描画回数・実操作の連打については画面を動かせなかったため、「問題なし」とは判定していない。
