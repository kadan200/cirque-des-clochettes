# 移動サーカス《シルク・デ・クロシェット（Cirque des Clochettes）》

mosslet / かだん 主催のX参加型イベント「移動サーカス《シルク・デ・クロシェット》」（`#シルクデクロシェット散策`）の特設サイトです。

## 構成
- `index.html` — サイト本体（単一HTML・外部ビルド不要）
- `images/` — 背景・団長立ち絵（透過PNG）・エリア画像（外観/内観含む）・3面図資料（全24点）

## GitHub Pagesでの公開手順
1. GitHubで新規リポジトリを作成し、このフォルダ内の `index.html` と `images/`（および `README.md`）をアップロード（または `git push`）します。
2. リポジトリの **Settings → Pages → Build and deployment** で、Sourceを `Deploy from a branch`、Branchを `main` / `/ (root)` に設定して保存します。

## 「みんなの散策記録」に作品を載せる
トップ直下の記録欄には、タグ検索へのボタンと、選んだ作品の横カルーセルが入ります（最初は空で、「最初の記録は〜」の表示だけが出ます）。
1. 許可をもらった画像を、WebP（長辺1200px前後）にして `images/stroll/` に置きます。
2. `index.html` の `const STROLL_POSTS = [ ]` を探し、カッコの中に1件ずつ足します（末尾にカンマ）。
   例: `{ img: 'images/stroll/noel.webp', user: '@ユーザー名', note: 'ノエル', url: 'https://x.com/ユーザー名/status/1234567890123456789' },`
   - `img`: 画像のパス（必須）
   - `user`: 表示する名前（@から）
   - `note`: 一言。キャラクター名など（なくてもOK）
   - `url`: 元のXの投稿のURL（なくてもOK。あると「Xで投稿を見る」が出ます）
   - いまは開始前の賑やかしとして、`images/stroll/sample-01〜04.webp` の作例4件（`user: '作例'`）が入っています。本物の記録が集まったら、`STROLL_POSTS` のその4行を消してください（画像ファイルも消してOK）。
3. 1件でも入ると空の表示が消え、カルーセルが出ます。10枚までは丸いドット、それ以上は「3 / 12」の数字になります。
4. 公開したら、ヘッダーのメニューに「LOG」を足す（`index.html` のメニュー項目に `stroll-log` を追加）と見つけやすくなります。
- 画像は切り抜かず全体を表示します。タップすると拡大し、保存ボタンは出さず、元の投稿へのリンクだけを出します。
- 載せる前に、投稿者から**サイトへの画像の掲載**の許可をもらってください。クレジットと元投稿へのリンクは常に表示します。削除の希望があれば、その1件を消して公開し直します。
- 画像の枚数が増えるほど読み込みが増えます。多くなったら古いものを整理してください。
- `index.html` に新しいTailwindのクラスを足したときは、下の手順でCSSを作り直してください。

## 更新履歴（TOPの一行と、フッター上の更新一覧）
`index.html` の `SITE_UPDATES` の**いちばん上**に、1件足します（新しい順）。
例: `{ date: '12.25', top: 'TOPに出す短い文', items: [ { text: '更新一覧に出す文', link: 'gemini-style' } ] },`
- `top`: TOPの一行に出る短い文（30字前後）。最新の1件だけが使われ、押すと更新一覧へ飛びます（`topLink` でほかの場所も指定できます）。
- `items`: 更新一覧に並ぶ項目。`link` にページ内のid（例: `area-01`、`gemini-style`）を入れると、その場所へ飛ぶリンクになります。

## エリアの「プロンプトを見る」
各エリアのページの「プロンプトを見る」から、そのエリアの背景プロンプトを日本語・英語で読んでコピーできます。中身は `index.html` の `AREA_BG_PROMPTS`（ZIPやプロンプトメーカーと共通）です。行頭の `【外観】` や `[Exterior]` が、シート内のブロック名になります。「プロンプトメーカーへ」ボタンは、そのエリアをセットしてメーカーへ移動します。

## Gemini用スタイル（2種類）

「Gemini用スタイル」には、STYLE 01（舞台写真調）と STYLE 02（イラスト調）の2つが入っています。それぞれ共有リンク・「使う文」・作例を持ち、`index.html` の `#gemini-style` の中にあります。作例の拡大表示は `styleSamples`（番号は `data-open-style-sample`）で、画像は `images/style_sample_*.webp`（拡大用に同名の `.jpg` もあります）です。3つ目を足すときは、STYLE 02 のブロックをまとめて複製し、コピーボタンと `<pre>` のidを変えてください。

## ヘッダーのサブメニュー

ヘッダーの AREAS と PROMPT には、サブメニューがあります（PC・タブレットは重ねて開く形、スマホはメニューの▾で開く形）。
- AREAS の中身は `index.html` の `AREAS`（`shortNo` と `shortLabel`）から自動で作ります。エリアを足せば、メニューにも出ます。
- PROMPT の中身は、`index.html` の `nav-sub-prompt`（PC）と `mobile-sub-prompt`（スマホ）に、1項目ずつ書いてあります。飛び先は `data-scroll-to` にページ内のidを入れます。
- マウスの場合は乗せると開き、タッチ画面は1回目のタップで開いて2回目で親の項目へ飛びます。キーボードは Tab で開き、Esc で閉じます。

## スクロールの吸着（スナップ）

`#scroll-container` は、基本は「必ず吸着」（`y mandatory`）です。ただし、縦に長いセクション（画面の1.15倍より高い `.snap-flow`、いまは PROMPT と ASSETS）が画面に出ている間だけ、JSで「近いときだけ吸着」（`y proximity`）に切り替えます。長いセクションの途中で指を離したときに、次のセクションへ勝手に飛ぶのを防ぐためです。ほかのセクションの動きは変わりません。

## 背景画像の読み込み

エリア背景（`images/area_*.webp`、`areas_overview_map.webp`）は、最初のページ表示では読み込みません。`<img>` には `src` ではなく `data-src` を書いておき、`index.html` の `preloadBackgroundsAround()` が次のタイミングで `src` に切り替えます。

- いま見ているセクションの背景：すぐ
- 前後2つ先までのセクションの背景：読み込みが落ち着いてから（`requestIdleCallback`）

新しいエリアを足すときは、`renderAreaBackgrounds()` が自動で `data-src` を使うので、特別な作業は要りません。背景を直接 `<img>` で書き足す場合は `src` ではなく `data-src` にしてください。

## フォント（自前配信）
フォントは Google Fonts を使わず、`fonts/` の4ファイル（約210KB）を読み込んでいます（以前は約1.2MB）。
- 使っているのは3書体の通常の太さだけ：Shippori Mincho（日本語）、Cormorant Garamond（通常・斜体）、Jost。
- **サイトに新しい文字（特に漢字）を足したときは、`fonts/` を作り直してください。** 作り直さないと、その字だけ別の明朝体で表示されます。
  手順は `tools/subset_fonts.py` の冒頭に書いてあります（`pip install fonttools brotli` が必要です）。
- 「→」と「―」は、見た目をそろえるため日本語フォント側で描いています（スクリプトも同じ扱いです）。
- 4つのフォントはいずれも OFL ライセンスで、自前配信できます。

## 表示を軽くするための仕組み
- **画像**: 表示には `images/*.webp` を使い、保存用ダウンロード（ZIPや保存ボタン）には元のJPG/PNGを使います。画像を差し替えるときは、JPG/PNGとWebPの両方を `images/` に置いてください。
- **CSS**: Tailwindは、`tailwind.css`（コンパイル済み）を読み込んでいます。`index.html` に**新しいTailwindのクラス名を足したとき**だけ、次のコマンドで作り直してください（文章の書き換えだけなら不要です）。
  `npx tailwindcss@3.4.17 -c tailwind.config.js -i tailwind.input.css -o tailwind.css --minify`
  （`tailwind.config.js` で、hover系のクラスをマウスのある環境だけに効かせる設定を入れています。）
- **アイコン**: lucideのライブラリは読み込まず、使っている11個だけを `index.html` の `ICONS` に埋め込んでいます。新しいアイコンを使うときは、`ICONS` に足してください。
