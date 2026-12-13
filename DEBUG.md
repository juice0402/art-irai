# Codex への決まり（デバッグの頼み・12/13〜）

題が「【デバッグ】」で始まる issue から @codex で頼まれたときは、絵は描かずに、この決まりだけで動く。お仕事は「その issue のバグを、そのゲームのコードで直して、直し（パッチ）をこのリポジトリに PR で出す」だけ。ゲームのリポジトリには送らない（取りこむのはゲームのチャット。絵と同じ形）。

## 何を直すか
- 頼まれた issue の本文とコメントを読む。本文の「ゲーム」に書いてあるリポジトリ（juice0402/<リポジトリ>）のバグを直す。ほかの issue・ほかのゲームはさわらない
- 直すのは、その issue のバグだけ（1回の作業で1つ）
- その issue の PR がもうあって、あとから「直して」の頼みがあれば、同じブランチに足す（新しい PR は作らない）

## 手順
1. 送れるか先に確かめる。このリポジトリで、ブランチ fix/debug-<issue の番号> を作って送る。失敗したら直さずに、エラーの1行目だけ報告して止まる
```
git checkout -b fix/debug-<issue の番号>
git push "https://x-access-token:${GH_TOKEN}@github.com/juice0402/art-irai.git" HEAD:refs/heads/fix/debug-<issue の番号>
```
2. ゲームを取ってくる（このリポジトリの外のフォルダに。ゲームのリポジトリは公開なのでカギは要らない）
```
git clone --depth 50 https://github.com/juice0402/<リポジトリ>.git /tmp/game
```
3. ゲームの AGENTS.md・CLAUDE.md・docs/MAP.md があれば先に読む。地図 → 検索（grep -n）→ 見つかった所の前後だけ読む。base64 の行（data:image・data:audio）・ビルドで作ったファイル・dist・ロックファイルは読まない
4. issue の「出し方」で、できればテストか小さなスクリプトでバグを出してから直す。出せないときは、コードを読んで原因を確かめる
5. /tmp/game で直す。直すのはバグの所だけ。ついでの書き直し・整形・名前の変更・ファイルの分け直しをしない
6. 確かめる：issue の「確かめ方」のコマンド（書いていなければ、package.json に test・build があれば動かす。npm のパッケージを足さないと動かないときは、動かせなかったと書く）。index.html をビルドで作るゲーム（src/ と tools/build がある）は、src/ を直してビルドし、両方をコミットする
7. /tmp/game でコミットして、パッチをこのリポジトリに置く
```
cd /tmp/game && git add -A && git commit -m "直し：<issue の題>"
git format-patch -1 --stdout > <このリポジトリ>/debug/<記号>/debug-<issue の番号>.patch
```
8. 同じ場所に `debug/<記号>/debug-<issue の番号>.md`（報告）を書く：直したゲームのコミット（clone したときの main の7けた）・原因（ファイルと行の目安・なぜ起きたか）・直したこと・確かめたこと（コマンドと結果）・確かめられなかったこと（実機の手ざわり・見た目など）
9. このリポジトリでコミットして、1. と同じ `git push`（`--force` は使わない）
10. PR を API で作る。base は main。題「直し：<issue の題>（#<issue の番号>）」・本文は 8. の報告。`pr.json` はコミットしない
```
curl -sS -X POST -H "Authorization: Bearer ${GH_TOKEN}" -H "Accept: application/vnd.github+json" https://api.github.com/repos/juice0402/art-irai/pulls -d @pr.json
```
11. 最後の報告に、PR の番号を書く

## 守ること
- 変えない：セーブのキーと形・遊ぶ人が開く index.html の場所とファイル名・RELEASES.md・タグ・.github/ のワークフロー・絵と音のファイル
- このリポジトリの main に push しない・マージしない。`debug/` のほかは変えない（requests/・sources/・out/・README.md・AGENTS.md・DEBUG.md）
- ゲームのリポジトリには何も送らない
- トークンの文字は、表示・ファイル・コミット・PR・コメントのどこにも書かない
- 直せなかったら、PR を出さずに、わかったこと（原因の見こみ・試したこと・足りない情報）を報告して止まる。あてずっぽうの直しで PR を出さない
- ゲームのリポジトリの決まり（年齢区分・お金やガチャのしくみなど）に従う
