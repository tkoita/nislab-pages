# NISLab 研究室紹介ページ（公開用）

同志社大学 理工学部 情報システムデザイン学科 ネットワーク情報システム研究室（小板・小比賀研究室）の研究室紹介ページです．
3つとも同じ研究室の紹介で，入口と語り方だけがちがいます．順番はなく，どこから見てもかまいません．

入口：https://tkoita.github.io/nislab-pages/

- しくみで知る（ばらばら → つなぐ → 動いた → どこから始める？）：https://tkoita.github.io/nislab-pages/story1.html
- 物語で知る（洪水の夜，1人を見つけるまで）：https://tkoita.github.io/nislab-pages/story2.html
- 4年間で知る（知る → つくる → 発表する → 羽ばたく）：https://tkoita.github.io/nislab-pages/story3.html

どのページも，最初の画面は研究室紹介（ロゴと紹介動画）で，開くたびに10種類のデザインから1つがランダムに選ばれます（URLの末尾に `?d=3` のように1〜10を付けると，そのデザインに固定）．

story1〜3.html は，原本（tkoita/movie の labpage，private）から書き出したものです．

## 飾りを減らした版（v2/）

能勢山くんの意見（デザインや文言にAI特有の表現が多い．統一感を保ちつつ装飾は最低限に，抽象的・誇張的な表現や極度に具体的な表現は避ける）を受けて作った，別の版です（2026-12-17）．上の版はそのまま残しています．

入口：https://tkoita.github.io/nislab-pages/v2/

- しくみで知る：https://tkoita.github.io/nislab-pages/v2/story1.html
- 研究の例で知る（洪水のとき，ドローンで人を探す）：https://tkoita.github.io/nislab-pages/v2/story2.html
- 4年間で知る：https://tkoita.github.io/nislab-pages/v2/story3.html

- 白地・1書体（Noto Sans JP）．色は4つの技術（IoT・CLOUD・AI・CROWD）の印にだけ使い，雰囲気は研究室の写真で伝える
- 動く背景・光る縁・グラデーションの文字・文字化けの演出・10種類の最初の画面・カーソルのキラキラは使わない
- 文はです・ます調．数字は1か所に1つまで
- 文言は `v2/build.py` にまとめてあり，`python3 v2/build.py` で4つのHTMLを書き出す（HTMLを直接直さない）．見た目は `v2/site.css`
- 学籍番号の入口（assets/gate.js）と閲覧ログ（assets/track.js）は上の版と共通．ログのページ名は `v2/index`・`v2/story1` のようにフォルダ名付きで記録され，区切りは各セクションの `data-part` の名前になる

## マウスカーソルのキラキラ（assets/cursor.js）

研究室のアドベントカレンダー（nisk.doshisha.ac.jp）の雪のカーソルにならって，入口ごとにちがうカーソルとキラキラを付けています．

| ページ | カーソル | 動かすと | クリック（スマホはタップ） |
|---|---|---|---|
| しくみで知る（story1） | 4色の線がのびた光るノード | 4色（IoT・CLOUD・AI・CROWD）の点が出て，近いものどうし・カーソルと線でつながる | 点が四方へ広がる |
| 物語で知る（story2） | ドローンの照準 | 雨の光のすじが降り，金の波紋が広がる | 波紋が3重に広がり，「発見」のロックオン |
| 4年間で知る（story3） | 彗星 | 星がまたたきながら舞い上がる | 星が翼のように左右へ広がる |
| 入口（index） | ふつうのまま | 小さな光が雪のように舞い落ちる．3つの入口の上では，その入口のカーソルとキラキラに切り替わる | ぱっと広がる |

- 「動きを減らす」設定のブラウザでは，キラキラは出さずにカーソルの形だけ変えます
- story1〜3.html を書き出し直したときは，`<!-- cursor:start -->` から `<!-- cursor:end -->` までの1行（gate の行の直前）を付け直してください．入口の index.html では，3つの `.pw` にある `data-cursor="logic"`（story／journey）も残してください
