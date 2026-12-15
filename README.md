# 移動サーカス《シルク・デ・クロシェット（Cirque des Clochettes）》

mosslet / かだん 主催のX参加型イベント「移動サーカス《シルク・デ・クロシェット》」（`#シルクデクロシェット散策`）の特設サイトです。

## 構成
- `index.html` — サイト本体（単一HTML・外部ビルド不要）
- `images/` — 背景・団長立ち絵（透過PNG）・エリア画像（外観/内観含む）・3面図資料（全24点）

## GitHub Pagesでの公開手順
1. GitHubで新規リポジトリを作成し、このフォルダ内の `index.html` と `images/`（および `README.md`）をアップロード（または `git push`）します。
2. リポジトリの **Settings → Pages → Build and deployment** で、Sourceを `Deploy from a branch`、Branchを `main` / `/ (root)` に設定して保存します。

## 「みんなの散策記録」に投稿を載せる
トップ直下の記録欄には、タグ検索へのボタンと、選んだ投稿の埋め込みが入ります。
1. `index.html` の `const STROLL_POSTS = [ ]` を探します。
2. カッコの中に、載せたい投稿のURLを1行ずつ足します（末尾にカンマ）。
   例: `'https://x.com/ユーザー名/status/1234567890123456789',`
3. 1件でも入ると「最初の記録は〜」の表示が消え、Xの公式埋め込みで投稿が並びます。
- 投稿が増えたら、古いものを消して数を絞ると表示が軽くなります。
- 載せる前に、投稿者へ一言声をかけておくと安心です。

## 表示を軽くするための仕組み
- **画像**: 表示には `images/*.webp` を使い、保存用ダウンロード（ZIPや保存ボタン）には元のJPG/PNGを使います。画像を差し替えるときは、JPG/PNGとWebPの両方を `images/` に置いてください。
- **CSS**: Tailwindは、`tailwind.css`（コンパイル済み）を読み込んでいます。`index.html` に**新しいTailwindのクラス名を足したとき**だけ、次のコマンドで作り直してください（文章の書き換えだけなら不要です）。
  `npx tailwindcss@3.4.17 -c tailwind.config.js -i tailwind.input.css -o tailwind.css --minify`
  （`tailwind.config.js` で、hover系のクラスをマウスのある環境だけに効かせる設定を入れています。）
- **アイコン**: lucideのライブラリは読み込まず、使っている11個だけを `index.html` の `ICONS` に埋め込んでいます。新しいアイコンを使うときは、`ICONS` に足してください。
