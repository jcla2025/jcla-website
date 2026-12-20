# -*- coding: utf-8 -*-
"""サイトの中身（文章・活動報告・講習会）をまとめたファイル。
更新するときは基本的にこのファイルだけを編集し、`python3 src/build.py` を実行する。
"""

SITE_URL = "https://www.japan-clinical-lifesupport.org"
ORG_NAME = "一般社団法人日本臨床ライフサポート協会"
ORG_SHORT = "日本臨床ライフサポート協会"
EMAIL = "info@japan-clinical-lifesupport.org"
INARS_TEXT_URL = "https://www.e-shepherd.jp/view/item/013001000001"  # INARSコースガイド（シェパードオンラインショップ）
GA_ID = "G-1RXYZD4NCH"  # Googleアナリティクス（協会アカウント）
LINE_URL = "https://line.me/R/ti/p/@053epnrj"
# お問い合わせフォームの送信先（Google Apps Script のウェブアプリURL。https://script.google.com/macros/s/…/exec）
# 空のあいだはフォームを出さず、メール・LINEの案内だけを表示する。設定手順は apps-script/README.md
FORM_ENDPOINT = ""
KODOMO_CARD_URL = "https://congrant.com/project/jcla/25414"  # こども救命教育募金のクレジットカード寄付ページ（CONGRANT公開後にURLを入れる）
VOLUNTEER_URL = "https://x.gd/QW4lP"  # 講習会の指導ボランティア募集フォーム
SNS = {
    "Instagram": "https://www.instagram.com/japan_clinical_ls/",
    "X（旧Twitter）": "https://x.com/jcla_staff",
    "Facebook": "https://www.facebook.com/people/%E4%B8%80%E8%88%AC%E7%A4%BE%E5%9B%A3%E6%B3%95%E4%BA%BA%E6%97%A5%E6%9C%AC%E8%87%A8%E5%BA%8A%E3%83%A9%E3%82%A4%E3%83%95%E3%82%B5%E3%83%9D%E3%83%BC%E3%83%88%E5%8D%94%E4%BC%9A/61590270840279/",
}
AREAS = "岡山県 備前市・赤磐市・岡山市・倉敷市"  # 救命講習会の主な地域
AREA_PUBLIC = "岡山県（備前市・赤磐市・岡山市・倉敷市ほか）、愛媛県松山市"
AREA_INARS = "中国・四国を中心に、各地のコースの開催を支援"

# 写真：assets/photos/ に置いたファイル名を入れる。None のあいだは仮の枠を表示。
PHOTOS = {
    "hero": "hero-cpr-aed.jpg",       # トップの大きな写真
    "representative": None,           # 代表理事（写真待ち）
    "push": "strength-1.jpg",         # 事業内容：PUSHプロジェクト（地域での講習）
    "inars": "inars-scenario.jpg",    # 事業内容：INARS（シナリオ演習）
    "volunteer": "volunteer-team.jpg",  # 事業内容：地域の救護・ボランティア（おかやまPUSHインストラクター）
    "strength-1": "strength-2.jpg",   # 強み01（プロの指導）：INARSのシナリオ演習
    "strength-2": "cpr-closeup.jpg",  # 強み02（一歩を踏み出す）：胸骨圧迫の実技
    "strength-3": "strength-1.jpg",   # 強み03（地域）：地域での講習
    "courses": "hall-training.jpg",   # 講習会案内：これまでの講習会（赤磐医師会病院での救命講習会）
    # 未使用：inars-group.jpg（INARS 集合写真）
}

# ---------------- 講習プラン ----------------
PLANS = [
    {
        "name": "救命サポーター ベーシック",
        "time": "90分",
        "note": "はじめての方に",
        "featured": False,
        "text": "胸骨圧迫とAEDの使い方を中心に、「その場で動ける」ための基本を短時間で身につけるコースです。",
        "fee": "ご相談ください",
        "target": "どなたでも（学校・企業・地域団体など）",
    },
    {
        "name": "救命サポーター スタンダード",
        "time": "180分",
        "note": "日本防災士機構 認定",
        "featured": True,
        "text": "普通救命講習Ⅰと同等のカリキュラム・時間で行うコース。日本防災士機構より、防災士資格取得のための救命講習として認められています。",
        "fee": "ご相談ください",
        "target": "防災士を目指す方、職場で救命の役割を担う方など",
    },
]

# ---------------- トップで大きく案内する講習会 ----------------
# EVENTS の "series" が一致する講習会を、トップと講習会ページの目立つ枠にまとめて表示する。
# 全会場の開催日が過ぎると自動で消える。次の講習会では中身を書き換えるだけでよい。
FEATURED = {
    "series": "2026-12",
    "eyebrow": "12月の救命講習会　受付中",
    "title": "贈ろう、安心を",
    "subtitle": "お餅の季節の前に。窒息と心肺蘇生の救命講習会",
    "text": "お餅を食べる機会が増える年末年始の前に、胸骨圧迫・AEDの使い方と、のどに物が詰まったときの対応を一緒に学びましょう。はじめての方も、お子さまも歓迎です。",
    "points": ["参加無料", "約90分", "どなたでも"],
    "apply": "https://x.gd/Sxu5a",
    # チラシ：EVENTS の "flyer" に assets/flyers/ のファイル名（拡張子なし）を書くと、.jpg（見本）と .pdf（ダウンロード）を表示
    "flyer_note": "印刷して配ったり、メールやLINEで送ったりして、ご家族・職場・地域の方へご自由にご紹介ください。",
    # 主催・共催・後援・協賛（全会場共通）。会場ごとの分は EVENTS の "support"（後援）・"cohost"（共催）に書く
    "organizer": "一般社団法人日本臨床ライフサポート協会",
    "support_label": "後援",
    "support": ["公益社団法人岡山県医師会", "公益社団法人岡山県看護協会", "岡山県教育委員会", "医療法人平病院", "山陽新聞社"],
    "sponsor": ["Reuse Pro"],
    "note": "3会場とも同じフォームから申し込めます。修了証をお作りするため、ご家族で参加する場合もお一人ずつご入力ください。",
    # ---- 終わった後の「開催しました」表示（最終日の翌日から after_days 日間） ----
    # 写真は src/static/assets/photos/ に置いてファイル名を書く（名札が写らないもの）。参加人数は EVENTS の "participants"。
    # 開催報告の記事ができたら、その slug を "report" に書くと記事へのボタンが出る。
    "after_days": 21,
    "thanks_title": "ご参加ありがとうございました",
    "thanks_text": "寒い中ご参加いただいた皆さま、運営を支えてくださったボランティアの皆さま、後援・協力いただいた皆さまに心より感謝申し上げます。",
    "photos": [],
    "report": None,
    # 開催しました の枠に出す注意書き（講習会のテーマに合わせて毎回書き換える。不要なら None）
    "after_caution": {
        "title": "年末年始は、のどの詰まりに気をつけましょう",
        "text": "お餅を食べる機会が増える年末年始は、食べ物がのどに詰まる事故が起こりやすい季節です。特に小さなお子さまとご高齢の方は、周りの方が気にかけてあげてください。",
        "tips": ["小さく切って食べる", "お茶や汁物でのどを潤してから", "ゆっくり、よくかんで食べる", "お子さま・ご高齢の方の食事は、周りで見守る"],
    },
    # 開催しました の枠で配る資料（日程の入っていないもの）。assets/flyers/ に 名前.pdf・名前.jpg・名前-large.jpg を置く
    "after_handout": {
        "file": "2026-12-choking",
        "title": "ご家庭で使える資料「のどの詰まりに気をつけて」",
        "label": "のどの詰まりに気をつけて（A4・1枚）",
        "note": "詰まらせないための工夫と、もしものときの動き方をA4・1枚にまとめました。冷蔵庫に貼ったり、ご家族やご近所の方に送ったりして、ご自由にお使いください。",
        "dl": "のどの詰まりに気をつけて_日本臨床ライフサポート協会.pdf",
    },
}

# ---------------- 講習会がない時期の「出張講習会、うかがいます」枠（トップ） ----------------
# 受付中・開催しましたの表示がない時期に、トップの大きな枠に出す。季節（月）でテーマが自動で替わる。
OUTREACH = {
    "title": "出張講習会、うかがいます",
    "lead": "参加者を集めていただければ、救命講習は無料でうかがいます。",
    "conditions": [
        "参加者の目安は10名ほどから",
        "会場（集会所・体育館・会議室など）と、参加者の募集をお願いします",
        "訓練用の人形・AEDトレーナーは協会が持参します",
        "日時・内容・時間（60〜180分）はご相談に応じます",
    ],
    "places": ["町内会・自治会", "PTA・子ども会", "職場・事業所", "学童・スポーツ少年団", "サークル・地域の集まり"],
    "button": "出張講習を相談する",
    # 月 → (小見出し, 見出し, 本文)
    "seasons": [
        ((12, 1, 2), "冬の救命講習", "お餅と冬の事故に備える",
         "年末年始はお餅による窒息、冬場は入浴中の事故が増える季節です。のどに物が詰まったときの対応と、胸骨圧迫・AEDの使い方を、集まりのついでに学んでみませんか。"),
        ((3, 4, 5), "春の救命講習", "新しい1年のはじまりに",
         "新年度、部活動やスポーツ少年団の活動が始まる季節です。練習や試合中の「もしも」に、指導者・保護者・子どもたちが動けるように。チームや職場の新しい仲間と一緒にどうぞ。"),
        ((6, 7, 8), "夏の救命講習", "水の事故と熱中症の前に",
         "海・川・プールや熱中症の事故が増える夏の前に。人工呼吸を含めた心肺蘇生や、熱中症の応急手当も一緒に学べます。9月9日の「救急の日」に合わせた講習会のご相談も受け付けています。"),
        ((9, 10, 11), "秋の救命講習", "運動会・大会・地域行事の前に",
         "運動会やマラソン大会、地域のお祭りが多い季節です。行事の前に、運営スタッフや参加者で胸骨圧迫とAEDの使い方を確認しておきませんか。イベント会場での体験ブースもご相談ください。"),
    ],
}

# ---------------- 講習会（開催予定・過去） ----------------
# report に活動報告の slug を書くと、開催実績の表から記事へリンクする。
# date は "YYYY-MM-DD"。今日より後の日付は「開催予定」、それ以前は「これまでの講習会」に自動で振り分け。
EVENTS = [
    # ---- 2026年12月 救命講習会「贈ろう、安心を」 ----
    {
        "date": "2026-12-19", "time": "14:00〜15:30",
        "title": "贈ろう、安心を 市民向け救命講習会（西大寺会場）", "series": "2026-12", "venue": "藤田病院", "flyer": "2026-12-saidaiji", "cohost": ["医療法人社団 藤田病院"], "support": ["岡山市教育委員会", "岡山市消防局"], "area": "岡山市東区西大寺",
        "text": "胸骨圧迫・AEDの使い方と、年末年始に多い窒息への対応を学ぶ無料の講習会です。",
        "place": "藤田病院（岡山市東区西大寺）",
        "fee": "無料", "apply": "https://x.gd/Sxu5a",
    },
    {
        "date": "2026-12-20", "time": "10:00〜11:30",
        "title": "贈ろう、安心を 市民向け救命講習会（備前会場）", "series": "2026-12", "venue": "市立備前病院", "flyer": "2026-12-bizen", "support": ["備前市", "備前市教育委員会", "備前市社会福祉協議会"], "area": "備前市",
        "text": "胸骨圧迫・AEDの使い方と、年末年始に多い窒息への対応を学ぶ無料の講習会です。",
        "place": "市立備前病院（備前市）",
        "fee": "無料", "apply": "https://x.gd/Sxu5a",
    },
    {
        "date": "2026-12-20", "time": "13:30〜15:00",
        "title": "贈ろう、安心を 市民向け救命講習会（赤磐会場）", "series": "2026-12", "venue": "赤磐医師会病院", "flyer": "2026-12-akaiwa", "support": ["公益社団法人赤磐医師会", "赤磐市", "赤磐市教育委員会"], "area": "赤磐市",
        "text": "胸骨圧迫・AEDの使い方と、年末年始に多い窒息への対応を学ぶ無料の講習会です。",
        "place": "赤磐医師会病院（赤磐市）",
        "fee": "無料", "apply": "https://x.gd/Sxu5a",
    },
    {
        "date": "2026-09-06", "time": "18:00〜",
        "title": "救急の日 救命講習会（奉還町会場）", "report": "2026-09-kyukyu-no-hi-report",
        "text": "奉還町の火災復興チャリティーイベントとあわせて開催しました。",
        "place": "岡山TONKAN（岡山市北区奉還町）",
    },
    {
        "date": "2026-09-06", "time": "14:00〜15:30",
        "title": "救急の日 救命講習会（岡山西川会場）", "report": "2026-09-kyukyu-no-hi-report",
        "text": "胸骨圧迫・AED・小児の窒息対応を学ぶ無料講習。岡山大学病院 小児救急科 共催。",
        "place": "西川アイプラザ 会議室2（岡山市）",
        "apply": "https://x.gd/1U4ns", "fee": "無料",
    },
    {
        "date": "2026-09-06", "time": "10:00〜11:30",
        "title": "救急の日記念 赤磐救命救急2026", "report": "2026-09-kyukyu-no-hi-report",
        "text": "胸骨圧迫・AED・小児の窒息対応を学ぶ無料講習。受講修了証を交付。",
        "place": "赤磐医師会病院 4階会議室（岡山県赤磐市下市187-1）",
        "apply": "https://x.gd/Sxu5a", "fee": "無料",
    },
    {
        "date": "2025-12-21", "time": "10:00〜11:30",
        "title": "【赤磐市】クリスマスの願いを叶える年末年始救命講習会",
        "text": "心肺蘇生法・AED・窒息対応を演習形式で学びました。",
        "place": "赤磐医師会病院 4階会議室（岡山県赤磐市下市187-1）",
    },
    {
        "date": "2025-11-08", "time": "14:00〜15:30",
        "title": "市民のための救命講習会（おかやまマラソン関連）",
        "text": "心肺蘇生法とAEDの使い方を実践形式で学びました。",
        "place": "シゲトーアリーナ岡山（岡山市北区いずみ町2-1-3）",
    },
]

# ---------------- 活動報告 ----------------
# tag は次のどれか（サイトのメニューと同じ分け方）。ここにない tag を書くと build でエラーになる。
REPORT_CATEGORIES = ["救命講習会", "INARSコース", "地域活動・ボランティア", "お知らせ"]
# slug は URL になる（英数字とハイフン）。old_paths は旧Wixサイトの記事URL（転送用）。
REPORTS = [
    {
        "slug": "2026-08-push-sports",
        "photo": "training-hands.jpg",
        "date": "2026-08-17",
        "tag": "救命講習会",
        "title": "未来のアスリートを守る！スポ少の仲間と繋ぐ「PUSH講習会」",
        "excerpt": "日本循環器協会との共同事業「健康ハートの日」に関連したPUSH講習会を開催し、延べ240名が参加しました。",
        "old_paths": ["post/「健康ハートの日」関連push講習会を開催しました"],
        "body": """
<p>日本臨床ライフサポート協会は、日本循環器協会との共同事業「健康ハートの日」に関連したPUSH講習会を開催しました。</p>
<p>本年度は「スポーツ中の突然死ゼロ」に注力し、7月3日に旭操スポーツ少年団で150名を対象に先行開催を実施。その後、8月8日には地域サッカーチーム（15名）への出張講習、8月9日には岡山市会場（10名）と倉敷中央病院会場（65名、全国オンライン中継）で開催し、延べ240名が参加しました。</p>
<h2>参加者の声</h2>
<p>参加者からは「チームメイトや大切な人の命を守る意識が高まった」という声が寄せられました。子どもたちからは「やり方が分かった」、保護者の方からは「親子で受けられて良かった」との感想をいただきました。</p>
<h2>今後に向けて</h2>
<p>協会は現在、岡山県内でのコア団体設立を目指し、持続可能な救命講習体制の構築を進めています。今後も、プレイヤーが仲間の命を守る「岡山モデル」の発信と、地域の救命率向上に取り組んでまいります。</p>
""",
    },
    {
        "slug": "2026-09-kyukyu-no-hi-report",
        "photo": "infant-cpr.jpg",
        "date": "2026-09-06",
        "tag": "救命講習会",
        "title": "2026年「救急の日」救命講習会 開催報告（赤磐・岡山西川・奉還町）",
        "excerpt": "9月6日の「救急の日」に、赤磐・岡山西川・奉還町の3会場で、胸骨圧迫・AED・小児の窒息対応を学ぶ無料の救命講習会を開催しました。",
        "old_paths": ["post/救命講習会を開催決定", "reports/2026-09-kyukyu-no-hi-annai"],
        "body": """
<p>一般社団法人日本臨床ライフサポート協会は、9月6日（日）の「救急の日」に合わせ、岡山県内の3会場で無料の救命講習会を開催しました。胸骨圧迫（心臓マッサージ）とAEDの使い方に加え、小さなお子さんの窒息への対応も実技で練習しました。</p>
<h2>午前：赤磐会場</h2>
<table class="info-table">
<tr><th>日時</th><td>2026年9月6日（日）10:00〜11:30</td></tr>
<tr><th>会場</th><td>赤磐医師会病院 4階会議室</td></tr>
<tr><th>参加</th><td>約25名</td></tr>
</table>
<h2>午後：岡山西川会場</h2>
<table class="info-table">
<tr><th>日時</th><td>2026年9月6日（日）14:00〜15:30</td></tr>
<tr><th>会場</th><td>西川アイプラザ 会議室2</td></tr>
<tr><th>共催</th><td>岡山大学病院 小児救急科</td></tr>
<tr><th>参加</th><td>約22名</td></tr>
</table>
<h2>夜：奉還町会場</h2>
<table class="info-table">
<tr><th>日時</th><td>2026年9月6日（日）18:00〜</td></tr>
<tr><th>会場</th><td>岡山TONKAN（岡山市北区奉還町）</td></tr>
<tr><th>内容</th><td>奉還町の火災復興チャリティーイベントとあわせて開催</td></tr>
</table>
<p>当日の様子は、RSK山陽放送とテレビせとうちで紹介されました。</p>
<p>講習会の運営には、ボランティアの皆さんにもご協力いただきました。ご参加・ご協力いただいた皆様、ありがとうございました。次回の講習会の日程は<a href="../../courses/#schedule">救命講習会</a>のページでご案内しています。</p>
"""
    },
    {
        "slug": "2025-09-inars-hiroshima",
        "photo": "aed-open.jpg",
        "date": "2025-09-20",
        "tag": "INARSコース",
        "title": "広島市内でINARSコースを6年ぶりに開催",
        "excerpt": "2025年9月20日（土）、第8回INARSコースが広島市南区民文化センターで開催されました。",
        "old_paths": ["post/広島市内でinarsコース開催"],
        "body": """
<p>広島の皆さま、そして医療従事者の皆さま、大変お待たせいたしました！2025年9月20日（土）、INARSコースが6年ぶりに広島市内で開催されました。当協会も開催を支援しました。</p>
<p>広島市南区民文化センターを会場に、記念すべき第8回INARSコースを開催。6年ぶりの開催にもかかわらず、地域の医療従事者の方に多数ご参加いただき、一ノ瀬病院からも複数の方にお越しいただきました。</p>
<p>本コースでは、患者さんの急変を予防し、迅速に対応するための実践的なスキルを学びました。参加者の皆さまは真摯な姿勢で学習に取り組まれていました。</p>
<p>習得した知識と技術が臨床現場で活かされ、地域の医療安全の向上につながることを期待しています。</p>
""",
    },
    {
        "slug": "2025-09-kyukyu-no-hi-report",
        "photo": "aed-pads.jpg",
        "date": "2025-09-11",
        "tag": "救命講習会",
        "title": "『救急の日』イベント開催報告（赤磐・備前・松山）",
        "excerpt": "2025年9月7日（日）『救急の日』に開催した市民向け救命講習会は、3つの会場で無事に終了しました。",
        "old_paths": ["post/『救急の日』イベント開催報告"],
        "body": """
<p>2025年9月7日（日）『救急の日』に開催した市民向け救命講習会は、3つの会場で無事に終了いたしました。飛び入り参加も含め、多くの皆様にご参加いただき、心より感謝申し上げます。</p>
<h2>岡山・赤磐会場</h2>
<p>当日は42名の方にご参加いただきました。心肺蘇生法やAEDの使い方を真剣に学び、熱心に実技に取り組む姿が印象的でした。</p>
<h2>岡山・備前会場</h2>
<p>25名の参加者が集まり、会場は熱気に包まれました。備前市内の企業の方にも多数ご参加いただき、岡山県議会議員および備前市議会議員の方も一緒に講習を受講されました。</p>
<h2>愛媛・松山会場</h2>
<p>松山でも多くの方にご参加いただき、応急手当の重要性を改めて認識し、積極的に講習に取り組んでくださいました。</p>
<p>参加された皆様からいただいた「分かりやすかった」「とても役に立った」といったお声は、今後の活動の大きな励みになります。これからも、命を守るための知識と技術を広める活動を続けてまいります。</p>
""",
    },
]

# ---------------- 中四国INARSコース ----------------
# MeCCSO公式の申込一覧： https://meccso.jp/inars/inars-register.html
# コースを立ち上げたら、ここに1件追加する（url は各コースの「個人申込」ページ）。
# 開催日が過ぎたものは自動で「これまでのコース」に移る。
INARS_LIST_URL = "https://meccso.jp/inars/inars-register.html"
INARS_COURSES = [
    {"date": "2026-10-11", "time": "13:00〜18:30", "title": "第3回住友病院INARSコース",
     "place": "住友病院（大阪府大阪市）", "fee": "8,000円",
     "url": "https://meccso.jp/inars/inars-register/439-di3hui-zhu-you-bing-yuaninarskosu.html"},
    {"date": "2026-11-15", "time": "9:00〜14:30", "title": "第3回北海道INARSコース in 札幌東徳洲会病院", "note": "職員限定",
     "place": "札幌東徳洲会病院（北海道札幌市）", "fee": "10,000円",
     "url": "https://meccso.jp/inars/inars-register/465-di3hui-bei-hai-daoinarskosu-in-zha-huang-dong-de-zhou-hui-bing-yuan.html"},
    {"date": "2026-10-17", "time": "12:15〜17:50", "title": "第14回高知赤十字病院INARSコース", "note": "赤十字病院職員限定",
     "place": "高知赤十字病院（高知県高知市）", "fee": "8,000円",
     "url": "https://meccso.jp/inars/inars-register/457-di14hui-gao-zhi-chi-shi-zi-bing-yuaninarskosu-chi-shi-zi-bing-yuan-zhi-yuan-xian-dingkosu.html"},
    {"date": "2026-10-17", "time": "13:00〜18:30", "title": "第56回鳥取INARSコース", "note": "受講者限定",
     "place": "鳥取大学医学部附属病院（鳥取県米子市）", "fee": "10,000円",
     "url": "https://meccso.jp/inars/inars-register/444-di56hui-niao-quinarskosu.html"},
    {"date": "2026-10-18", "time": "12:15〜17:50", "title": "第15回高知赤十字病院INARSコース", "note": "公募コース",
     "place": "高知赤十字病院（高知県高知市）", "fee": "8,000円",
     "url": "https://meccso.jp/inars/inars-register/458-di15hui-gao-zhi-chi-shi-zi-bing-yuaninarskosu-gong-mukosu.html"},
    {"date": "2026-11-14", "time": "10:00〜16:30", "title": "第17回高知INARSコース", "note": "高知大学医学部附属病院職員限定",
     "place": "高知大学医学部附属病院（高知県南国市）", "fee": "8,000円",
     "url": "https://meccso.jp/inars/inars-register/477-di17hui-gao-zhiinarskosu-gao-zhi-da-xue-yi-xue-bu-fu-shu-bing-yuan-zhi-yuan-xian-dingkosu.html"},
    {"date": "2026-11-28", "time": "13:00〜18:30", "title": "第57回鳥取INARSコース", "note": "受講者限定",
     "place": "鳥取大学医学部附属病院（鳥取県米子市）", "fee": "10,000円",
     "url": "https://meccso.jp/inars/inars-register/476-di57hui-niao-quinarskosu.html"},
    {"date": "2026-12-05", "time": "13:00〜18:30", "title": "第13回徳島INARSコース in つるぎ町立半田病院",
     "place": "つるぎ町立半田病院（徳島県つるぎ町）", "fee": "8,000円",
     "url": "https://meccso.jp/inars/inars-register/478-di13hui-de-daoinarskosu-in-tsurugi-ting-li-ban-tian-bing-yuan.html"},
    {
        "date": "2026-12-06", "time": "12:30〜18:00",
        "title": "第11回香川INARSコース in まるがめ医療センター",
        "place": "まるがめ医療センター（香川県丸亀市）",
        "fee": "8,000円",
        "url": "https://meccso.jp/inars/inars-register/462-di11hui-xiang-chuaninarskosu-in-marugame-yi-liaosenta.html",
    },
    {"date": "2027-01-16", "time": "13:00〜18:30", "title": "第14回徳島INARSコース in 徳島県立中央病院",
     "place": "徳島県立中央病院（徳島県徳島市）", "fee": "8,000円",
     "url": "https://meccso.jp/inars/inars-register/481-di14hui-de-daoinarskosu-in-tsurugi-ting-li-ban-tian-bing-yuan.html"},
    {"date": "2027-01-23", "time": "13:00〜18:30", "title": "第58回鳥取INARSコース", "note": "受講者限定",
     "place": "鳥取大学医学部附属病院（鳥取県米子市）", "fee": "10,000円",
     "url": "https://meccso.jp/inars/inars-register/490-di58hui-niao-quinarskosu.html"},
    {"date": "2027-02-06", "time": "13:00〜18:30", "title": "第59回鳥取INARSコース", "note": "受講者限定",
     "place": "鳥取市立病院（鳥取県鳥取市）", "fee": "10,000円",
     "url": "https://meccso.jp/inars/inars-register/492-di59hui-niao-quinarskosu.html"},
    {"date": "2027-02-20", "time": "13:00〜18:30", "title": "第4回住友病院INARSコース",
     "place": "住友病院（大阪府大阪市）", "fee": "8,000円",
     "url": "https://meccso.jp/inars/inars-register/497-di4hui-zhu-you-bing-yuaninarskosu.html"},
    {"date": "2027-02-21", "time": "13:00〜18:30", "title": "第7回富永病院INARSコース",
     "place": "富永病院（大阪府大阪市）", "fee": "8,000円",
     "url": "https://meccso.jp/inars/inars-register/499-di7hui-fu-yong-bing-yuaninarskosu.html"},
    {
        "date": "2025-09-20", "time": "",
        "title": "第8回INARSコース（広島）",
        "place": "広島市南区民文化センター",
    },
]

# ---------------- INARS指導者養成ワークショップ（開催を支援しているもの） ----------------
# url は MeCCSO のワークショップ詳細ページ。full=True で「満席」表示。
INARS_WS_LIST_URL = "https://meccso.jp/inars/ws.html"
INARS_WORKSHOPS = [
    {"date": "2026-11-28", "time": "8:00〜12:30", "title": "第42回鳥取INARS指導者養成ワークショップ",
     "place": "鳥取大学医学部附属病院（鳥取県米子市）", "full": True,
     "url": "https://meccso.jp/inars/ws/475-di42hui-niao-quinars-zhi-dao-zhe-yang-chengwakushoppu.html"},
    {"date": "2026-12-05", "time": "8:00〜12:30", "title": "第11回徳島INARS指導者養成ワークショップ",
     "place": "つるぎ町立半田病院（徳島県つるぎ町）",
     "url": "https://meccso.jp/inars/ws/479-di11hui-de-daoinars-zhi-dao-zhe-yang-chengwakushoppu.html"},
    {"date": "2026-12-06", "time": "8:00〜12:30", "title": "第3回香川INARS指導者養成ワークショップ",
     "place": "まるがめ医療センター（香川県丸亀市）",
     "url": "https://meccso.jp/inars/ws/463-di3hui-xiang-chuaninars-zhi-dao-zhe-yang-chengwakushoppu.html"},
    {"date": "2027-01-16", "time": "8:00〜12:30", "title": "第12回徳島INARS指導者養成ワークショップ",
     "place": "徳島県立中央病院（徳島県徳島市）",
     "url": "https://meccso.jp/inars/ws/480-di12hui-de-daoinars-zhi-dao-zhe-yang-chengwakushoppu.html"},
]

# ---------------- 沿革（事業内容ページ） ----------------
FOUNDED = "2025年4月24日"
HISTORY = [
    ("2013年", "中国・四国エリアでINARSコースの開催支援を始める"),
    ("2016年", "「日本臨床ライフサポート協会」として独立した運営を開始。全国で活動することも見据え、地域名ではなくこの名前を付ける"),
    ("2020年", "新型コロナウイルス感染症の流行により、集合型の研修・講習会を休止"),
    ("2023年", "市民向け救命講習会とINARSコースの支援を中心に、集合研修を再開"),
    ("2025年4月", "一般社団法人日本臨床ライフサポート協会を設立（4月24日）"),
    ("2025年9月", "「救急の日」市民向け救命講習会を岡山（赤磐・備前）と愛媛（松山）の3会場で開催"),
    ("2026年7〜8月", "日本循環器協会「健康ハートの日」関連のPUSH講習会をスポーツ少年団などで開催（延べ240名）"),
    ("2026年9月", "「救急の日」救命講習会を赤磐・岡山西川・奉還町の3会場で開催。RSK・テレビせとうちで紹介される"),
    ("2026年9月", "180分コース（救命サポーター スタンダード）が、日本防災士機構より防災士資格取得のための救命講習として認められる"),
]
