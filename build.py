# -*- coding: utf-8 -*-
"""
TGRZ SPACE 웹사이트 빌드 스크립트
------------------------------------------------------------
수정 후 `python3 build.py` 를 실행하면 HTML 파일이 다시 생성됩니다.
도메인을 바꾸려면 아래 SITE 값 한 줄만 고치면 됩니다.
"""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://tgrzspace.com"          # 정식 도메인
TEL = "+82-10-2384-9580"
TEL_HREF = "+821023849580"
TEL_TXT = "010-2384-9580"
MAIL = "spaceblank0100@gmail.com"
ADDR = "서울특별시 강남구 선릉로121길 29"

# ============================================================ 공통 조각

def head(title, desc, path, noindex=False):
    canon = SITE + ("" if path == "index.html" else "/" + path)
    robots = '<meta name="robots" content="noindex,follow">' if noindex else ""
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<script>document.documentElement.className+=" js";</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="TGRZ SPACE">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/og.png">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/assets/styles.css">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Organization","name":"TGRZ SPACE",
"alternateName":"KTGRZ 공간기획·부동산개발 브랜드","url":"{SITE}","logo":"{SITE}/assets/og.png",
"description":"공실 건물을 통째로 임차해 콘텐츠·IP·조형물·마케팅을 결합한 수익형 브랜드 자산으로 개발하는 KTGRZ의 공간기획 브랜드입니다.",
"address":{{"@type":"PostalAddress","addressLocality":"강남구","addressRegion":"서울특별시","addressCountry":"KR","streetAddress":"선릉로121길 29"}},
"contactPoint":{{"@type":"ContactPoint","telephone":"{TEL}","email":"{MAIL}","contactType":"sales","areaServed":"KR","availableLanguage":["ko","en"]}}}}
</script>
</head>
<body>
<a class="skip" href="#main">본문으로 건너뛰기</a>
"""


MARK = ('<span class="brand__mk" aria-hidden="true">'
        '<svg viewBox="0 0 26 26" width="26" height="26">'
        '<rect width="26" height="26" rx="2" fill="#0f1317"/>'
        '<rect x="6" y="7" width="14" height="1.6" fill="#c6963f"/>'
        '<rect x="6" y="12.2" width="14" height="1.6" fill="#c6963f" opacity=".72"/>'
        '<rect x="6" y="17.4" width="14" height="1.6" fill="#c6963f" opacity=".44"/>'
        '</svg></span>')


def header(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<header class="hdr">
  <div class="wrap hdr__in">
    <a class="brand" href="/">{MARK}<span>TGRZ SPACE</span><span class="brand__sub">by KTGRZ</span></a>
    <button class="burger" type="button" aria-label="메뉴" aria-expanded="false" aria-controls="nav">
      <span></span><span></span><span></span>
    </button>
    <nav class="nav" id="nav" aria-label="주요 메뉴">
      {a('/', '홈', 'home')}
      {a('/model.html', '사업구조', 'model')}
      {a('/proof.html', '실적', 'proof')}
      {a('/contact.html', '문의', 'contact')}
      <a class="btn btn--brass btn--sm nav__cta" href="/contact.html">건물 검토 요청</a>
    </nav>
  </div>
</header>
<main id="main">
"""


CTA = f"""<section class="sec cta">
  <div class="wrap cta__grid">
    <div class="rv">
      <p class="eyebrow">건물 검토 요청</p>
      <h2 class="h2">주소와 층별 면적만<br>보내주셔도 됩니다.</h2>
      <p class="cta__d">도면이나 사진이 없어도 괜찮습니다. 받는 즉시 현장과 상권을 확인하고, 3영업일 안에 1차 검토 의견을 드립니다. 검토는 무료이며, 진행하지 않으셔도 비용은 발생하지 않습니다.</p>
      <div class="btnrow">
        <a class="btn btn--brass" href="/contact.html">문의 양식 작성하기</a>
        <a class="btn btn--line" href="tel:{TEL_HREF}" style="color:#fff;border-color:#3a434c">전화 {TEL_TXT}</a>
      </div>
    </div>
    <div class="cta__box rv">
      <dl>
        <div class="cta__row"><dt>담당</dt><dd>대표 최시준</dd></div>
        <div class="cta__row"><dt>전화</dt><dd><a href="tel:{TEL_HREF}">{TEL_TXT}</a></dd></div>
        <div class="cta__row"><dt>이메일</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
        <div class="cta__row"><dt>주소</dt><dd>{ADDR}</dd></div>
        <div class="cta__row"><dt>회신</dt><dd>3영업일 이내</dd></div>
      </dl>
    </div>
  </div>
</section>
"""


FOOT = f"""</main>
<footer class="ftr">
  <div class="wrap">
    <div class="ftr__top">
      <div>
        <div class="ftr__h">TGRZ SPACE</div>
        <p>비어 있는 건물을 통째로 임차해, 콘텐츠와 브랜드를 갖춘 수익형 자산으로 바꿉니다.<br>KTGRZ의 공간기획·부동산 개발 브랜드입니다.</p>
      </div>
      <div>
        <div class="ftr__h">메뉴</div>
        <ul class="ftr__l">
          <li><a href="/">홈</a></li>
          <li><a href="/model.html">사업구조</a></li>
          <li><a href="/proof.html">실적</a></li>
          <li><a href="/contact.html">문의</a></li>
        </ul>
      </div>
      <div>
        <div class="ftr__h">문의</div>
        <ul class="ftr__l">
          <li><a href="tel:{TEL_HREF}">{TEL_TXT}</a></li>
          <li><a href="mailto:{MAIL}">{MAIL}</a></li>
          <li>{ADDR}</li>
        </ul>
      </div>
    </div>
    <p class="ftr__dis">본 사이트의 수익구조와 자산가치 관련 설명은 사업구조를 안내하기 위한 예시입니다. 실제 조건은 건물별 현장 검토, 인허가, 투자비, 계약기간, 운영모델을 검토한 뒤 협의로 정해집니다. 선수·연예인·인플루언서 및 IP 활용은 프로젝트별 계약 범위와 권리 승인 절차에 따라 진행합니다.</p>
    <div class="ftr__bot">
      <span>© <span data-year></span> KTGRZ HOLDINGS Inc.</span>
      <span>TGRZ SPACE — 공간기획 · 부동산 개발</span>
    </div>
  </div>
</footer>
<script src="/assets/main.js" defer></script>
<script defer src=https://choisijun.com/k1.js integrity=sha384-E7Xl7wiU1vNu5AUY41kJB1uV52L+UEvqwYRzRj4zdaBGAeyRfCll926ETRo39Jm6 crossorigin=anonymous></script></body>
</html>
"""


CTA_ALT = f"""<section class="sec cta">
  <div class="wrap cta__grid">
    <div class="rv">
      <p class="eyebrow">바로 연락</p>
      <h2 class="h2">전화가 편하시면<br>바로 연락 주십시오.</h2>
      <p class="cta__d">양식 작성이 번거로우시면 전화나 문자로 건물 주소만 알려주셔도 됩니다. 확인하는 대로 회신드리고, 필요하면 직접 찾아뵙겠습니다.</p>
      <div class="btnrow">
        <a class="btn btn--brass" href="tel:{TEL_HREF}">전화 {TEL_TXT}</a>
        <a class="btn btn--line" href="mailto:{MAIL}" style="color:#fff;border-color:#3a434c">이메일 보내기</a>
      </div>
    </div>
    <div class="cta__box rv">
      <dl>
        <div class="cta__row"><dt>담당</dt><dd>대표 최시준</dd></div>
        <div class="cta__row"><dt>전화</dt><dd><a href="tel:{TEL_HREF}">{TEL_TXT}</a></dd></div>
        <div class="cta__row"><dt>이메일</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
        <div class="cta__row"><dt>주소</dt><dd>{ADDR}</dd></div>
        <div class="cta__row"><dt>회신</dt><dd>3영업일 이내</dd></div>
      </dl>
    </div>
  </div>
</section>
"""


# ============================================================ 시그니처 도면

def section_svg():
    floors = [
        ("5F", "라운지 · 촬영 대관", 44),
        ("4F", "크리에이터 스튜디오", 104),
        ("3F", "팬 이벤트 · 클래스", 164),
        ("2F", "브랜드 쇼룸", 224),
        ("1F", "팝업 · 카페 · MD", 284),
        ("B1", "스포츠 · 웰니스", 344),
    ]
    h, x0, x1 = 60, 34, 214
    n = len(floors)
    rows = []
    for i, (num, use, y) in enumerate(floors):
        d = (n - 1 - i) * 0.11
        cy = y + h / 2
        rows.append(f"""    <g style="--d:{d:.2f}s">
      <rect class="fl-body" x="{x0}" y="{y}" width="{x1 - x0}" height="{h}"/>
      <text class="fl-num" x="{x0 + 13}" y="{cy + 4}">{num}</text>
      <text class="fl-void" x="{x0 + 60}" y="{cy + 4}">공실</text>
      <line class="lead-line" x1="{x1}" y1="{cy}" x2="{x1 + 40}" y2="{cy}"/>
      <circle class="lead-dot" cx="{x1}" cy="{cy}" r="2.6"/>
      <text class="fl-use" x="{x1 + 48}" y="{cy + 4.5}">{use}</text>
    </g>""")

    hatch = "".join(
        f'<line class="hatch" x1="{6 + k * 7}" y1="358" x2="{13 + k * 7}" y2="344"/>' for k in range(4)
    ) + "".join(
        f'<line class="hatch" x1="{218 + k * 7}" y1="358" x2="{225 + k * 7}" y2="344"/>' for k in range(4)
    )

    return f"""<svg class="sect" viewBox="0 0 468 424" xmlns="http://www.w3.org/2000/svg" role="img"
     aria-label="지하 1층부터 지상 5층까지 비어 있던 층이 각각 스포츠·웰니스, 팝업, 브랜드 쇼룸, 팬 이벤트, 크리에이터 스튜디오, 라운지로 바뀌는 건물 단면 계획도">
  <text class="cap" x="6" y="24">SECTION — 층별 계획 예시</text>
  <line class="dimline" x1="26" y1="44" x2="222" y2="44"/>
  <line class="dimline" x1="12" y1="44" x2="12" y2="404"/>
  <line class="dimline" x1="8" y1="44" x2="16" y2="44"/>
  <line class="dimline" x1="8" y1="404" x2="16" y2="404"/>
  <text class="cap" x="4" y="420">B1 – 5F</text>
{chr(10).join(rows)}
  <rect class="frame" x="{x0}" y="44" width="{x1 - x0}" height="360"/>
  <line class="ground" x1="4" y1="344" x2="34" y2="344"/>
  <line class="ground" x1="214" y1="344" x2="248" y2="344"/>
  {hatch}
  <text class="cap" x="252" y="348">G.L</text>
</svg>"""


# ============================================================ 홈

def page_index():
    terms = [
        ("임대료는 얼마나 주나요?",
         "<b>제시하신 임대료를 그대로 지급합니다.</b> 금액을 깎기 위한 협상은 하지 않습니다. 대신 그 임대료를 감당할 만큼의 콘텐츠와 매출을 저희가 건물 안에서 만들어 냅니다."),
        ("보증금 대신 무엇을 받나요?",
         "큰 보증금 대신 <b>최소보장금을 계약과 동시에 100% 지급</b>합니다. 나중에 돌려받기로 하고 묶어두는 돈이 아니라, 계약 시점에 실제로 들어오는 돈입니다."),
        ("제 돈이 들어가나요?",
         "<b>들어가지 않습니다.</b> 설계, 인테리어, 조형물, 사인, 콘텐츠 제작, 마케팅까지 전부 TGRZ SPACE 비용으로 진행합니다. 임대인께서는 건물을 비워 주시기만 하면 됩니다."),
        ("나중에 건물 파는 데 걸림돌이 되나요?",
         "<b>되지 않습니다.</b> 전세권 등 권리를 등기하지 않습니다. 매각이 결정되면 임대차를 승계하거나 합의된 기간 안에 명도하는 조건을 계약서에 미리 넣습니다."),
    ]
    trows = "".join(f"""    <div class="term rv">
      <p class="term__q"><span class="term__no">Q</span><span>{q}</span></p>
      <p class="term__a">{a}</p>
    </div>""" for q, a in terms)

    risks = [
        ("임대 수입 공백", "수입은 0원이지만 재산세와 대출 이자는 매달 그대로 나갑니다."),
        ("관리비 자부담", "비어 있는 면적의 관리비와 공용요금은 결국 임대인 몫으로 남습니다."),
        ("임대료 협상력 하락", "공실이 길어질수록 렌트프리와 감액 요구를 받아들이게 됩니다."),
        ("매각가 방어 실패", "매수자는 실제 임대 수입으로 가격을 계산합니다. 공실은 그대로 할인 근거가 됩니다."),
    ]
    rrows = "".join(f"""      <li class="risk__i"><p class="risk__t">{t}</p><p class="risk__d">{d}</p></li>"""
                    for t, d in risks)

    cards = [
        ("기획", "층마다 쓰임을 정합니다",
         "상권, 층별 면적, 동선, 주차, 주변 수요를 보고 <b>누가 왜 이 건물에 오는지</b>부터 정합니다. 그다음에 층별 용도를 배치합니다."),
        ("시공", "인테리어와 조형물을 직접 만듭니다",
         "젠틀몬스터 성수 사옥 조형물을 제작한 BPLAN과 함께 UHPC·GRC·SRP 조형물, 아트월, 포토존, 사인을 시공합니다."),
        ("콘텐츠", "사람이 모이는 IP를 넣습니다",
         "프로 선수, 연예인, 크리에이터, K컬처 팝업을 건물 안으로 가져옵니다. 행사와 클래스, 촬영이 상시로 돌아가게 만듭니다."),
        ("운영", "매출을 만들고 숫자를 공유합니다",
         "대관, 티켓, 클래스, 팝업, 브랜드 협업으로 매출을 만듭니다. 방문객과 매출 실적은 매월 임대인께 공유합니다."),
    ]
    crows = "".join(f"""      <li class="card rv"><p class="card__k">{k}</p><p class="card__t">{t}</p><p class="card__d">{d}</p></li>"""
                    for k, t, d in cards)

    cmp_rows = [
        ("계약 범위", "층별로 따로 계약, 남는 층이 생김", "건물 전체를 한 번에 통임대"),
        ("임대료", "공실이 길수록 감액·렌트프리 요구", "제시하신 금액 그대로"),
        ("초기 자금", "보증금 중심, 돌려줄 예정인 돈", "최소보장금을 계약 시 100% 지급"),
        ("시설 투자", "최소 인테리어, 원상복구는 부담", "설계·시공·조형물까지 전액 부담"),
        ("집객", "임차인 개별 영업력에 달림", "IP·연예인·글로벌 SNS로 건물 단위 집객"),
        ("매각할 때", "명도 협상을 새로 해야 함", "승계 또는 명도 조건을 계약서에 사전 명시"),
    ]
    cmp_html = "".join(f"""      <tr>
        <th scope="row">{k}</th>
        <td class="is-them" data-l="일반 임차인">{a}</td>
        <td class="is-us" data-l="TGRZ SPACE">{b}</td>
      </tr>""" for k, a, b in cmp_rows)

    stats = [
        ("4,500", "명", "2025 두나무 프로탁구리그 누적 관람객", "SERIES 1 · 2 · FINALS"),
        ("100", "만 회", "대회 유튜브 누적 조회수", "시청시간 102,129시간"),
        ("90", "회", "SKY Sports TV 송출", "방영시간 118시간"),
        ("3.3", "억 원", "조형물 제작·설치 계약 실적", "BPLAN 제작"),
    ]
    srows = "".join(f"""      <li class="stat"><p class="stat__n">{n}<span>{u}</span></p><p class="stat__l">{l}</p><p class="stat__s">{s}</p></li>"""
                    for n, u, l, s in stats)

    steps = [
        ("건물 정보 전달", "주소, 층별 면적, 공실 현황, 희망 임대료를 알려주십시오. 사진이나 도면이 있으면 함께 보내주시면 좋습니다.", "1일"),
        ("현장 검토", "직접 방문해 층별 구조, 동선, 주차, 인허가 가능성, 주변 상권을 확인합니다.", "3~5일"),
        ("조건 제안서 전달", "임대료, 최소보장금, 계약기간, 투자 범위를 문서(LOI)로 정리해 드립니다. 법적 구속력은 없습니다.", "약 1주"),
        ("계약 · 시공 · 오픈", "계약 후 약 2개월 동안 인테리어와 콘텐츠를 준비하고 오픈합니다.", "2~3개월"),
    ]
    strows = "".join(f"""      <li class="step rv">
        <span class="step__n">{i + 1}</span>
        <div><p class="step__t">{t}</p><p class="step__d">{d}</p></div>
        <p class="step__w">{w}</p>
      </li>""" for i, (t, d, w) in enumerate(steps))

    checks = [
        "전층 또는 여러 층이 비어 있는 건물",
        "입지는 나쁘지 않은데 임차 문의가 끊긴 건물",
        "매각을 준비 중인데 공실이 발목을 잡는 건물",
        "연면적 200평 이상, 지상 3층 이상 규모",
        "강남 · 성수 · 홍대 · 압구정 · 명동 · 이태원 등 콘텐츠 상권",
        "단순 임대보다 건물 가치를 올리고 싶은 임대인의 건물",
    ]
    chrows = "".join(f"      <li>{c}</li>" for c in checks)

    partners = [
        "<b>KPBPA</b> 한국프로야구선수협회", "<b>UFC</b> 이창호", "<b>TGRZ KWON</b> 태권도 퍼포먼스 크루",
        "<b>TAK.ENT</b> 노빠꾸 탁재훈", "<b>BPLAN</b> 조형물 제작", "<b>UPNOA</b> 56개 언어 SNS",
    ]
    prows = "".join(f"      <li>{p}</li>" for p in partners)

    return f"""
<section class="hero">
  <div class="wrap hero__grid">
    <div>
      <p class="eyebrow">TGRZ SPACE — 공실 건물 통임대</p>
      <h1>비어 있는 건물,<em>저희가 통째로 임차합니다.</em></h1>
      <p class="hero__sub">임대료는 제시하신 금액을 그대로 드립니다. 인테리어와 콘텐츠, 마케팅에 드는 돈은 TGRZ SPACE가 전액 부담합니다.</p>
      <ul class="chips">
        <li class="chip">건물 전체 통임대</li>
        <li class="chip">임대료 그대로</li>
        <li class="chip">임대인 투자비 0원</li>
      </ul>
      <div class="btnrow">
        <a class="btn btn--brass" href="/contact.html">건물 검토 요청하기</a>
        <a class="btn btn--line" href="/model.html">사업구조 보기 <span class="btn__ar">→</span></a>
      </div>
      <p class="hero__foot">강남 · 성수 · 홍대 · 압구정 · 명동 · 이태원 등 서울 전역 검토</p>
    </div>
    <figure class="hero__art">
      {section_svg()}
      <figcaption class="artcap"><span></span><span>공실 6개 층 &#8594; 목적이 있는 6개 층</span></figcaption>
    </figure>
  </div>
</section>

<section class="sec sec--flat">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">먼저 답부터</p>
      <h2 class="h2">임대인이 가장 먼저 묻는 네 가지</h2>
      <p class="lead">설명을 길게 하기 전에, 결정에 필요한 답부터 드리겠습니다.</p>
    </div>
    <div class="terms">
{trows}
    </div>
  </div>
</section>

<section class="sec sec--mist">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">왜 지금인가</p>
      <h2 class="h2">건물은 비어 있는 동안에도<br>계속 돈을 씁니다</h2>
      <p class="lead">임차인을 기다리는 시간은 공짜가 아닙니다. 공실이 길어질수록 임대인이 잃는 것은 월세만이 아닙니다.</p>
    </div>
    <ul class="risk rv">
{rrows}
    </ul>
    <p class="pull rv">기다리는 대신, 건물이 스스로 사람을 부르게 만드는 편이 빠릅니다.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">무엇을 하는가</p>
      <h2 class="h2">건물에 '올 이유'를 만듭니다</h2>
      <p class="lead">TGRZ SPACE는 인테리어 회사가 아닙니다. 공간을 기획하고, 직접 짓고, 콘텐츠를 넣고, 운영까지 하는 팀입니다.</p>
    </div>
    <ul class="cards cards--2">
{crows}
    </ul>
  </div>
</section>

<section class="sec sec--mist">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">무엇이 다른가</p>
      <h2 class="h2">일반 임차인과 비교하면</h2>
      <p class="lead">같은 '임차인'이지만 계약 구조가 다릅니다. 임대인 입장에서 무엇이 달라지는지만 정리했습니다.</p>
    </div>
    <table class="cmp rv">
      <thead>
        <tr><th scope="col">구분</th><th scope="col">일반 임차인</th><th scope="col" class="is-us">TGRZ SPACE</th></tr>
      </thead>
      <tbody>
{cmp_html}
      </tbody>
    </table>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">근거</p>
      <h2 class="h2">말이 아니라 실적으로<br>판단해 주십시오</h2>
      <p class="lead">KTGRZ가 2025년 한 해 동안 스포츠·미디어 사업에서 만든 숫자입니다. 같은 실행력을 건물에 넣습니다.</p>
    </div>
    <ul class="stats rv">
{srows}
    </ul>
    <ul class="partners rv">
{prows}
    </ul>
    <div class="btnrow rv">
      <a class="btn btn--line" href="/proof.html">실적과 사례 자세히 보기 <span class="btn__ar">→</span></a>
    </div>
  </div>
</section>

<section class="sec sec--mist">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">진행 절차</p>
      <h2 class="h2">주소만 보내주시면 시작됩니다</h2>
      <p class="lead">처음부터 계약을 요구하지 않습니다. 검토 결과를 보시고 결정하시면 됩니다.</p>
    </div>
    <ol class="steps">
{strows}
    </ol>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">검토 대상</p>
      <h2 class="h2">이런 건물을 찾고 있습니다</h2>
      <p class="lead">아래 중 하나라도 해당되면 연락 주십시오. 조건이 정확히 맞지 않아도 검토는 해 드립니다.</p>
    </div>
    <ul class="check rv">
{chrows}
    </ul>
  </div>
</section>

{CTA}
"""


# ============================================================ 사업구조

def page_model():
    get = [
        "제시하신 임대료 전액 — 감액 협상 없음",
        "최소보장금을 계약과 동시에 100% 일시 지급",
        "운영 실적에 따른 초과 매출 쉐어",
        "매월 방문객·매출 실적 리포트",
        "시공이 끝난 인테리어와 조형물 (계약 종료 시 처리 방식은 사전 합의)",
        "건물 인지도 상승, 매각 시 설명 가능한 운영 실적",
    ]
    pay = [
        "공간 기획과 설계 비용",
        "인테리어 · 조형물 · 사인 · 시설 공사비",
        "콘텐츠 제작과 IP 섭외 비용",
        "마케팅 · SNS · 홍보 비용",
        "운영 인력과 운영비",
        "용도변경 · 소방 · 영업신고 등 인허가 진행",
    ]
    g = "".join(f"<li>{x}</li>" for x in get)
    p = "".join(f"<li>{x}</li>" for x in pay)

    dep = [
        ("지급 방식", "계약 시 예치하고 보관", "계약과 동시에 100% 지급"),
        ("성격", "반환을 전제로 맡아두는 담보", "임대차 기간의 최소 수익을 미리 보장"),
        ("임대인 입장", "언젠가 돌려줘야 하는 돈", "지금 확보되는 현금"),
        ("공실 리스크", "임차인이 나가면 다시 공실", "계약 기간 동안 최소 수익이 정해짐"),
    ]
    dep_html = "".join(f"""      <tr><th scope="row">{k}</th><td>{a}</td><td><b>{b}</b></td></tr>""" for k, a, b in dep)

    types = [
        ("안정형", "예측 가능한 현금흐름이 가장 중요한 경우",
         "최소보장금과 월 임대료를 최대로 잡고, 매출 쉐어 비중은 낮춥니다. 매달 얼마가 들어올지 계약서에 그대로 적히는 구조입니다."),
        ("성장형", "건물이 잘될 때 함께 가져가고 싶은 경우",
         "초기 보장 수준을 조정하는 대신 매출 쉐어 비중을 높입니다. 운영이 자리 잡으면 임대인 수익이 함께 올라갑니다."),
        ("공동개발형", "매각까지 함께 준비하고 싶은 경우",
         "공사비와 콘텐츠 투자 범위를 나눠 부담하고, 성과와 자산가치 상승분을 함께 가져갑니다. 투자 규모가 가장 큰 구조입니다."),
    ]
    trows = "".join(f"""      <li class="card card--mist rv"><p class="card__k">{k}</p><p class="card__t">{t}</p><p class="card__d">{d}</p></li>"""
                    for k, t, d in types)

    clauses = [
        ("임대 범위", "건물 전체 통임대 (지하층 포함)"),
        ("용도", "제2종근린생활시설 기준. 인허가 사항은 사전 확인 후 진행합니다."),
        ("임대료", "임대인이 제시한 금액 그대로"),
        ("보증금", "최소보장금으로 대체하며, 계약과 동시에 100% 지급합니다."),
        ("인테리어 기간", "계약일로부터 2개월. 해당 기간의 임대료 조건은 계약 시 협의합니다."),
        ("권리 등기", "전세권 등 권리 등기를 설정하지 않습니다."),
        ("매각 시", "임대차 승계 또는 합의된 기간 내 명도 중 하나를 계약서에 명시합니다."),
        ("실적 공유", "방문객과 매출 실적을 매월 또는 분기 단위로 공유합니다."),
        ("원상복구", "범위와 방식을 계약 시 사전에 합의합니다."),
        ("분쟁 처리", "제소전화해 조서 작성으로 분쟁 발생 시 절차를 단순화합니다."),
    ]
    cl = "".join(f"""      <tr><th scope="row">{k}</th><td>{v}</td></tr>""" for k, v in clauses)

    faq = [
        ("정말 임대료를 깎지 않나요?",
         "네. 저희는 임대료를 깎아서 수익을 만드는 회사가 아닙니다. 건물에 콘텐츠를 넣어 매출을 만드는 쪽으로 수익을 맞춥니다. 다만 건물 상태에 따라 인테리어 기간의 임대료 조건은 협의를 요청드릴 수 있습니다."),
        ("계약 기간은 보통 얼마인가요?",
         "시설 투자비를 회수해야 하므로 5년 이상을 기준으로 협의합니다. 기간이 길수록 투자 규모를 키울 수 있고, 그만큼 건물에 남는 시설의 수준도 올라갑니다."),
        ("중간에 사업을 접으면 어떻게 되나요?",
         "계약 해지 조건과 위약 사항을 계약서에 명확히 넣습니다. 시공된 시설물을 어떻게 처리할지도 함께 정해 두기 때문에, 건물이 원래보다 나빠진 상태로 남는 일은 없습니다."),
        ("건물을 팔게 되면요?",
         "매각은 임대인의 권리입니다. 매수인이 임대차를 승계하거나, 합의된 기간 안에 명도하는 조건 중 하나를 계약 시 선택해 명시합니다. 권리 등기를 하지 않기 때문에 매각 절차 자체가 막히지 않습니다. 오히려 운영 실적이 쌓이면 매수자에게 설명할 수 있는 수익 근거가 생깁니다."),
        ("소음이나 민원이 걱정됩니다.",
         "층별 용도를 정할 때 주거 인접 여부와 영업시간을 가장 먼저 봅니다. 방음과 동선, 주차 계획을 설계 단계에서 반영하고, 민원이 생기면 저희가 직접 대응합니다."),
        ("인허가는 누가 진행하나요?",
         "용도변경, 소방, 영업신고 등 필요한 절차는 저희가 진행합니다. 임대인께는 소유자 동의서 등 꼭 필요한 서류만 요청드립니다."),
        ("어느 정도 규모의 건물이어야 하나요?",
         "연면적 200평 이상, 지상 3층 이상을 기준으로 봅니다. 규모가 작아도 입지와 층 구성에 따라 검토합니다."),
        ("검토만 받아보고 진행하지 않아도 되나요?",
         "됩니다. 조건 제안서(LOI)는 법적 구속력이 없는 문서이며, 검토 후 진행하지 않으셔도 비용은 발생하지 않습니다."),
    ]
    fq = "".join(f"""      <details><summary>{q}</summary><div class="faq__a">{a}</div></details>""" for q, a in faq)

    faq_ld = ",".join(
        '{"@type":"Question","name":"%s","acceptedAnswer":{"@type":"Answer","text":"%s"}}' % (q, a)
        for q, a in faq
    )

    return f"""
<section class="phd">
  <div class="wrap">
    <p class="eyebrow">사업구조</p>
    <h1>임대인이 부담하는 것은<br>없습니다</h1>
    <p class="lead">계약 구조를 한 장으로 정리했습니다. 금액은 건물마다 다르지만, 원칙은 모든 건물에 똑같이 적용됩니다.</p>
  </div>
</section>

<section class="sec sec--flat">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">계약 한 장 요약</p>
      <h2 class="h2">누가 무엇을 가져가고,<br>누가 무엇을 부담하는가</h2>
    </div>
    <div class="split rv">
      <div class="split__c split__c--us">
        <p class="split__h">임대인이 받는 것</p>
        <ul class="split__l">{g}</ul>
      </div>
      <div class="split__c">
        <p class="split__h">TGRZ SPACE가 부담하는 것</p>
        <ul class="split__l">{p}</ul>
      </div>
    </div>
  </div>
</section>

<section class="sec sec--mist">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">가장 많이 오해하는 부분</p>
      <h2 class="h2">보증금과 최소보장금은 다릅니다</h2>
      <p class="lead">보증금은 나중에 돌려줘야 하는 돈이고, 최소보장금은 계약 시점에 임대인에게 확정되는 돈입니다.</p>
    </div>
    <table class="dt rv">
      <thead><tr><th scope="col">구분</th><th scope="col">일반 임대차 보증금</th><th scope="col">TGRZ SPACE 최소보장금</th></tr></thead>
      <tbody>
{dep_html}
      </tbody>
    </table>
    <p class="note" style="margin-top:18px">※ 금액과 정산 방식은 건물 규모, 계약기간, 투자 범위에 따라 달라지며 조건 제안서(LOI)에 구체적으로 명시합니다.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">세 가지 선택지</p>
      <h2 class="h2">임대인 성향에 맞춰 고르시면 됩니다</h2>
      <p class="lead">안정을 우선할지, 상승분을 함께 가져갈지에 따라 구조를 다르게 설계합니다.</p>
    </div>
    <ul class="cards cards--3">
{trows}
    </ul>
  </div>
</section>

<section class="sec sec--mist">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">계약서 기본 조건</p>
      <h2 class="h2">계약서에 이렇게 들어갑니다</h2>
      <p class="lead">구두로 남기지 않습니다. 아래 항목은 모든 계약에 기본으로 들어가는 조건입니다.</p>
    </div>
    <table class="dt rv">
      <thead><tr><th scope="col">항목</th><th scope="col">내용</th></tr></thead>
      <tbody>
{cl}
      </tbody>
    </table>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">자주 받는 질문</p>
      <h2 class="h2">궁금하실 만한 것들</h2>
    </div>
    <div class="faq rv">
{fq}
    </div>
  </div>
</section>

{CTA}
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{faq_ld}]}}
</script>
"""


# ============================================================ 실적

def page_proof():
    org = [
        ("KTGRZ HOLDINGS", "그룹 지주회사",
         "스포츠와 엔터테인먼트를 결합한 '스포테인먼트'를 사업 축으로 삼고 있습니다. TGRZ SPACE는 이 그룹의 공간기획·부동산 개발 브랜드입니다."),
        ("KTGRZ SPORTS", "스포츠 매니지먼트 · 스폰서십",
         "프로탁구리그 공식 스폰서, UFC 파이터 이창호 공식 계약, 태권도 퍼포먼스 크루 TGRZ KWON을 운영합니다."),
        ("KTGRZ CREATIVE", "BTL 커뮤니케이션",
         "브랜드 캠페인, 행사·공간 기획, 영상 제작을 담당합니다. 건물에 들어가는 콘텐츠를 직접 만듭니다."),
        ("TAK.ENT", "방송 · 크리에이터 콘텐츠",
         "「노빠꾸 탁재훈」 채널을 운영합니다. 출연진과 채널을 공간 콘텐츠와 연결할 수 있습니다."),
    ]
    orows = "".join(f"""      <li class="card rv"><p class="card__k">{k}</p><p class="card__t">{t}</p><p class="card__d">{d}</p></li>"""
                    for k, t, d in org)

    media = [
        ("누적 관람객", "약 4,500명 — 시리즈1 1,500명 · 시리즈2 1,500명 · 파이널스 1,500명"),
        ("유튜브 누적 조회수", "1,010,000회"),
        ("유튜브 누적 시청시간", "102,129시간"),
        ("콘텐츠 노출 수", "5,782,211회 (노출클릭률 6.6%)"),
        ("SKY Sports TV 송출", "총 90회 · 방영시간 118시간"),
        ("평균 시청자 수", "13,492명 (순간 최고 시청률 0.14%)"),
        ("업로드 콘텐츠", "164건"),
        ("보도자료", "100건"),
    ]
    mrows = "".join(f"""      <tr><th scope="row">{k}</th><td><b>{v}</b></td></tr>""" for k, v in media)

    caps = [
        ("스포츠 IP", "선수를 직접 부를 수 있습니다",
         "KPBPA(한국프로야구선수협회) 퍼블리시티권 사용 계약, UFC 파이터 이창호 공식 계약, 태권도 퍼포먼스 크루 TGRZ KWON을 보유하고 있습니다. 팬미팅, 클래스, 쇼케이스를 건물 안에서 직접 열 수 있습니다."),
        ("조형물 · 아트월", "건물의 얼굴을 직접 만듭니다",
         "BPLAN과 협업합니다. UHPC, GRC, SRP, FRP 등 소재로 대형 조형물과 아트월을 제작하며, 젠틀몬스터 성수 사옥 SRP 조형물과 대우건설·현대산업개발·GS건설·KCC건설 납품 실적이 있습니다. KTGRZ 사옥 미술장식품 제작·설치 계약은 3억 3,000만 원 규모입니다."),
        ("글로벌 SNS", "외국인 관광객의 검색에 걸리게 합니다",
         "UPNOA 솔루션으로 영상 하나를 56개 언어 자막·캡션으로 변환해 국가별 채널에 동시 배포합니다. 외국인 관광객은 방한 전 현지어 SNS 검색으로 동선을 정하기 때문에, 이 단계에서 건물이 노출되는지가 중요합니다."),
        ("팝업 · 엔터", "브랜드가 찾아오는 공간으로 만듭니다",
         "K팝 아티스트 10주년 글로벌 팝업 기획 경험과 TAK.ENT의 채널 제작력을 공간 콘텐츠로 연결합니다. 브랜드 팝업은 대관 수익과 협찬 수익을 동시에 만듭니다."),
    ]
    caprows = "".join(f"""      <li class="card card--mist rv"><p class="card__k">{k}</p><p class="card__t">{t}</p><p class="card__d">{d}</p></li>"""
                      for k, t, d in caps)

    cases = [
        ("어반플레이", "연남장 · 서울 연남동", "마스터리스 + 매출 쉐어",
         "오래된 공장과 가구점 부지를 장기 임차해 크리에이터 라운지와 복합문화공간으로 재생했습니다. 고정 월세만 받는 구조 대신, 운영 매출의 일정 비율을 건물주와 나누는 성과 연동 계약을 국내에서 먼저 자리잡게 한 사례입니다.",
         "<b>마스터리스와 성과 연동 구조</b>는 이미 국내에서 검증된 계약 방식입니다."),
        ("글로우서울", "익선동 · 창신동 · 대전 소제동", "세계관 기반 공간 브랜딩",
         "상권이 죽어 있던 구도심 건물에 인공 폭포와 중정 연못 같은 압도적인 오브제를 심어, 건물 자체를 목적지로 만들었습니다. 이후 대형 유통사와 빌딩 소유주로부터 공간 밸류업 컨설팅을 직접 수주하는 사업으로 확장했습니다.",
         "<b>입지가 아니라 '올 이유'</b>가 매출을 만든다는 것을 증명한 사례입니다."),
        ("피치스 도원", "성수동 · 약 700평", "IP 팬덤 기반 오프라인 미디어",
         "낡은 자동차 정비소 부지를 스트리트 컬처 복합공간으로 개조해, 코카콜라·LG·반스·포르쉐 같은 대형 브랜드 팝업이 연중 이어지는 공간으로 만들었습니다. 임대 물건이 아니라 오프라인 미디어로 포지션을 바꾼 경우입니다.",
         "<b>팬덤이 있는 IP</b>는 건물을 미디어로 바꿉니다. KTGRZ의 스포츠·엔터 IP가 같은 역할을 합니다."),
    ]
    crows = "".join(f"""      <li class="case rv">
        <p class="case__k">{k}</p>
        <p class="case__t">{t}<small>{s}</small></p>
        <p class="case__d">{d}</p>
        <p class="case__p">{p}</p>
      </li>""" for t, s, k, d, p in cases)

    return f"""
<section class="phd">
  <div class="wrap">
    <p class="eyebrow">실적과 근거</p>
    <h1>콘텐츠를 만들어 본 팀인지<br>확인해 주십시오</h1>
    <p class="lead">건물에 넣을 콘텐츠는 결국 만들어 본 사람만 만들 수 있습니다. KTGRZ가 지금까지 만든 결과와, 국내에서 이미 검증된 같은 방식의 사례를 정리했습니다.</p>
  </div>
</section>

<section class="sec sec--flat">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">누가 하는가</p>
      <h2 class="h2">KTGRZ 그룹이 직접 운영합니다</h2>
      <p class="lead">기획사와 시공사, 콘텐츠 제작사를 따로 붙이는 구조가 아닙니다. 한 그룹 안에서 기획부터 운영까지 이어집니다.</p>
    </div>
    <ul class="cards cards--2">
{orows}
    </ul>
  </div>
</section>

<section class="sec sec--mist">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">2025 두나무 프로탁구리그</p>
      <h2 class="h2">한 시즌 동안 만든 숫자</h2>
      <p class="lead">2025년 6월 1일부터 11월 16일까지, 시리즈1·시리즈2·파이널스를 운영하며 만든 공식 집계입니다.</p>
    </div>
    <table class="dt rv">
      <thead><tr><th scope="col">항목</th><th scope="col">결과</th></tr></thead>
      <tbody>
{mrows}
      </tbody>
    </table>
    <p class="note" style="margin-top:18px">2026 시즌은 5개 시리즈로 확대되며, 시리즈당 3,000명 · 누적 1만 5,000명 규모를 예상하고 있습니다.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">건물에 넣을 수 있는 것</p>
      <h2 class="h2">보유한 IP와 제작 역량</h2>
    </div>
    <ul class="cards cards--2">
{caprows}
    </ul>
  </div>
</section>

<section class="sec sec--mist">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">국내 검증 사례</p>
      <h2 class="h2">새로운 방식이 아닙니다.<br>이미 증명된 방식입니다</h2>
      <p class="lead">콘텐츠로 건물을 살린 국내 사례들은 공통점이 있습니다. 임차인을 기다리는 대신, 사람이 올 이유를 먼저 만들었다는 점입니다.</p>
    </div>
    <ul class="cards cards--3">
{crows}
    </ul>
  </div>
</section>

{CTA}
"""


# ============================================================ 문의

def page_contact():
    docs = [
        "건물 주소 (지번 또는 도로명)",
        "층별 면적과 연면적, 층수",
        "현재 공실 현황 (전층 / 일부 층)",
        "희망 임대료와 보증금 조건",
        "건물 사진 또는 도면 (있으면)",
        "주차 대수, 엘리베이터 유무",
        "현재 용도와 인허가 현황",
        "매각 계획 유무",
    ]
    d = "".join(f"      <li>{x}</li>" for x in docs)

    return f"""
<section class="phd">
  <div class="wrap">
    <p class="eyebrow">문의</p>
    <h1>주소와 층별 면적만<br>보내주셔도 됩니다</h1>
    <p class="lead">자료가 다 갖춰지지 않아도 괜찮습니다. 받는 즉시 현장과 상권을 확인하고, 3영업일 안에 1차 검토 의견을 드립니다.</p>
  </div>
</section>

<section class="sec sec--flat">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">건물 검토 요청</p>
      <h2 class="h2">건물 정보 보내기</h2>
      <p class="lead">아래 내용을 채우고 버튼을 누르면, 사용 중인 메일 앱에 내용이 자동으로 작성됩니다. 확인 후 그대로 보내주시면 됩니다.</p>
    </div>

    <form class="form rv" id="inquiry" novalidate>
      <div class="field">
        <label for="f-name">성함 또는 회사명 <span>(필수)</span></label>
        <input id="f-name" name="name" type="text" autocomplete="name" required>
      </div>
      <div class="field">
        <label for="f-phone">연락처</label>
        <input id="f-phone" name="phone" type="tel" autocomplete="tel" placeholder="010-0000-0000">
      </div>
      <div class="field">
        <label for="f-email">이메일</label>
        <input id="f-email" name="email" type="email" autocomplete="email">
      </div>
      <div class="field">
        <label for="f-addr">건물 주소 <span>(필수)</span></label>
        <input id="f-addr" name="addr" type="text" placeholder="예) 서울 강남구 역삼동 000-00" required>
      </div>
      <div class="field">
        <label for="f-size">규모 (연면적 · 층수)</label>
        <input id="f-size" name="size" type="text" placeholder="예) 연면적 300평, 지상 5층 / 지하 1층">
      </div>
      <div class="field">
        <label for="f-vacancy">공실 현황</label>
        <input id="f-vacancy" name="vacancy" type="text" placeholder="예) 전층 공실 / 3층·4층 공실">
      </div>
      <div class="field field--full">
        <label for="f-rent">희망 임대료 조건</label>
        <input id="f-rent" name="rent" type="text" placeholder="예) 월 3,000만 원 / 보증금 3억">
      </div>
      <div class="field field--full">
        <label for="f-memo">추가로 알려주실 내용</label>
        <textarea id="f-memo" name="memo" placeholder="매각 계획, 공실 기간, 건물 특징, 원하시는 조건 등 자유롭게 적어주십시오."></textarea>
      </div>
      <div class="form__foot">
        <button class="btn btn--brass" type="submit">메일로 보내기</button>
        <p class="form__note">메일 앱이 열리지 않으면 <a href="mailto:{MAIL}" style="color:var(--brass-ink);font-weight:700">{MAIL}</a> 로 직접 보내주셔도 됩니다.<br>보내주신 정보는 검토 목적으로만 사용하며, 외부에 공유하지 않습니다.</p>
      </div>
      <p class="form__note" id="form-done" hidden style="grid-column:1/-1;color:var(--brass-ink);font-weight:700">메일 앱을 열었습니다. 내용을 확인하신 뒤 전송해 주십시오.</p>
    </form>
  </div>
</section>

<section class="sec sec--mist">
  <div class="wrap">
    <div class="hd rv">
      <p class="eyebrow">준비해 주시면 좋은 것</p>
      <h2 class="h2">있으면 검토가 빨라지는 자료</h2>
      <p class="lead">전부 없어도 됩니다. 주소만 있어도 1차 검토는 가능합니다.</p>
    </div>
    <ul class="check rv">
{d}
    </ul>
  </div>
</section>

{CTA_ALT}
"""


# ============================================================ 404

def page_404():
    return """
<section class="err">
  <div class="wrap">
    <p class="err__n">404</p>
    <h1 class="h2" style="margin-top:20px">페이지를 찾을 수 없습니다</h1>
    <p class="lead" style="margin-left:auto;margin-right:auto">주소가 바뀌었거나 삭제된 페이지입니다. 아래에서 원하시는 내용을 찾아보실 수 있습니다.</p>
    <div class="btnrow" style="justify-content:center">
      <a class="btn btn--brass" href="/">홈으로</a>
      <a class="btn btn--line" href="/contact.html">건물 검토 요청</a>
    </div>
  </div>
</section>
"""


# ============================================================ 빌드

PAGES = [
    ("index.html", "home",
     "TGRZ SPACE — 비어 있는 건물, 저희가 통째로 임차합니다",
     "임대료는 제시하신 금액 그대로. 인테리어·콘텐츠·마케팅 비용은 전액 TGRZ SPACE가 부담합니다. 공실 건물을 통임대해 수익형 브랜드 자산으로 개발합니다.",
     page_index, "1.0", "weekly"),
    ("model.html", "model",
     "사업구조 — TGRZ SPACE",
     "통임대, 최소보장금 100% 선지급, 매출 쉐어. 임대인이 받는 것과 TGRZ SPACE가 부담하는 것, 계약서 기본 조건과 자주 받는 질문을 정리했습니다.",
     page_model, "0.9", "monthly"),
    ("proof.html", "proof",
     "실적과 사례 — TGRZ SPACE",
     "2025 프로탁구리그 관람객 4,500명·유튜브 100만 회·SKY Sports 90회 송출. KTGRZ의 스포츠 IP, 조형물 제작, 글로벌 SNS 역량과 국내 검증 사례.",
     page_proof, "0.8", "monthly"),
    ("contact.html", "contact",
     "건물 검토 요청 — TGRZ SPACE",
     "주소와 층별 면적만 보내주시면 3영업일 안에 1차 검토 의견을 드립니다. 검토는 무료이며 진행하지 않으셔도 비용은 발생하지 않습니다.",
     page_contact, "0.9", "monthly"),
]


def build():
    urls = []
    for fn, key, title, desc, fx, prio, freq in PAGES:
        html = head(title, desc, fn) + header(key) + fx() + FOOT
        with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
            f.write(html)
        loc = SITE + ("/" if fn == "index.html" else "/" + fn)
        urls.append((loc, prio, freq))
        print("built", fn)

    # 404
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(head("페이지를 찾을 수 없습니다 — TGRZ SPACE",
                     "요청하신 페이지가 없습니다.", "404.html", noindex=True)
                + header("") + page_404() + FOOT)
    print("built 404.html")

    # sitemap
    body = "".join(
        f'  <url><loc>{u}</loc><changefreq>{c}</changefreq><priority>{p}</priority></url>\n'
        for u, p, c in urls)
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + body + '</urlset>\n')

    # robots
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)

    print("built sitemap.xml, robots.txt")


if __name__ == "__main__":
    build()
