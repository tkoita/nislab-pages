#!/usr/bin/env python3
"""v3/ の4つのHTMLと，トップ（index.html・story1〜3.html）を，v1/ の版から書き出す．

2026-12-18 の学生との打合せ（3つのHTMLのレビュー）を受けた版．
2026-12-19 から，トップも v3 と同じ中身にした（QRコードと表示URLだけトップのもの）．
置き換える前のトップの版は v1/ に移し，これを原本として読む．v2/ はそのまま．

    python3 v3/build.py

で v3/index.html・v3/story1〜3.html と，トップの4つを作り直す（HTMLを直接直さない）．
置き換えの対象が見つからないときは止まるので，そのときは対象の文字列を直す．
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
URL = 'https://tkoita.github.io/nislab-pages/v3/'
TOP_URL = 'https://tkoita.github.io/nislab-pages/'
# 原本：置き換える前のトップの版（2026-12-19 に v1/ へ移した）
SRC = ROOT / 'v1'

# ---------------------------------------------------------------- 共通の部品

# 4つの力の色（どの場面でも，色の意味を言い直す）
C4 = [('IoT', '#2fe0a0', 'icon_iot', 'センシング'),
      ('CLOUD', '#3d8bff', 'icon_cloud', 'クラウドコンピューティング'),
      ('AI', '#ffcf3a', 'icon_ai', '機械学習'),
      ('CROWD', '#ff7a2f', 'icon_crowd', 'クラウドソーシング')]

LEGEND = ('<div class="c4lg" aria-label="4つの力と色">'
          + ''.join(f'<span style="--c:{c}"><img src="../assets/{i}.svg" alt=""><b>{n}</b>{j}</span>'
                    for n, c, i, j in C4)
          + '<i>CLOUD（青）と CROWD（橙）は，どちらも「クラウド」と読みます．</i></div>')

AW_LEGEND = ('<div class="awLg">'
             + ''.join(f'<span><img class="" src="../assets/{i}.svg" alt="">{n}<small>{j}</small></span>'
                       for n, c, i, j in [C4[1], C4[3], C4[2], C4[0]])
             + '</div>')

AW_NOTE = ('<p class="awNote">4つの力のどの研究も，受賞しています．'
           '学会の賞は，その回の発表の中から，研究者の審査で選ばれます．'
           '「最優秀」はその回でいちばん評価の高い発表に，「優秀」は上位の発表に贈られる賞です．</p>')

# 小板の研究観（打合せで「入れてほしい」と言われた話．本人の言葉から）
# 研究スタンスの文：大御所の深みのあるメッセージの調子に（2026-12-20）
# 見出しに「とても強く，楽しい．」を足した（2026-12-21）→「とても強く，楽しく，美しい．」に（同日）
VIEW = '''<div class="vw" aria-label="研究スタンス">
  <div class="vwHd"><span class="vwTag">研究スタンス</span><h4><span class="nb">すべてを支えるものは，</span><br><span class="nb">いつも目に見えない</span><span class="nb">ところにある．</span><br><span class="nb">とても強く，</span><span class="nb">楽しく，</span><span class="nb">美しい．</span></h4></div>
  <div class="vwBd">
    <div class="vwSt" aria-hidden="true">
      <div class="see">画面・アプリ<small>見える．だが，移ろう</small></div>
      <div class="inv">ミドルウェア<small>見えない</small></div>
      <div class="inv">OS<small>見えない</small></div>
      <div class="inv">ネットワーク<small>見えない</small></div>
      <div class="cap"><span class="nb">色をつけた見えない層こそ，</span><span class="nb">この研究室が探究し続けている場所</span></div>
    </div>
    <div class="vwTx">
      <p>NISLabが向き合ってきたのは，そのほとんどが目に見えないものです．OS，ミドルウェア，ネットワーク．いずれもあらゆるシステムとアプリケーションを根底で支えながら，その姿が画面に現れることは，まずありません．</p>
      <p>僕自身，小・中学生のころはゲームやCG，音の面白さに心を奪われ，数多くのCGをつくりました．けれども，目に見えるものの価値は，時代と人の評価によって決まり，やがて移ろっていきます．本当に強いものは何か．学び続けるに値するものは何か．考え抜いた末にたどり着いたのが，OSという層でした．1960年代に生まれたUNIX，そしてその系譜を継ぐLinuxは，半世紀を超えた今，AIの時代にあってもなお中核を担い続けています．</p>
      <p>そして今，上の層が多様になればなるほど，UNIXやLinuxから広がる分散システムの役割は，ますます大きくなっています．分散システムもまた，OSと同じく表舞台には現れません．しかしそこは，自らの新しい発想と技術を存分に試すことのできる，懐の深い領域です．僕たちはこれを「AI社会のOS」と位置づけ，研究にとどまらず，社会で実際に動くシステムとしての開発を進めています．</p>
      <p class="key"><span class="nb">目には見えない層を，</span><span class="nb">自らの頭で考え，</span><span class="nb">自らの手でつくる．</span><br><span class="nb">その静かな営みにこそ，</span><span class="nb">研究の醍醐味があります．</span></p>
    </div>
  </div>
</div>
'''

CSS = '''<style id="v3css">
/* v3：2026-12-18 の打合せを受けた版 */
/* しくみで知るの4枚のカード：見出しを 01〜04 の見出しにそろえて長くなったので，1行に収まる大きさに（2026-12-20） */
.nl-story .steps4[data-story="s1"] .st,.nl-story .steps4[data-story="s2"] .st,.nl-story .steps4[data-story="s3"] .st{font-size:clamp(20px,1.8vw,26px)}
.pillar{max-width:40em;color:#fff}
.pillar b{display:block;font-weight:900;font-size:clamp(20px,2vw,26px);line-height:1.5;margin-bottom:2px}
.c4lg{display:flex;flex-wrap:wrap;align-items:center;gap:8px 18px;margin:0 0 18px;padding:10px 14px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid rgba(170,195,255,.22);font:700 14px/1.4 "Noto Sans JP",sans-serif;color:#dbe3f8}
.c4lg span{display:inline-flex;align-items:center;gap:6px}
.c4lg img{width:22px;height:22px}
.c4lg b{font:900 14px "Inter",sans-serif;color:var(--c)}
.c4lg i{font-style:normal;color:#8f9cc2;font-size:12.5px;flex-basis:100%}
.awLg small{font:700 12px "Noto Sans JP",sans-serif;color:#9fb0d8;margin-left:2px}
.ft strong{word-break:keep-all;overflow-wrap:anywhere}
.awNote{margin:0;color:#dbe3f8;font-size:15.5px;line-height:1.75}
.ict small{display:block;font:600 12.5px/1.4 "Noto Sans JP",sans-serif;color:#46557d;letter-spacing:0;text-transform:none}
.vw{margin:clamp(28px,4vw,56px) 0 0;padding:clamp(20px,3vw,36px);border-radius:24px;background:linear-gradient(160deg,rgba(255,255,255,.08),rgba(255,255,255,.02));border:1px solid rgba(170,195,255,.22);text-align:left}
.vwHd{display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px;margin-bottom:20px}
.vwTag{font:800 13px/1 "Noto Sans JP",sans-serif;letter-spacing:.12em;color:#03060f;background:#fff;border-radius:980px;padding:8px 14px}
.vwHd h4{flex-basis:100%;margin:0;font:900 clamp(26px,3.4vw,44px)/1.25 "Noto Sans JP",sans-serif;color:#fff}
.vwBd{display:grid;grid-template-columns:minmax(220px,300px) minmax(0,1fr);gap:clamp(18px,3vw,40px);align-items:center}
@media (max-width:760px){.vwBd{grid-template-columns:1fr}}
.vwSt{display:flex;flex-direction:column;gap:6px}
.vwSt div{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:11px 14px;border-radius:10px;font:800 15px/1.3 "Noto Sans JP",sans-serif}
.vwSt .see{border:1px dashed rgba(255,255,255,.4);color:#c3cdea}
.vwSt .inv{background:linear-gradient(90deg,rgba(47,224,160,.38),rgba(61,139,255,.38),rgba(255,207,58,.32),rgba(255,122,47,.38));color:#fff}
.vwSt small{font:600 12px "Noto Sans JP",sans-serif;opacity:.85}
.vwSt .cap{display:block;padding:4px 2px 0;font:700 12.5px/1.5 "Noto Sans JP",sans-serif;color:#8f9cc2}
.vwTx p{margin:0 0 12px;font-size:clamp(16.5px,1.5vw,19px);line-height:1.85;color:#dbe3f8}
.vwTx .key{font:900 clamp(19px,1.9vw,24px)/1.6 "Noto Sans JP",sans-serif;color:#fff}
.vwTx .ask{color:#ffcf3a;font-weight:700}
.vwTx .sig{color:#8f9cc2;font-size:14px;margin:4px 0 0}
/* 研究対象の帯：見出しの下に全幅で，大きく力強く */
.hg>.eqx{grid-column:1/-1}
.eqx{display:block;margin-top:clamp(20px,2.6vw,36px);padding:clamp(18px,2.4vw,30px) clamp(20px,3.2vw,44px);border-radius:24px;border:3px solid transparent;background:linear-gradient(160deg,#16254f,#0a1330) padding-box,linear-gradient(90deg,var(--c4),var(--c1) 34%,var(--c3) 67%,var(--c2)) border-box;box-shadow:0 14px 56px rgba(61,139,255,.28),0 0 80px rgba(47,224,160,.14);text-align:left;word-break:keep-all}
.eqTag{display:inline-block;margin-bottom:clamp(10px,1.3vw,18px);font:900 clamp(16px,1.6vw,22px)/1 "Noto Sans JP",sans-serif;letter-spacing:.14em;color:#03060f;background:#fff;border-radius:980px;padding:11px 16px 11px 20px}
.eqL{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 20px;font:900 clamp(32px,4.6vw,64px)/1.2 "Noto Sans JP",sans-serif;color:#fff}
.eqA{display:inline-flex;flex-wrap:wrap;align-items:baseline;gap:0 6px}
.eqA small{font:800 clamp(17px,1.8vw,26px)/1.3 "Noto Sans JP",sans-serif;color:#c3cdea}
.eqR{display:inline-flex;align-items:baseline;gap:0 .35em;white-space:nowrap}
.eqEq{color:#c3cdea}
.eqB{background:linear-gradient(90deg,var(--c4),var(--c1) 34%,var(--c3) 67%,var(--c2));-webkit-background-clip:text;background-clip:text;color:transparent}
</style>
'''

# ---------------------------------------------------------------- 置き換え

# 4つの力の言葉：砕きすぎた動詞（とらえる・計算する・考える）をやめ，専門用語に
CONCEPT = [
    ('<b>IoT</b><strong>とらえる</strong><p>ドローンやセンサーで，現実の世界をデータにする</p>',
     '<b>IoT</b><strong>センシング</strong><p>ドローンやセンサーで実世界を計測し，データにする</p>'),
    ('<b>CLOUD</b><strong>計算する</strong><p>集まったデータを，クラウドで安く速く計算する</p>',
     '<b>CLOUD</b><strong style="font-size:clamp(19px,1.75vw,23px)">クラウド<wbr>コンピューティング</strong><p>集まったデータを，多数の計算機で分散して処理する</p>'),
    ('<b>AI</b><strong>考える</strong><p>データから，人のいる場所や危険を推定する</p>',
     '<b>AI</b><strong>機械学習</strong><p>データから，人のいる場所や危険を推定する</p>'),
    ('<b>CROWD</b><strong>人の知恵を集める</strong><p>AIだけでは決められないことを，多くの人の力で解く</p>',
     '<b>CROWD</b><strong>クラウド<wbr>ソーシング</strong><p>AIだけでは判断できない問題を，多数の人に分担して解いてもらう</p>'),
    ('<div><b>分ける</b><span>仕事を小さく分けて，配る</span></div>',
     '<div><b>分散</b><span>処理を分割して，多数の計算機や人に配る</span></div>'),
    ('<div><b>つなぐ</b><span>4つの力を1つにつなぐ</span></div>',
     '<div><b>連携</b><span>4つの力をネットワークでつなぐ</span></div>'),
    ('<div><b>集める</b><span>結果を集めて，答えにする</span></div>',
     '<div><b>判断</b><span>協働して答えを決める</span></div>'),  # 「集約」→「判断」，説明も（2026-12-20）
]

# 研究対象の帯：右の列の小さな「AI社会のOS ＝ 分散システム」を，見出しの下に全幅で大きく力強く（2026-12-18 夜）
EQ = [('<div class="eq">AI社会のOS <em>＝</em> 分散システム</div></div>',
       '</div><div class="eqx"><span class="eqTag">研究対象</span><div class="eqL">'
       '<span class="eqA"><span class="nb">AI社会のOS</span><small class="nb">（仕組み・システム）</small></span>'
       '<span class="eqR"><span class="eqEq">＝</span><span class="eqB">分散システム</span></span></div></div>')]

PER_PAGE = {
    'story1': CONCEPT + EQ + [
        ('ばらばらの力を1つにまとめて動かす仕組みが「AI社会のOS」＝分散システム．それが社会の何を変えるのか，4つのステップで．',
         '分散している力や情報を1つにまとめて動かす仕組み・システムが「AI社会のOS」＝分散システムです．'
         'AIやIoTなど分散する要素が多くなるほど，見えないコアである分散システムに関する研究は非常に重要になります．'
         'NISLab では，分散システムの研究で，実社会の問題を解決することを目指しています．'
         '絵に描いた餅ではなく，本当に使える強い研究に取り組んでいます．'),
        ('<p>考える力はある．でも，学ぶデータも計算機も足りない</p>',
         '<p>推定する力はある．でも，学習データも計算機も足りない</p>'),
        ('<p>人の知恵はある．でも，システムに届かない</p>',
         '<p>人の判断力はある．でも，システムに届かない</p>'),
        # 01 の見出し（2026-12-19）
        ('<h3><span class="nb">ばらばらでは，</span><span class="nb">解けない。</span></h3>',
         '<h3><span class="nb">例：</span><span class="nb">見える世界から</span></h3>'),
        # 02 の見出し（2026-12-19）
        ('<h3><span class="nb">4つの力を，</span><span class="nb">1つのOSに。</span></h3>',
         '<h3><span class="nb">対象とする</span><span class="nb">研究技術</span></h3>'),
        # 03 の見出し（2026-12-19）
        ('<h3><span class="nb">OSの上で，</span><span class="nb">研究が動いた。</span></h3>',
         '<h3><span class="nb">例：</span><span class="nb">実現したい世界観</span></h3>'),
        # 04 の見出し（2026-12-19）
        ('<h3><span class="nb">みんなは，</span><span class="nb">どこから始める？</span></h3>',
         '<h3><span class="nb">研究室の取組み</span></h3>'),
        # 上の4枚のカードの見出しを，01〜04 の見出しにそろえる（2026-12-20）
        ('<span class="st">ばらばら</span>',
         '<span class="st"><span class="nb">例：</span><span class="nb">見える世界から</span></span>'),
        ('<span class="st">つなぐ</span>',
         '<span class="st"><span class="nb">対象とする</span><span class="nb">研究技術</span></span>'),
        ('<span class="st">動いた</span>',
         '<span class="st"><span class="nb">例：</span><span class="nb">実現したい世界観</span></span>'),
        ('<span class="st">みんながつくる</span>',
         '<span class="st"><span class="nb">研究室の取組み</span></span>'),
        ('（ばらばら → つなぐ → 動いた → どこから始める？）',
         '（例：見える世界から → 対象とする研究技術 → 例：実現したい世界観 → 研究室の取組み）'),
        # 「パソコン → OS → ソフト」「AI社会 → AI社会のOS → 研究」の2行の図を削除（2026-12-19）
        ('  <div class="ana">' '\n'
         '      <div class="anr"><span class="anl">パソコン</span><span class="anp">CPU・メモリ・ディスク</span><span class="ana_">→</span><span class="anp os">OS</span><span class="ana_">→</span><span class="anp">ソフトが動く</span></div>' '\n'
         '      <div class="anr hi"><span class="anl">AI社会</span><span class="anp">IoT・CLOUD・AI・CROWD</span><span class="ana_">→</span><span class="anp os">AI社会のOS<small>＝分散システム</small></span><span class="ana_">→</span><span class="anp">研究が動く</span></div>' '\n'
         '    </div>',
         ''),
    ],
    'story2': EQ + [
        # 「平均誤差 約2.1m」は AI 位置推定の説明だけに（同じセクションで2回出ていた）（2026-12-20）
        ('ドローンでの捜索時間（50m×50mの実験，平均誤差 約2.1m）．', 'ドローンでの捜索時間（50m×50mの実験）．'),
        ('<b>IoT とらえる</b>', '<b>IoT センシング</b>'),
        ('<b>CLOUD 集めて計算</b>', '<b>CLOUD 分散処理</b>'),
        ('<b>AI 考える</b>', '<b>AI 位置推定</b>'),
        ('<b>CROWD 人の知恵</b>', '<b>CROWD 行動を集める（クラウドソーシング）</b>'),
        ('<p>とらえる・計算する・考える・人が決める．4つの層を1つに重ねて動かす分散システム．',
         '<p>この物語を動かしていたのは，センシング（IoT）・計算（CLOUD）・推定（AI）・人の判断（CROWD）の4つの層を1つに重ねる分散システム＝AI社会のOSです．'),
        ('<b>人が決める</b><em>CROWD</em>', '<b>人の判断</b><em>CROWD</em>'),
        ('<b>考える</b><em>AI</em>', '<b>推定</b><em>AI</em>'),
        ('<b>計算する</b><em>CLOUD</em>', '<b>計算</b><em>CLOUD</em>'),
        ('<b>とらえる</b><em>IoT</em>', '<b>計測</b><em>IoT</em>'),
        # 01〜04 の見出しと上の4枚のカードを置き換え（2026-12-20）
        ('<h3><span class="nb">洪水の夜，</span><span class="nb">屋根の上で。</span></h3>',
         '<h3><span class="nb">例：</span><span class="nb">見える世界から</span></h3>'),
        ('<h3><span class="nb">空から，</span><span class="nb">電波をとらえる。</span></h3>',
         '<h3><span class="nb">IoTとCLOUD</span></h3>'),
        ('<h3><span class="nb">AIと人の知恵で，</span><span class="nb">見つけた。</span></h3>',
         '<h3><span class="nb">AIとCROWD</span></h3>'),
        ('<h3><span class="nb">それを</span><span class="nb">動かしていたのが，</span><br><span class="nb gr">AI社会のOS。</span></h3>',
         '<h3><span class="nb">研究室の取組み</span></h3>'),
        ('<span class="st">その夜</span>',
         '<span class="st"><span class="nb">例：</span><span class="nb">見える世界から</span></span>'),
        ('<span class="st">空から</span>', '<span class="st"><span class="nb">IoTとCLOUD</span></span>'),
        ('<span class="st">見つけた</span>', '<span class="st"><span class="nb">AIとCROWD</span></span>'),
        ('<span class="st">その正体</span>', '<span class="st"><span class="nb">研究室の取組み</span></span>'),
    ],
    'story3': CONCEPT + EQ + [
        # 「知る・つくる・発表する・羽ばたく」はどの研究室でも言えるので，この研究室の言葉に
        ('<span class="st">知る</span><span class="ss">AI社会のOSを知る</span>',
         '<span class="st"><span class="nb">対象とする</span><span class="nb">研究技術</span></span><span class="ss">分散システムと4つの力</span>'),
        ('<span class="st">つくる</span><span class="ss">テーマを選んで，研究をつくる</span>',
         '<span class="st"><span class="nb">応用例</span></span><span class="ss">6つの研究テーマの例</span>'),
        ('<span class="st">発表する</span><span class="ss">B3から学会へ</span>',
         '<span class="st"><span class="nb">研究発表</span></span><span class="ss">B3から，国内・海外の学会へ</span>'),
        ('<span class="st">羽ばたく</span><span class="ss">起業・就職，その先へ</span>',
         '<span class="st"><span class="nb">社会実装と</span><span class="nb">その先</span></span><span class="ss">研究から2社．そして就職</span>'),
        ('配属されたら，みんなは何をする？ AI社会のOSを知り，研究をつくり，学会で発表し，その先へ．',
         '配属されたら，みんなは何をする？ 対象とする研究技術を知り，応用例を自分の手でつくり，学会で発表し，社会実装へ．'),
        ('<span class="nb">テーマを選んで，</span><span class="nb">研究をつくる。</span>',
         '<span class="nb">応用例</span>'),
        ('<p>OSの上で動く研究を，自分の手でつくる．たとえば，こんなテーマ．</p>',
         '<p>OSの上で動く研究を，自分の手でつくる．4つの力のどこから始めてもいいし，自分のやりたいテーマを持ち込んでもいい．たとえば，こんなテーマ．</p>'),
        ('<span class="nb">そして，</span><span class="nb">その先へ。</span>',
         '<span class="nb">社会実装と</span><span class="nb">その先</span>'),
        ('<p>研究からスタートアップが生まれ，先輩たちは多くの企業へ羽ばたいている．</p>',
         '<p>研究から，2つのスタートアップが生まれた．先輩たちの主な内定先も，ここに．</p>'),
        # 01〜04 の見出しとカードを「対象とする研究技術・応用例・研究発表・社会実装とその先」に（2026-12-20）
        ('<h3><span class="nb">まず，</span><span class="nb">AI社会のOSを知る。</span></h3>',
         '<h3><span class="nb">対象とする</span><span class="nb">研究技術</span></h3>'),
        ('<h3><span class="nb">B3から，</span><span class="nb">学会へ。</span></h3>',
         '<h3><span class="nb">研究発表</span></h3>'),
        ('（知る → つくる → 発表する → 羽ばたく）', '（対象とする研究技術 → 応用例 → 研究発表 → 社会実装とその先）'),
    ],
    'index': [
        ('<ol class="steps"><li>知る</li><li>つくる</li><li>発表する</li><li>羽ばたく</li></ol>',
         '<ol class="steps"><li>対象とする<wbr>研究技術</li><li>応用例</li><li>研究発表</li><li>社会実装と<wbr>その先</li></ol>'),
        # 「しくみで知る」の4段階も，story1 の 01〜04 の見出しにそろえる（2026-12-20）
        # 「物語で知る」の4段階も，story2 の 01〜04 の見出しにそろえる（2026-12-20）
        ('<ol class="steps"><li>その夜</li><li>空から</li><li>見つけた</li><li>その正体</li></ol>',
         '<ol class="steps"><li>例：<wbr>見える<wbr>世界から</li><li>IoTと<wbr>CLOUD</li>'
         '<li>AIと<wbr>CROWD</li><li>研究室の<wbr>取組み</li></ol>'),
        ('<ol class="steps"><li>ばらばら</li><li>つなぐ</li><li>動いた</li><li>どこから<wbr>始める？</li></ol>',
         '<ol class="steps"><li>例：<wbr>見える<wbr>世界から</li><li>対象とする<wbr>研究技術</li>'
         '<li>例：<wbr>実現したい<wbr>世界観</li><li>研究室の<wbr>取組み</li></ol>'),
        ('<small>tkoita.github.io/nislab-pages</small>', '<small>tkoita.github.io/nislab-pages/v3</small>'),
        ('<p>ばらばらの力を，1つの「OS」にまとめると何が起きる？',
         '<p>分散している力や情報を，1つの「OS」にまとめると何が起きる？'),
    ],
}

# 文末をです・ます調にそろえる（2026-12-20）．本文の文だけを直し，見出し・図やカードの短い言葉・体言止めはそのまま
DESU = [
    # しくみで知る
    ('洪水で，屋根の上に人が取り残された．どこにいる？ 力はそろっているのに，ばらばらのままでは届かない．',
     '洪水で，屋根の上に人が取り残されました．どこにいるのでしょう？ 力はそろっているのに，ばらばらのままでは届きません．'),
    ('AI社会のOSは，4つの力をまとめて研究を動かす．', 'AI社会のOSは，4つの力をまとめて研究を動かします．'),
    ('実際に結果を出している．', '実際に結果を出しています．'),
    ('4つの力のどこからでも始められる．入る場所を選べば，その先に学会・起業・就職がある．',
     '4つの力のどこからでも始められます．入る場所を選べば，その先に学会・起業・就職があります．'),
    # 物語で知る
    ('研究室の4つの力がどう動くのかを見てみよう．', '研究室の4つの力がどう動くのかを見てみましょう．'),
    ('スマホを握りしめた人がいる．でも，広い水の上で，どこにいるのか分からない．',
     'スマホを握りしめた人がいます．でも，広い水の上で，どこにいるのか分かりません．'),
    ('<span class="nb">時間がかかる．</span>', '<span class="nb">時間がかかります．</span>'),
    ('水の中には入れない．救助を待つ人のスマホだけが，電波を出し続けている．',
     '水の中には入れません．救助を待つ人のスマホだけが，電波を出し続けています．'),
    ('ドローンが人の上を飛べる時代になった（', 'ドローンが人の上を飛べる時代になりました（'),
    ('スマホのWi-Fi電波を拾う．電波の強さが，人の居場所の手がかりになる．',
     'スマホのWi-Fi電波を拾います．電波の強さが，人の居場所の手がかりになります．'),
    ('すぐに計算する．研究室では，割安だが止まることもあるクラウドを，止まりにくい時間帯で使う研究も（CSCE 2026）．',
     'すぐに計算します．研究室では，割安ですが止まることもあるクラウドを，止まりにくい時間帯で使う研究もしています（CSCE 2026）．'),
    ('VRで集めた人の避難行動の知恵を活かす．', 'VRで集めた人の避難行動の知恵を活かします．'),
    ('人のいる場所を推定する．平均誤差は約2.1m．', '人のいる場所を推定します．平均誤差は約2.1mです．'),
    ('人がどう逃げるかを集める（2日間で55人）．', '人がどう逃げるかを集めます（2日間で55人）．'),
    ('防災のほかにも研究が動いている．', '防災のほかにも研究が動いています．'),
    # 4年間で知る
    ('配属されたら，みんなは何をする？', '配属されたら，みんなは何をするのでしょう？'),
    ('1つの考え方でつながっている．4つの力をまとめて動かす分散システム＝AI社会のOS．</p>',
     '1つの考え方でつながっています．4つの力をまとめて動かす分散システム＝AI社会のOSです．</p>'),
    ('自分の研究テーマを決める．合同ゼミ2026には5学部・約70名が参加．',
     '自分の研究テーマを決めます．合同ゼミ2026には5学部・約70名が参加しました．'),
    ('自分の手でつくる．4つの力のどこから始めてもいいし，自分のやりたいテーマを持ち込んでもいい．たとえば，こんなテーマ．',
     '自分の手でつくります．4つの力のどこから始めてもよく，自分のやりたいテーマを持ち込んでもかまいません．たとえば，こんなテーマです．'),
    ('学会で発表する．B3で全国大会に出た先輩も．国内だけでなく，海外の国際会議へも．',
     '学会で発表します．B3で全国大会に出た先輩もいます．国内だけでなく，海外の国際会議でも発表します．'),
    ('2つのスタートアップが生まれた．', '2つのスタートアップが生まれました．'),
    # 3つのページ共通（スタートアップの紹介）
    ('<em>日本の農業を次の世代へPASS</em>する．', '<em>日本の農業を次の世代へPASS</em>します．'),
    ('1人が手作業で組んでいた．', '1人が手作業で組んでいました．'),
]
DESU_USED = set()

# 入口：学籍番号の入力欄のすぐ上に，この回の課題（2026-12-20．最初は下に置いていた．2026-12-29 に人間と情報システムⅡの課題に書き換え）
HW = '''<style>
.hw{margin:0 0 clamp(20px,2.6vw,30px);padding:16px 20px 18px;border:1.5px solid rgba(143,211,234,.55);border-radius:14px;background:rgba(10,19,48,.86);color:#EEF3FF;font-family:var(--jp)}
.hw-hd{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin:0 0 10px}
.hw-tag{padding:5px 16px;font-size:15px;font-weight:900;letter-spacing:.12em;color:#060B1F;background:#8FD3EA;border-radius:980px}
.hw-hd b{font-size:clamp(16px,1.8vw,20px);font-weight:800}
.hw-q{margin:0 0 14px;font-size:clamp(15px,1.65vw,18px);font-weight:700;line-height:1.8}
.hw-no{display:inline-block;color:#FFE08A;font-weight:900}
.hw-dl{display:flex;flex-wrap:wrap;gap:10px 32px;margin:0}
.hw-dl div{display:flex;align-items:baseline;gap:10px}
.hw-dl dt{font-size:13px;font-weight:800;letter-spacing:.08em;color:#A9B6D9}
.hw-dl dd{margin:0;font-size:clamp(15px,1.65vw,18px);font-weight:700}
.hw-dl dd b{font-size:clamp(17px,1.9vw,21px);font-weight:900;color:#FFE08A}
.hw a{color:#8FD3EA;text-underline-offset:3px}
</style>
  <section class="hw" aria-label="課題">
    <div class="hw-hd"><span class="hw-tag">課題</span><b>レポート（A4用紙1枚程度）</b></div>
    <p class="hw-q">本日の授業概要と感想，情シスで学びたいことをA4用紙1枚程度にまとめてe-classに提出すること．<span class="hw-no">今回はAI使用は厳禁とする．</span></p>
    <dl class="hw-dl">
      <div><dt>提出先</dt><dd>e-class（人間と情報システムⅡ）</dd></div>
      <div><dt>締切</dt><dd><b>1月10日（日）23:59</b></dd></div>
    </dl>
  </section>
  '''

# 3つのページの最後（研究室名の一行の直前）に，質問の連絡先（2026-12-20）
ASK = '''<style>
.nl-story .ask{box-sizing:border-box;width:calc(100% - 32px);max-width:680px;margin:48px auto 0;padding:16px 20px;text-align:center;font-size:clamp(16px,1.9vw,19px);font-weight:700;line-height:1.7;color:#EEF3FF;border:1.5px solid rgba(143,211,234,.5);border-radius:14px;background:rgba(10,19,48,.82)}
.nl-story .ask a{color:#8FD3EA;text-underline-offset:3px;word-break:break-all}
</style>
<p class="ask">質問は <a href="mailto:tkoita@mail.doshisha.ac.jp">tkoita@mail.doshisha.ac.jp</a> まで</p>
'''

# 差し込み（target の直前に入れる）
INSERT_BEFORE = {
    # 小板の研究観：ページ最初の「AI社会のOSをつくる。」のすぐ下（4つのステップの前）に置き，位置づけを最初に見せる
    'story1': [('<ol class="steps4" data-story="s1">', VIEW),
               ('<div class="pick"><div class="f4 on you">', LEGEND)],
    'story2': [('<ol class="steps4" data-story="s2">', VIEW)],
    'story3': [('<ol class="steps4" data-story="s3">', VIEW),
               ('<div class="proj ">', LEGEND)],
    'index': [('<div class="vg-inline" data-vg-inline></div>', HW)],
}


def qr_svg(url):
    import qrcode
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(url)
    q.make(fit=True)
    m = q.get_matrix()
    n = len(m)
    d = ''.join(f'M{x} {y}h1v1h-1z' for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return f'<svg viewBox="0 0 {n} {n}" shape-rendering="crispEdges"><path d="{d}"/></svg>'


def sort_cgal(m):
    figs = re.findall(r'<figure class="cg">.*?</figure>', m.group(2), flags=re.S)
    if ''.join(figs) != m.group(2):
        raise SystemExit('cgal: 写真の帯の中に figure 以外のものがある')

    def key(f):
        y, mo = re.search(r'<span class="dt">(\d{4})\.(\d{1,2})</span>', f).groups()
        return -(int(y) * 100 + int(mo))
    return m.group(1) + ''.join(sorted(figs, key=key)) + m.group(3)


def once(s, old, new, name):
    n = s.count(old)
    if n != 1:
        raise SystemExit(f'{name}: 「{old[:60]}」が {n} か所（1か所のはず）')
    return s.replace(old, new)


def build(name):
    s = (SRC / f'{name}.html').read_text(encoding='utf-8')
    s = s.replace('<meta name="robots" content="noindex">\n', '')
    # 1つ上の assets/ を使う
    s = re.sub(r'(["\'(])assets/', r'\1../assets/', s)
    for old, new in PER_PAGE[name]:
        s = once(s, old, new, name)
    for target, block in INSERT_BEFORE[name]:
        s = once(s, target, block + target, name)
    if name.startswith('story'):
        # ページの最後に質問の連絡先（2026-12-20）
        s = once(s, '<p class="foot">', ASK + '<p class="foot">', name)
        # 学会発表の件数の期間（2026-12-20）
        s = once(s, '<span>2026年度4月から（延べ・予定を含む）</span>', '<span>2026年4月から（延べ・予定を含む）</span>', name)
        # ブログ一覧の CSCE 2026 の日付を，写真の帯（2026.7）にそろえる（2026-12-20）
        s = s.replace('<b>国際会議</b>2026.8</span><span class="oxtt">CSCE 2026（ラスベガス）でM2が発表</span>',
                      '<b>国際会議</b>2026.7</span><span class="oxtt">CSCE 2026（ラスベガス）でM2が発表</span>')
        # AGRI-PASS の CEO・CTO（2026-12-20）
        s = once(s, '<li><b>CEO・CTO</b><span>研究室OB（博士課程在学中）</span></li>',
                 '<li><b>CEO・CTO</b><span>研究室OB＋博士課程学生（D2）</span></li>', name)
        # オープンラボの文言（2026-12-20）
        s = once(s, '<span>（先行配属希望者は，</span><span><b>「早め」</b>に</span><span>小板 or 小比賀まで）</span>',
                 '<span>（先行配属を希望する人は，</span><span><b>早め</b>に</span><span>小板・小比賀まで連絡を）</span>', name)
        s = once(s, '<span class="oxPlT">場所</span>恵喜館KE116にて</div>', '<span class="oxPlT">場所</span>恵喜館KE116</div>', name)
        s = once(s, '（予定） 恵喜館KE116にて">', '（予定） 恵喜館KE116">', name)
        # 学会の写真の帯を，日付の新しい順に（同じ月はもとの順）（2026-12-20）
        s = re.sub(r'(<div class="cgal[^"]*">)(.*?)(</div>)', sort_cgal, s, flags=re.S)
        # 紹介ムービーの説明文：社会に活かすことまで言う（2026-12-18）
        s = once(s, '<p>クラウド，クラウドソーシング，AI，IoT．いろんな力を集めて，今までにない大きな力を生み出す研究室です．</p>',
                 '<p>クラウド，クラウドソーシング，AI，IoT．いろんな力を集めて，今までにない新しい大きな力を生み出す研究室です．'
                 'また，その力を実際に社会に活かしていくことを目指しています．</p>', name)
        # 受賞：色の意味を言い直し，賞の重みが分かる説明を足す
        s = re.sub(r'<div class="awLg">.*?</div>', AW_LEGEND, s, count=1, flags=re.S)
        s = once(s, '<div class="icup">', AW_NOTE + '<div class="icup">', name)
        s = once(s, '<span class="ict">Microsoft Imagine Cup</span>',
                 '<span class="ict">Microsoft Imagine Cup<small>世界中の学生が参加するITコンテスト</small></span>', name)
        # 先輩たち（PRESENTERS）：見出しの直後に4つの力の凡例
        i = s.index('<div class="oxMemHd">')
        j = s.index('</div>', i) + len('</div>')
        s = s[:j] + LEGEND + s[j:]
    if name == 'index':
        # 見出し「AI社会のOSをつくる。」が iPhone（Safari）で消える件（2026-12-20）
        # 文字を1字ずつ position:relative の span に包むと，Safari はグラデーション文字
        # （background-clip:text）の切り抜きにその文字を含めず，透明のままになる．
        # 1字ずつの span は位置指定なしにし，化ける文字（.r）は元の文字の直前に置いて重ねる
        s = once(s, 'h1 .c{position:relative}\nh1 .c .r{position:absolute;left:0;top:0;', 'h1 .c .r{position:absolute;', name)
        s = once(s, 'c.append(f, r); ln.append(c);', 'c.append(r, f); ln.append(c);', name)
        # 入口：研究室の柱をはっきり置く
        s = once(s, '</h1>', '</h1>\n    <p class="lead pillar"><b>研究室の柱は「分散システム」</b>'
                 'KEYWORD：センサー（IoT）・計算機（CLOUD）・AI・人（CROWD）</p>', name)
        # QRコードを v3 のURLに
        s = re.sub(r'(<div class="code">)<svg.*?</svg>', lambda m: m.group(1) + qr_svg(URL), s, count=1, flags=re.S)
    if name.startswith('story'):
        for old, new in DESU:
            if old in s:
                s = s.replace(old, new)
                DESU_USED.add(old)
    s = once(s, '</head>', '<meta name="robots" content="noindex">\n' + CSS + '</head>', name)
    (HERE / f'{name}.html').write_text(s, encoding='utf-8')
    # トップ（https://tkoita.github.io/nislab-pages/）にも同じ中身を書き出す（2026-12-19〜）
    t = s.replace('../assets/', 'assets/')
    t = t.replace('<meta name="robots" content="noindex">\n', '')
    if name == 'index':
        t = once(t, '<small>tkoita.github.io/nislab-pages/v3</small>', '<small>tkoita.github.io/nislab-pages</small>', name)
        t = re.sub(r'(<div class="code">)<svg.*?</svg>', lambda m: m.group(1) + qr_svg(TOP_URL), t, count=1, flags=re.S)
    (ROOT / f'{name}.html').write_text(t, encoding='utf-8')
    print('wrote', f'v3/{name}.html')


if __name__ == '__main__':
    for n in ['index', 'story1', 'story2', 'story3']:
        build(n)
    missing = [o for o, _ in DESU if o not in DESU_USED]
    if missing:
        raise SystemExit(f'です・ます調の置き換えが見つからない：{missing}')
