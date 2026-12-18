#!/usr/bin/env python3
"""研究室紹介 v2 のページを書き出す（2026-12-17）．

  python3 v2/build.py   → v2/index.html, v2/story1.html, v2/story2.html, v2/story3.html

文言を直すときは，このファイルを直してから書き出し直す（HTML を直接直さない）．
方針（能勢山くんの意見を受けて）：
  ・白地・1書体・飾りは最低限．色は4つの技術の印にだけ使う．雰囲気は写真で伝える
  ・文はです・ます調で平易に．抽象的・誇張的な言い回しと，細かすぎる数字を避ける（数字は1か所に1つまで）
  ・学籍番号の入口（../assets/gate.js）と閲覧ログ（../assets/track.js）はそのまま使う
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = '../assets'

# ------------------------------------------------------------------ 4つの技術
TECH = {
    'iot':   ('IoT',   'IoT',              f'{A}/icon_iot.svg',   '#31CB97'),
    'cloud': ('CLOUD', 'クラウド',          f'{A}/icon_cloud.svg', '#3981E7'),
    'ai':    ('AI',    'AI',               f'{A}/icon_ai.svg',    '#EBC145'),
    'crowd': ('CROWD', 'クラウドソーシング', f'{A}/icon_crowd.svg', '#EF7F3B'),
}


def chip(k):
    en, ja, icon, _ = TECH[k]
    return f'<span class="tech t-{k}"><img src="{icon}" alt="">{en}</span>'


def chips(*ks):
    return '<div class="techs">' + ''.join(chip(k) for k in ks) + '</div>'


def tc(k, title, text, ex='', en_label=True):
    """技術のカード．en_label=True なら名前の上に IoT／CLOUD などの英字を出す"""
    en, ja, icon, _ = TECH[k]
    exh = f'<p class="ex">{ex}</p>' if ex else ''
    enh = f'<span class="en t-{k}">{en}</span>' if en_label else ''
    return (f'<div class="tc"><img src="{icon}" alt="">{enh}'
            f'<b>{title}</b><p>{text}</p>{exh}</div>')


def tc_intro(k, text):
    """入口のページの4つの技術：日本語名（英字がちがうときだけ英字を添える）と1行の説明"""
    en, ja, icon, _ = TECH[k]
    sub = f' <small class="t-{k}">{en}</small>' if en != ja else ''
    return f'<div class="tci"><img src="{icon}" alt=""><b>{ja}{sub}</b><p>{text}</p></div>'


# ------------------------------------------------------------------ 図（静止画．飾りの動きはなし）
def ill_logic():
    P = [('iot', 78, 62), ('cloud', 322, 62), ('ai', 322, 188), ('crowd', 78, 188)]
    lines = ''.join(
        f'<line x1="{x}" y1="{y}" x2="{150 if x < 200 else 250}" y2="{112 if y < 125 else 138}" stroke="{TECH[k][3]}" stroke-width="2.4"/>'
        for k, x, y in P)
    icons = ''.join(
        f'<image href="{TECH[k][2]}" x="{x-22}" y="{y-22}" width="44" height="44"/>'
        f'<text x="{x}" y="{y+(38 if y < 125 else 38)}" font-size="12" font-weight="700" fill="#495367" text-anchor="middle">{TECH[k][0]}</text>'
        for k, x, y in P)
    return ('<svg viewBox="0 0 400 250" role="img" aria-label="IoT・CLOUD・AI・CROWD の4つを，分散システムでつなぐ図">'
            '<rect width="400" height="250" fill="#f4f6fa"/>' + lines +
            '<rect x="140" y="98" width="120" height="54" rx="8" fill="#fff" stroke="#1f5fbf" stroke-width="1.6"/>'
            '<text x="200" y="122" font-size="15" font-weight="700" fill="#1c2333" text-anchor="middle">分散システム</text>'
            '<text x="200" y="141" font-size="10.5" fill="#495367" text-anchor="middle">分ける・つなぐ・集める</text>'
            + icons + '</svg>')


def ill_story():
    return ('<svg viewBox="0 0 400 250" role="img" aria-label="ドローンが，屋根の上の人のスマホの電波を測り，データをクラウドへ送る図">'
            '<rect width="400" height="250" fill="#f4f6fa"/>'
            # クラウド
            '<path d="M292 74H350A15 15 0 0 0 350 44A21 21 0 0 0 310 38A15 15 0 0 0 292 74Z" fill="#e3edfc" stroke="#3981E7" stroke-width="1.6"/>'
            '<text x="321" y="94" font-size="12" fill="#495367" text-anchor="middle">クラウド</text>'
            # 家と人
            '<rect x="212" y="168" width="60" height="44" fill="#fff" stroke="#8a97ab" stroke-width="1.4"/>'
            '<polygon points="202,170 242,138 282,170" fill="#fff" stroke="#8a97ab" stroke-width="1.4" stroke-linejoin="round"/>'
            '<circle cx="240" cy="118" r="6" fill="#495367"/>'
            '<rect x="235" y="125" width="10" height="16" rx="4" fill="#495367"/>'
            '<line x1="244" y1="129" x2="252" y2="120" stroke="#495367" stroke-width="3" stroke-linecap="round"/>'
            '<rect x="250" y="110" width="7" height="10" rx="1.5" fill="#EBC145" stroke="#a77b00" stroke-width=".8"/>'
            '<path d="M263 106a11 11 0 0 1 0 18M269 101a18 18 0 0 1 0 28" fill="none" stroke="#c99700" stroke-width="1.6" stroke-linecap="round"/>'
            '<text x="300" y="132" font-size="12" fill="#495367">スマホの電波</text>'
            # 水
            '<path d="M0 198Q25 192 50 198T100 198T150 198T200 198T250 198T300 198T350 198T400 198V250H0Z" fill="#dce9f8"/>'
            # ドローン
            '<line x1="124" y1="78" x2="248" y2="114" stroke="#169a6f" stroke-width="1.6" stroke-dasharray="5 5"/>'
            '<line x1="136" y1="64" x2="292" y2="60" stroke="#2a6fd6" stroke-width="1.6" stroke-dasharray="5 5"/>'
            '<line x1="98" y1="70" x2="142" y2="70" stroke="#495367" stroke-width="2.4"/>'
            '<ellipse cx="98" cy="64" rx="13" ry="2.6" fill="#8a97ab"/><ellipse cx="142" cy="64" rx="13" ry="2.6" fill="#8a97ab"/>'
            '<line x1="98" y1="64" x2="98" y2="70" stroke="#495367" stroke-width="2"/><line x1="142" y1="64" x2="142" y2="70" stroke="#495367" stroke-width="2"/>'
            '<rect x="110" y="65" width="20" height="11" rx="3" fill="#495367"/>'
            '<text x="120" y="100" font-size="12" fill="#495367" text-anchor="middle">ドローン</text>'
            '</svg>')


def ill_years():
    xs = [62, 154, 246, 338]
    yrs = ['B3', 'B4', 'M1', 'M2']
    lab = [('配属・ゼミ', ''), ('卒業研究', ''), ('研究・学会発表', ''), ('修士論文・進路', '')]
    s = ('<svg viewBox="0 0 400 250" role="img" aria-label="B3からM2までの流れ：配属・ゼミ，卒業研究，研究・学会発表，修士論文・進路">'
         '<rect width="400" height="250" fill="#f4f6fa"/>'
         '<line x1="40" y1="128" x2="360" y2="128" stroke="#c4cdda" stroke-width="2"/>'
         '<path d="M354 122 362 128 354 134" fill="none" stroke="#c4cdda" stroke-width="2"/>')
    for x, y, (l, _) in zip(xs, yrs, lab):
        s += (f'<circle cx="{x}" cy="128" r="9" fill="#fff" stroke="#1f5fbf" stroke-width="2.2"/>'
              f'<text x="{x}" y="104" font-size="18" font-weight="700" fill="#1c2333" text-anchor="middle">{y}</text>'
              f'<text x="{x}" y="160" font-size="12" fill="#495367" text-anchor="middle">{l}</text>')
    return s + '</svg>'


# ------------------------------------------------------------------ 共通の部品
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&display=swap">')

PAGES = [('index.html', '入口', ''), ('story1.html', 'しくみで知る', ''),
         ('story2.html', '研究の例で知る', ''), ('story3.html', '4年間で知る', '')]


def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ffffff">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="icon" href="{A}/icon.png">
<link rel="apple-touch-icon" href="{A}/icon.png">
{FONTS}
<link rel="stylesheet" href="{A}/gate.css">
<link rel="stylesheet" href="site.css">
</head>
<body>
'''


def bar(current):
    nav = ''
    for f, name, _ in PAGES:
        if f == 'index.html':
            continue
        cur = ' aria-current="page"' if f == current else ''
        nav += f'<a href="{f}"{cur}>{name}</a>'
    home = '' if current == 'index.html' else '<a class="home" href="index.html">← 入口</a>'
    navh = '' if current == 'index.html' else f'<nav aria-label="研究室紹介のページ">{home}{nav}</nav>'
    return f'''<header class="bar"><div class="wrap">
  <a class="logo" href="index.html"><img src="{A}/emblem.png" alt=""><img class="word" src="{A}/logo_word.png" alt="NISLab"></a>
  <span class="org">同志社大学 理工学部 情報システムデザイン学科<br>ネットワーク情報システム研究室（小板・小比賀研究室）</span>
  {navh}
</div></header>
'''


FOOT = f'''<footer><div class="wrap">
  <span>同志社大学 理工学部 情報システムデザイン学科<br>ネットワーク情報システム研究室（小板・小比賀研究室）</span>
  <a href="https://nisk.doshisha.ac.jp/">nisk.doshisha.ac.jp</a>
</div></footer>
<script src="{A}/gate.js"></script><script src="{A}/track.js"></script>
</body>
</html>
'''

PEOPLE = [('sato', 'Sato Haruki', 'B4', ['crowd', 'iot']),
          ('hirano', 'Hirano Shotaro', 'B4', ['ai', 'iot']),
          ('kanno', 'Kanno Atsuya', 'M1', ['cloud']),
          ('noseyama', 'Noseyama Ryota', 'M1', ['crowd', 'ai'])]


def people_html():
    out = '<div class="people">'
    for key, name, gr, ks in PEOPLE:
        cols = [TECH[k][3] for k in ks]
        rg = cols[0] if len(cols) == 1 else f'linear-gradient(135deg,{cols[0]},{cols[1]})'
        ic = ''.join(f'<img src="{TECH[k][2]}" alt="">' for k in ks)
        fl = ' × '.join(f'<span class="t-{k}">{TECH[k][0]}</span>' for k in ks)
        out += (f'<div class="person"><div class="face"><div class="ring" style="--rg:{rg}">'
                f'<img src="{A}/members/{key}.jpg" alt="{name}"></div><div class="ic">{ic}</div></div>'
                f'<div class="nm">{name}</div><div class="gr"><b>{gr}</b><span>{fl}</span></div></div>')
    return out + '</div>'


BLOG = [
    ('comsys-2026/', 'blog01', '学会', '2026.12', 'ComSys 2026（金沢）でM1が発表'),
    ('sig-css-2026/', 'blog02', '学会', '2026.12', 'SIG-CSS（慶應義塾大学）でM2が発表'),
    ('clover-festival-2026/', 'blog05', 'イベント', '2026.11', 'クローバー祭に「サウンドゾーン」を出展'),
    ('%e3%80%90candar2026%e7%9f%b3%e5%9e%a3%e5%b3%b6%ef%bc%9am1%e3%80%91%e5%ad%a6%e4%bc%9a%e7%99%ba%e8%a1%a8/', 'blog03', '国際会議', '2026.11', 'CANDAR 2026（石垣島）で英語発表'),
    ('%e3%80%90%e9%9b%bb%e5%ad%90%e6%83%85%e5%a0%b1%e9%80%9a%e4%bf%a1%e5%ad%a6%e4%bc%9a%e3%82%bd%e3%82%b5%e3%82%a4%e3%82%a8%e3%83%86%e3%82%a3%e5%a4%a7%e4%bc%9a2026%ef%bc%a0%e5%8c%97%e6%b5%b7%e9%81%93/', 'blog07', '学会', '2026.9', 'ソサイエティ大会（北海道大学）でB4が発表'),
    ('%e3%80%90%e5%90%88%e5%90%8c%e3%82%bc%e3%83%9f-2026%e7%a0%94%e7%a9%b6%e5%ae%a4%e3%80%91%e6%b4%bb%e5%8b%95%e5%a0%b1%e5%91%8a/', 'blog11', '研究室', '2026.8', 'ほかの学部のゼミを招いた合同ゼミ'),
    ('aws-summit-japan-2026/', 'blog12', 'イベント', '2026.7', 'AWS Summit Japan に参加'),
    ('sportsday-nov2026/', 'blog04', '研究室', '2026.11', '研究室の運動会'),
]


def blog_html():
    out = '<div class="blog mt24">'
    for slug, img, cat, d, t in BLOG:
        out += (f'<a href="https://nisk.doshisha.ac.jp/{slug}" target="_blank" rel="noopener">'
                f'<div class="photo"><img src="{A}/blog/{img}.jpg" alt="" loading="lazy"></div>'
                f'<div class="m">{cat}　{d}</div><div class="t">{t}</div></a>')
    return out + '</div>'


CONFS = [
    ('conf_soc_all', 'ソサイエティ大会2026（北海道大学）', 'B4が発表'),
    ('conf_candar', 'CANDAR 2026（石垣島）', 'M1が英語で発表'),
    ('csce_talk', 'CSCE 2026（ラスベガス）', 'M2が英語で発表'),
    ('conf_comsys', 'ComSys 2026（金沢）', 'M1がポスター発表'),
    ('conf_ipsj', '情報処理学会 全国大会（松山大学）', 'B3が特別演習の成果を発表'),
    ('conf_kansai', '情報処理学会 関西支部大会（立命館大学）', 'M1がVRのデモ付きでポスター発表'),
]


def confs_html():
    out = '<div class="confs mt24">'
    for img, name, who in CONFS:
        out += (f'<figure><div class="photo r43"><img src="{A}/r/{img}.jpg" alt="" loading="lazy"></div>'
                f'<figcaption>{name}<span>{who}</span></figcaption></figure>')
    return out + '</div>'


AWARDS = [
    ('2026', '優秀研究賞', '電子情報通信学会 ICTSSL研究会', '人とAIで犯罪を見つける研究'),
    ('2026', 'CDSトランザクション論文賞', '情報処理学会', 'VRで集めた水害時の避難行動データ'),
    ('2026', 'グッドプレゼンテーション賞', '電子情報通信学会 LOIS研究会', 'ピアレビューとスキルの向上'),
    ('2025', '企業賞', '同志社ベンチャーコンテスト', '大学への寄付のクラウドファンディング'),
    ('2025', '優秀ポスター賞', '情報処理学会 DPSWS2025', 'ボクシングの打撃を深層学習で分類'),
    ('2024', '学術奨励賞', '電子情報通信学会', 'クラウドソーシングの回答方式'),
    ('2024', 'ローム記念プロジェクト優秀賞', '同志社大学', '農業の働き手のアプリ（AGRI-PASS）'),
    ('2023', 'LOIS若手研究者賞', '電子情報通信学会 LOIS研究会', '深層学習とクラウドワーカーで動画の異常を見つける'),
]


def awards_html():
    out = ('<p class="cup"><b>Microsoft Imagine Cup</b>研究室のチームが日本代表に3回選ばれ，世界大会に出場しました'
           '（2008年 フランス，2009年 エジプト，2011年 アメリカ）．</p><ul class="awards">')
    for y, n, org, t in AWARDS:
        out += f'<li><span>{y}年</span><div><b>{n}</b><small>{org}　{t}</small></div></li>'
    return out + '</ul><p class="note">出典：researchmap（小板隆浩）の受賞歴と研究室ブログ．</p>'


COMPANIES = ['富士通', 'ソニー', '任天堂', '日立製作所', 'IBM', 'NTTデータ', 'NTTドコモ', 'パナソニック', 'フューチャー',
             'サイバーエージェント', 'シャープ', '日本マイクロソフト', 'LINEヤフー', '日本M&amp;Aセンター', 'NEC', 'AWS',
             'デロイト', 'PKSHA Technology', 'ゲームフリーク', 'ソフトバンク', 'NTT', 'ダイキン', 'Honda', '住友商事',
             'GMOインターネットグループ']


def companies_html():
    return '<div class="companies mt16">' + ''.join(f'<span>{c}</span>' for c in COMPANIES) + '</div>'


def startups_html():
    return f'''<div class="grid2 mt24">
  <div class="box co">
    <div class="top"><img src="{A}/r/logo_agripass.png" alt=""><h4>株式会社AGRI-PASS<small>2024年6月創業．同志社大学発のスタートアップ</small></h4></div>
    <div class="photo"><img src="{A}/r/hearing_farmer2.jpg" alt="農家の方に話を聞く学生" loading="lazy"></div>
    <p>農作業を請け負う会社と，そこで働く人をつなぐアプリ「アグリコ」を提供しています．きっかけは，大分県の請負会社で働く人のシフトを手作業で組んでいたことでした．研究室のOBがCEO・CTOを務め，学生も開発や農家の方への聞き取りに加わっています．</p>
  </div>
  <div class="box co">
    <div class="top"><img src="{A}/r/logo_manamu.png" alt="" style="height:22px"><h4>株式会社manamu<small>2024年12月設立．研究室発の会社</small></h4></div>
    <div class="photo"><img src="{A}/r/agrico_app.jpg" alt="アグリコの画面" loading="lazy"></div>
    <p>研究室で身につけた技術を使って，企業の業務システムやWebアプリ，スマホアプリを開発しています．代表は大学院生です．学生は，要件を決めるところから開発まで関わっています．</p>
  </div>
</div>
<p class="link-note">2社はつながっています．manamu が開発した「アグリコ」を，AGRI-PASS が農業の現場に届けています．</p>'''


def after_html(title_tag='h3'):
    """学会発表・会社・受賞・内定先（しくみ・研究の例のページで使う）"""
    t = title_tag
    return f'''<{t} class="mt8">学会発表</{t}>
<p class="mt8">研究の成果は学会で発表します．B4から発表する人が多く，M1・M2では海外の国際会議で英語で発表する人もいます．2026年度の学会発表は50件で，そのうち12件が国際会議です（4月から，予定を含む）．</p>
{confs_html()}
<{t} class="mt40">研究から生まれた会社</{t}>
{startups_html()}
<{t} class="mt40">主な受賞</{t}>
<div class="mt16">{awards_html()}</div>
<{t} class="mt40">主な内定先</{t}>
{companies_html()}'''


def tail_html(current):
    others = ''
    for f, name, _ in PAGES[1:]:
        if f == current:
            continue
        others += f'<a href="{f}"><b>{name}</b><span>{PORTAL_TEXT[f]}</span></a>'
    others = f'<a class="home" href="index.html"><b>← 入口にもどる</b><span>3つの入口の一覧</span></a>' + others
    return f'''<section data-part="ブログとリンク">
  <h2 class="h2">研究室の様子</h2>
  <p>研究室のブログから，最近の記事です．写真を押すと記事が開きます．</p>
  {blog_html()}
  <div class="links mt32">
    <a href="https://nisk.doshisha.ac.jp/" target="_blank" rel="noopener"><b>研究室のホームページ</b><span>nisk.doshisha.ac.jp</span><small>研究，メンバー，ブログ</small></a>
    <a href="https://zenn.dev/p/nislab" target="_blank" rel="noopener"><b>Zenn の技術記事</b><span>zenn.dev/p/nislab</span><small>研究室のメンバーが書いた記事</small></a>
    <a href="https://nisk-doshisha.github.io/nislab-advent-calendar/2026/" target="_blank" rel="noopener"><b>NISLab Advent Calendar 2026</b><span>nisk-doshisha.github.io</span><small>12月1日から25日まで，ゼミ生が技術記事を1本ずつ公開</small></a>
  </div>
</section>
{openlab_html()}
<section data-part="先輩たち">
  <h2 class="h2">研究を紹介する先輩たち</h2>
  <p>授業の後半で，研究室のB4・M1の4人が，自分の研究と研究室の様子を紹介します．</p>
  {people_html()}
</section>
<section data-part="ほかの入口">
  <h2 class="h2">ほかの入口</h2>
  <div class="others mt24">{others}</div>
</section>'''


def openlab_html():
    return '''<section data-part="オープンラボ">
  <div class="openlab">
    <div>
      <h2 class="h2">オープンラボ</h2>
      <p>研究室を見学して，先生や学生に話を聞くことができます．先行配属を希望する人は，早めに小板または小比賀に連絡してください．</p>
    </div>
    <div class="when"><b>2027年2月15日（月）</b><span>10:00〜11:00（予定）</span><span class="pl">恵喜館KE116にて</span></div>
  </div>
</section>'''


def movie_html():
    return f'''<section class="movie" data-part="紹介動画">
  <h2 class="h2">紹介動画（約2分40秒）</h2>
  <video src="{A}/long.mp4" poster="{A}/poster_long.jpg" controls playsinline preload="metadata"></video>
</section>'''


def toc(items):
    return '<ol class="toc">' + ''.join(
        f'<li><a href="#{i}"><span class="num">{n}</span>{t}</a></li>' for n, (i, t) in enumerate(items, 1)) + '</ol>'


def step_h(n, title):
    return f'<div class="step"><span class="num">{n}</span><h2 class="h2">{title}</h2></div>'


PORTAL_TEXT = {
    'story1.html': '4つの技術がそれぞれ何をして，どう組み合わさるのかを順に説明します．',
    'story2.html': '洪水のとき，取り残された人をドローンで探す研究を例に，4つの技術の使い方を見ます．',
    'story3.html': '配属されてから修士課程を終えるまでに，何をするのかを順に紹介します．',
}

# ================================================================== 入口（index.html）
def build_index():
    qr = (HERE / '_qr.svg').read_text(encoding='utf-8')   # https://tkoita.github.io/nislab-pages/v2/ のQRコード
    portals = [
        ('story1.html', 'logic', 'しくみで知る', ill_logic(), ['1つの技術では足りない', '4つの技術の役割', '組み合わせるしくみ', '研究の例と始め方']),
        ('story2.html', 'story', '研究の例で知る', ill_story(), ['困っていること', '電波を集める', '場所を推定する', '結果と，ほかの研究']),
        ('story3.html', 'journey', '4年間で知る', ill_years(), ['ゼミで学ぶ', 'テーマを決めて研究する', '学会で発表する', '卒業後の進路']),
    ]
    ph = ''
    for f, kind, name, ill, steps in portals:
        st = ''.join(f'<li><span>{i}</span>{s}</li>' for i, s in enumerate(steps, 1))
        ph += (f'<a class="portal" href="{f}" data-kind="{kind}"><div class="ill">{ill}</div>'
               f'<div class="body"><h3 class="tt">{name}</h3><p>{PORTAL_TEXT[f]}</p><ol>{st}</ol>'
               f'<span class="go">{name} →</span></div></a>')
    html = head('NISLab 研究室紹介', '同志社大学 ネットワーク情報システム研究室（小板・小比賀研究室）の研究室紹介．しくみ・研究の例・4年間の3つの入口から見られます．')
    html += bar('index.html')
    html += f'''<main class="wrap">
<div class="intro" data-part="トップ">
  <div>
    <p class="kicker">情報システム応用　研究室紹介</p>
    <h1>ネットワーク情報システム<wbr>研究室</h1>
    <p class="who">同志社大学 理工学部 情報システムデザイン学科<br>小板・小比賀研究室（NISLab）</p>
    <p class="lead">クラウド，クラウドソーシング，AI，IoT を組み合わせて，実際の社会で役に立つシステムを研究しています．</p>
    <div class="grid2">
      {tc_intro('cloud', 'コンピュータを必要なときに借りて，安く確実に計算する')}
      {tc_intro('crowd', 'インターネットで多くの人に少しずつ仕事を頼み，人とコンピュータで協力する')}
      {tc_intro('ai', 'データから予測や判断をする．生成AIをプログラミングに使う研究も')}
      {tc_intro('iot', 'ドローンやセンサーで，現実の世界を測ってデータにする')}
    </div>
  </div>
  <div class="pics">
    <figure><div class="photo r169"><img src="{A}/blog/blog04.jpg" alt="研究室のメンバーの集合写真"></div><figcaption>研究室の運動会（2026年11月）</figcaption></figure>
    <figure><div class="photo r43"><img src="{A}/r/lab_seminar.jpg" alt="全体ゼミの様子"></div><figcaption>全体ゼミ</figcaption></figure>
    <figure><div class="photo r43"><img src="{A}/r/conf_comsys.jpg" alt="学会でポスター発表をする学生"></div><figcaption>学会でのポスター発表</figcaption></figure>
    <aside class="qr" aria-label="スマホで開くためのQRコード">{qr}<div><p>スマホでも開けます</p><small>tkoita.github.io/<wbr>nislab-pages/v2</small></div></aside>
  </div>
</div>

<section data-part="3つの入口" style="border-top:1px solid var(--line)">
  <div class="vg-inline" data-vg-inline></div>
  <h2 class="h2 mt40">3つの入口</h2>
  <p>3つとも同じ研究室の紹介で，切り口がちがうだけです．順番はないので，気になるものから見てください．</p>
  <div class="portals">{ph}</div>
</section>

<section data-part="先輩たち">
  <h2 class="h2">このあと研究を紹介する先輩たち</h2>
  <p>研究室のB4・M1の4人が，自分の研究と研究室の様子を紹介します．</p>
  {people_html()}
</section>
{openlab_html()}
</main>
'''
    html += FOOT
    (HERE / 'index.html').write_text(html, encoding='utf-8')


# ================================================================== しくみで知る（story1.html）
def build_story1():
    html = head('しくみで知る — NISLab 研究室紹介', '研究室が4つの技術（IoT・クラウド・AI・クラウドソーシング）をどう組み合わせているかを，4つの段階で説明します．')
    html += bar('story1.html')
    html += f'''<main class="wrap">
<div class="head" data-part="はじめに">
  <p class="kicker">研究室紹介　しくみで知る</p>
  <h1>4つの技術を組み合わせるしくみ</h1>
  <p class="lead">研究室では，IoT，クラウド，AI，クラウドソーシングを組み合わせて，1つのシステムとして動かします．何をどう組み合わせているのかを，4つの段階で説明します．</p>
  {toc([('s1-1', '1つの技術では足りない'), ('s1-2', '4つの技術の役割'), ('s1-3', '組み合わせるしくみ'), ('s1-4', '研究の例と始め方')])}
</div>
{movie_html()}

<section id="s1-1" data-part="1 1つの技術では足りない">
  {step_h(1, '1つの技術では足りない')}
  <div class="body-text mt16">
    <p>たとえば洪水のとき，屋根の上などに取り残された人を探す場面を考えます．</p>
    <p>ドローンでスマホの電波を拾えても，そのデータを集めて計算する場所がなければ使えません．AIで人のいる場所を推定するにも，データと計算機が必要です．人がどう避難するかのように，人に聞かないとわからないこともあります．</p>
  </div>
  <div class="grid4 mt24">
    <div class="box">{tc('iot', 'IoT だけでは', '電波やセンサーの値は測れます．ただ，測ったデータを集めて計算する場所が別に必要です．', en_label=False)}</div>
    <div class="box">{tc('cloud', 'クラウド だけでは', '計算する力はあります．ただ，現場のデータがなければ計算できません．', en_label=False)}</div>
    <div class="box">{tc('ai', 'AI だけでは', '場所や危険を推定できます．ただ，学ぶためのデータと計算機が必要です．', en_label=False)}</div>
    <div class="box">{tc('crowd', 'クラウドソーシング だけでは', '多くの人の知恵を集められます．ただ，それだけでは現場の様子はわかりません．', en_label=False)}</div>
  </div>
  <p class="mt24">4つを組み合わせて，はじめて使えるシステムになります．</p>
</section>

<section id="s1-2" data-part="2 4つの技術の役割">
  {step_h(2, '4つの技術の役割')}
  <p class="mt16">研究室では，4つの技術にそれぞれ次の役割があると考えています．</p>
  <div class="grid4 mt24">
    <div class="box">{tc('iot', '現実の世界をデータにする', 'ドローンやセンサーで，人や物の様子を測ります．', '例：ドローンでスマホのWi-Fi電波を測る')}</div>
    <div class="box">{tc('cloud', 'データを集めて計算する', '集まったデータを，クラウドで安く速く計算します．', '例：割安なクラウドを，止まりにくい時間帯に使う')}</div>
    <div class="box">{tc('ai', 'データから推定・判断する', 'データから，人のいる場所や危険を推定します．', '例：電波の強さから，人のいる場所を推定する')}</div>
    <div class="box">{tc('crowd', '多くの人の知恵を集める', 'AIだけでは決められないことを，多くの人の力で解きます．', '例：VRで避難を体験してもらい，行動を記録する')}</div>
  </div>
</section>

<section id="s1-3" data-part="3 組み合わせるしくみ">
  {step_h(3, '組み合わせるしくみ')}
  <div class="split mt24">
    <div class="body-text">
      <p>4つの技術を組み合わせるには，大きな仕事を小さく分けて計算機や人に配り，そのあいだでデータを受け渡し，結果を集めて1つの答えにするしくみが必要です．このしくみを<b>分散システム</b>といいます．</p>
      <p>研究室の研究は，この分散システムの考え方でつながっています．</p>
    </div>
    <figure class="fig">{ill_logic()}</figure>
  </div>
  <div class="trio mt24">
    <div><b>分ける</b><span>仕事を小さく分けて，計算機や人に配る</span></div>
    <div><b>つなぐ</b><span>4つの技術のあいだでデータを受け渡す</span></div>
    <div><b>集める</b><span>結果を集めて，1つの答えにする</span></div>
  </div>
  <div class="box soft mt24">
    <p>パソコンでは，OSがCPU・メモリ・ディスクをまとめて，その上でソフトが動きます．研究室では，分散システムが4つの技術をまとめて，その上で研究が動くと考えています．そこで，この分散システムを「AI社会のOS」と呼んでいます．</p>
    <div class="analogy mt16">
      <div class="row"><span>パソコン</span><div class="flow"><b>CPU・メモリ・ディスク</b><i>→</i><b class="k">OS</b><i>→</i><b>ソフト</b></div></div>
      <div class="row"><span>研究室</span><div class="flow"><b>IoT・クラウド・AI・クラウドソーシング</b><i>→</i><b class="k">分散システム</b><i>→</i><b>研究</b></div></div>
    </div>
  </div>
</section>

<section id="s1-4" data-part="4 研究の例と始め方">
  {step_h(4, '研究の例と始め方')}
  <p class="mt16">この考え方で進めている研究の例です．</p>
  <div class="grid3 mt24">
    <div class="ex"><div class="photo r32"><img src="{A}/r/bousai_vr.jpg" alt="VRで洪水からの避難を体験する人" loading="lazy"></div><div class="in">
      <h3>洪水のとき，人を探す</h3>{chips('iot', 'cloud', 'ai', 'crowd')}
      <p>ドローンでスマホの電波を測り，AIで人のいる場所を推定します．実験では，人を見つけるまでの時間が約10分の1になりました．</p></div></div>
    <div class="ex"><div class="photo r32"><img src="{A}/r/hearing_table.jpg" alt="農家の方に話を聞く学生" loading="lazy"></div><div class="in">
      <h3>農業の人手不足を助ける</h3>{chips('crowd', 'cloud')}
      <p>農家の方に話を聞き，人と作業を割り振るシステムをつくっています．研究室から生まれた会社が，このシステムを現場で使っています．</p></div></div>
    <div class="ex"><div class="photo r32"><img src="{A}/r/icaise_talk.jpg" alt="国際会議で発表する学生" loading="lazy"></div><div class="in">
      <h3>生成AIにクラウドを設定させる</h3>{chips('ai', 'cloud')}
      <p>生成AIが書いたクラウドの設定が正しいかを自動で確かめ，まちがいを直す研究です．</p></div></div>
  </div>
  <h3 class="mt40">どの技術から始めてもかまいません</h3>
  <p class="mt8">研究の入口になるテーマの例です．</p>
  <div class="grid4 mt16">
    <div class="box">{tc('iot', 'ドローンで人を探す', 'ドローンで電波を測り，人のいる場所を推定する')}</div>
    <div class="box">{tc('cloud', 'クラウドを安く確実に使う', '割安なクラウドを，止まりにくい時間帯を選んで使う')}</div>
    <div class="box">{tc('ai', '生成AIでクラウドを組む', '生成AIにクラウドの設定を書かせ，自動で確かめる')}</div>
    <div class="box">{tc('crowd', '人の知恵を集める', 'VRで避難のしかたを集める．農家の方の話をシステムにする')}</div>
  </div>
</section>

<section data-part="学会発表・起業・就職">
  <h2 class="h2">学会発表・起業・就職</h2>
  <p>研究は，学会での発表や，会社づくり，就職につながっています．</p>
  <div class="mt32">{after_html()}</div>
</section>
{tail_html('story1.html')}
</main>
'''
    html += FOOT
    (HERE / 'story1.html').write_text(html, encoding='utf-8')


# ================================================================== 研究の例で知る（story2.html）
def build_story2():
    html = head('研究の例で知る — NISLab 研究室紹介', '洪水のとき，取り残された人をドローンで探す研究を例に，研究室の4つの技術の使い方を紹介します．')
    html += bar('story2.html')
    html += f'''<main class="wrap">
<div class="head" data-part="はじめに">
  <p class="kicker">研究室紹介　研究の例で知る</p>
  <h1>洪水のとき，取り残された人をドローンで探す</h1>
  <p class="lead">防災の研究を例に，4つの技術がどう使われているかを見ていきます．ここでは，研究室で進めているいくつかの研究を，1つの流れにまとめて紹介します．</p>
  {toc([('s2-1', '困っていること'), ('s2-2', '電波を集める'), ('s2-3', '場所を推定する'), ('s2-4', '結果と，ほかの研究')])}
</div>
{movie_html()}

<section id="s2-1" data-part="1 困っていること">
  {step_h(1, '困っていること')}
  <div class="split mt24">
    <div class="body-text">
      <p>洪水などの災害では，家の屋根の上などに人が取り残されることがあります．広い範囲を人が歩いて探すと時間がかかり，夜や水の中では探すこと自体が難しくなります．</p>
      <p>一方で，取り残された人の多くはスマホを持っています．スマホは，Wi-Fiの電波を出しています．この電波を手がかりに，人のいる場所を探せないかと考えました．</p>
    </div>
    <figure class="fig">{ill_story()}<figcaption class="cap">図はイメージです．</figcaption></figure>
  </div>
</section>

<section id="s2-2" data-part="2 電波を集める">
  {step_h(2, '電波を集める')}{chips('iot', 'cloud')}
  <div class="body-text mt16">
    <p>ドローンを飛ばしながら，スマホが出すWi-Fiの電波の強さを測ります（IoT）．測ったデータはクラウドに集めて計算します（クラウド）．</p>
    <p>研究室では，料金が割安な代わりに途中で止まることがあるクラウドを，止まりにくい時間帯を選んで使う研究もしています．</p>
  </div>
  <ol class="flow4 mt24">
    <li><span class="tech t-iot"><img src="{TECH['iot'][2]}" alt="">IoT</span><b>測る</b><span>ドローンで，スマホの電波の強さを測る</span></li>
    <li><span class="tech t-cloud"><img src="{TECH['cloud'][2]}" alt="">CLOUD</span><b>集めて計算する</b><span>測ったデータをクラウドに集める</span></li>
    <li><span class="tech t-ai"><img src="{TECH['ai'][2]}" alt="">AI</span><b>推定する</b><span>電波の強さから，人のいる場所を推定する</span></li>
    <li><span class="tech t-crowd"><img src="{TECH['crowd'][2]}" alt="">CROWD</span><b>人の知恵を足す</b><span>VRで集めた避難のしかたのデータを使う</span></li>
  </ol>
</section>

<section id="s2-3" data-part="3 場所を推定する">
  {step_h(3, '場所を推定する')}{chips('ai', 'crowd')}
  <div class="split mt24">
    <div class="body-text">
      <p>AIが電波の強さから，人のいる場所を推定します（AI）．</p>
      <p>また，人がどう逃げるかを知るために，VRで洪水からの避難を体験してもらい，その行動を記録しています（クラウドソーシング）．このVRで集めた避難行動の研究は，情報処理学会の論文賞を受けました．</p>
    </div>
    <figure class="fig"><div class="photo r43"><img src="{A}/r/bousai_vr.jpg" alt="VRで洪水からの避難を体験する人" loading="lazy"></div><figcaption class="cap">VRで洪水からの避難を体験してもらう（ぼうさいこくたい2026）</figcaption></figure>
  </div>
</section>

<section id="s2-4" data-part="4 結果と，ほかの研究">
  {step_h(4, '結果と，ほかの研究')}
  <div class="result mt24"><span class="v">約200分 → <em>約19分</em></span><p>ドローンを使った実験で，人を見つけるまでの時間が短くなりました．この結果は，国際会議 CSCE 2026 で発表しました．</p></div>
  <p class="mt24">同じように4つの技術を組み合わせて，防災のほかにも次のような研究を進めています．</p>
  <div class="themes mt16">
    <div class="box"><h3>農業の人手不足を助ける</h3><p>農家の方に話を聞き，人と作業を割り振るシステムをつくっています．研究室から生まれた会社が，現場で使っています．</p>{chips('crowd', 'cloud')}</div>
    <div class="box"><h3>生成AIにクラウドを設定させる</h3><p>生成AIが書いたクラウドの設定が正しいかを自動で確かめ，まちがいを直します．</p>{chips('ai', 'cloud')}</div>
    <div class="box"><h3>人の力でAIの苦手を補う</h3><p>AIだけでは判断が難しい問題を，インターネットで多くの人に少しずつ解いてもらうしくみをつくります．</p>{chips('crowd', 'ai')}</div>
  </div>
  <div class="box soft mt32"><p>このように，4つの技術を組み合わせて動かすしくみ（分散システム）が，研究室の研究に共通する考え方です．くわしくは「<a href="story1.html">しくみで知る</a>」で説明しています．</p></div>
</section>

<section data-part="学会発表・起業・就職">
  <h2 class="h2">学会発表・起業・就職</h2>
  <p>研究は，学会での発表や，会社づくり，就職につながっています．</p>
  <div class="mt32">{after_html()}</div>
</section>
{tail_html('story2.html')}
</main>
'''
    html += FOOT
    (HERE / 'story2.html').write_text(html, encoding='utf-8')


# ================================================================== 4年間で知る（story3.html）
THEMES = [
    ('ドローンで人を探す', 'ドローンでスマホのWi-Fi電波を測り，人のいる場所を推定する', ['iot', 'ai', 'cloud']),
    ('VRで洪水からの避難を調べる', '洪水のVR空間をつくり，人がどう逃げるかを記録して分析する', ['crowd', 'ai']),
    ('農家の困りごとをシステムにする', '農家の方に話を聞き，人と作業を割り振るシステムをつくる', ['crowd', 'cloud']),
    ('生成AIにクラウドを設定させる', '生成AIが書いたクラウドの設定を，自動で確かめて直す', ['ai', 'cloud']),
    ('クラウドを安く確実に使う', '割安だが途中で止まることがあるクラウドを，止まりにくい時間帯を選んで使う', ['cloud']),
    ('人の力でAIの苦手を補う', 'AIだけでは判断が難しい問題を，多くの人に少しずつ解いてもらう', ['crowd', 'ai']),
]


def build_story3():
    themes = ''.join(f'<div class="box"><h3>{t}</h3><p>{d}</p>{chips(*ks)}</div>' for t, d, ks in THEMES)
    html = head('4年間で知る — NISLab 研究室紹介', '研究室に配属されてから修士課程を終えるまでに何をするのかを，ゼミ・研究・学会発表・卒業後の進路の順に紹介します．')
    html += bar('story3.html')
    html += f'''<main class="wrap">
<div class="head" data-part="はじめに">
  <p class="kicker">研究室紹介　4年間で知る</p>
  <h1>配属されてから，修士課程を終えるまで</h1>
  <p class="lead">B3で研究室に配属されてから，大学院の修士課程（M1・M2）を終えるまでの流れを紹介します．学部で卒業する人もいます．</p>
  {toc([('s3-1', 'ゼミで学ぶ'), ('s3-2', 'テーマを決めて研究する'), ('s3-3', '学会で発表する'), ('s3-4', '卒業後の進路')])}
</div>
{movie_html()}

<section id="s3-1" data-part="1 ゼミで学ぶ">
  {step_h(1, 'ゼミで学ぶ')}
  <div class="split mt24">
    <div class="body-text">
      <p>B3で配属されると，特別演習が始まります．</p>
      <p>全体ゼミでは，論文の紹介や発表の練習，学会の報告をします．先生との個別ゼミや，院生と1対1で話すメンタリングもあり，研究の進め方を少しずつ身につけていきます．</p>
      <p>2026年の夏には，ほかの学部の研究室やゼミを招いて合同ゼミを開きました（5学部・約70名）．</p>
    </div>
    <div class="pics">
      <figure><div class="photo r169"><img src="{A}/r/lab_seminar.jpg" alt="全体ゼミの様子" loading="lazy"></div><figcaption>全体ゼミ</figcaption></figure>
      <figure><div class="photo r43"><img src="{A}/r/godo_seminar.jpg" alt="合同ゼミの様子" loading="lazy"></div><figcaption>合同ゼミ（2026年7月）</figcaption></figure>
      <figure><div class="photo r43"><img src="{A}/blog/blog21.jpg" alt="特別演習が始まったときの懇親会" loading="lazy"></div><figcaption>特別演習が始まったときの懇親会</figcaption></figure>
    </div>
  </div>
</section>

<section id="s3-2" data-part="2 テーマを決めて研究する">
  {step_h(2, 'テーマを決めて研究する')}
  <div class="body-text mt16">
    <p>B4では自分のテーマを決めて，卒業研究に取り組みます．研究室の研究は，クラウド，クラウドソーシング，AI，IoT のいくつかを組み合わせるものが中心です．</p>
    <p>これまでのテーマの例です．</p>
  </div>
  <div class="themes mt24">{themes}</div>
</section>

<section id="s3-3" data-part="3 学会で発表する">
  {step_h(3, '学会で発表する')}
  <div class="body-text mt16">
    <p>研究の成果は学会で発表します．B4から発表する人が多く，M1・M2では海外の国際会議で英語で発表する人もいます．B3のうちに，特別演習の成果を情報処理学会の全国大会で発表した人もいます．</p>
    <p>2026年度の学会発表は50件で，そのうち12件が国際会議です（4月から，予定を含む）．</p>
  </div>
  {confs_html()}
  <h3 class="mt40">主な受賞</h3>
  <div class="mt16">{awards_html()}</div>
</section>

<section id="s3-4" data-part="4 卒業後の進路">
  {step_h(4, '卒業後の進路')}
  <div class="body-text mt16">
    <p>学部を卒業して大学院に進む人も多く，修了後はさまざまな企業に就職しています．研究室の研究からは会社も生まれていて，在学中から開発に関わる学生もいます．</p>
  </div>
  <h3 class="mt32">主な内定先</h3>
  {companies_html()}
  <h3 class="mt40">研究から生まれた会社</h3>
  {startups_html()}
</section>
{tail_html('story3.html')}
</main>
'''
    html += FOOT
    (HERE / 'story3.html').write_text(html, encoding='utf-8')


if __name__ == '__main__':
    build_index()
    build_story1()
    build_story2()
    build_story3()
    print('wrote', ', '.join(f for f, _, _ in PAGES))
