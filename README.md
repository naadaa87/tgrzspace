# TGRZ SPACE 웹사이트

KTGRZ의 공간기획·부동산 개발 브랜드 **TGRZ SPACE**의 임대인 대상 웹사이트입니다.
빌드 과정이 없는 순수 정적 사이트(HTML/CSS/JS)라서, GitHub에 올리고 Cloudflare Pages에 연결하면 그대로 배포됩니다.

---

## 1. 사이트 구성

임대인이 궁금해하는 순서대로 4개 페이지로 정리했습니다.

| 파일 | 페이지 | 이 페이지가 답하는 것 |
|---|---|---|
| `index.html` | 홈 | 무엇을 제안하는가 (통임대 · 임대료 그대로 · 투자비 0원) |
| `model.html` | 사업구조 | 돈은 어떻게 되는가 (최소보장금, 3가지 구조, 계약 조건, FAQ) |
| `proof.html` | 실적 | 믿을 만한가 (KTGRZ 실적, IP, 제작 역량, 국내 검증 사례) |
| `contact.html` | 문의 | 어떻게 시작하는가 (건물 정보 전송 양식) |
| `404.html` | 오류 | 잘못된 주소 안내 |

```
/
├─ index.html   model.html   proof.html   contact.html   404.html
├─ assets/
│  ├─ styles.css     디자인 시스템 전체
│  ├─ main.js        모바일 메뉴, 스크롤 효과, 문의 폼
│  ├─ favicon.svg    파비콘
│  └─ og.png         카톡·SNS 공유 이미지 (1200×630)
├─ _headers          보안·캐시 헤더
├─ _redirects        이전 주소 → 새 주소 연결
├─ robots.txt        검색엔진 설정
├─ sitemap.xml       사이트맵
├─ build.py          (선택) 페이지 재생성 스크립트
└─ README.md
```

> `build.py`는 내용을 고칠 때 쓰는 도구일 뿐, 배포에는 필요 없습니다. 부담되면 지우셔도 사이트는 그대로 작동합니다.

---

## 2. GitHub에 올리기

### 방법 A — 웹에서 드래그 (명령어 없이)

1. [github.com](https://github.com) 로그인 → 오른쪽 위 **＋** → **New repository**
2. Repository name에 `tgrzspace` 입력 → **Public** 또는 **Private** 선택 → **Create repository**
3. 다음 화면에서 **uploading an existing file** 링크 클릭
4. 이 폴더 **안의 내용물 전체**를 드래그해서 올립니다
   - ⚠️ 폴더째로 올리면 `index.html`이 한 단계 안쪽으로 들어가서 사이트가 안 열립니다. **폴더를 열고 안에 있는 것들을** 올려주세요.
5. 아래 **Commit changes** 클릭

### 방법 B — 명령어

```bash
cd tgrzspace-site
git init
git add .
git commit -m "TGRZ SPACE 웹사이트"
git branch -M main
git remote add origin https://github.com/사용자명/tgrzspace.git
git push -u origin main
```

---

## 3. Cloudflare Pages에 연결하기

1. [Cloudflare 대시보드](https://dash.cloudflare.com) → 왼쪽 메뉴 **Workers & Pages**
2. **Create application** → **Pages** 탭 → **Connect to Git**
3. GitHub 계정 인증 → **Install & Authorize** → 방금 만든 저장소 선택 → **Begin setup**
4. **Set up builds and deployments** 에서 아래대로 설정합니다.

   | 항목 | 값 |
   |---|---|
   | Project name | `tgrzspace` (원하는 이름) |
   | Production branch | `main` |
   | Framework preset | **None** |
   | Build command | **비워둠** |
   | Build output directory | `/` |
   | Root directory | 건드리지 않음 |

   > 빌드가 필요 없는 사이트입니다. Build command에 무언가를 넣으면 오히려 실패합니다.

5. **Save and Deploy** → 1분 내로 `프로젝트명.pages.dev` 주소가 생깁니다.

이후로는 **GitHub에 파일을 수정해서 올리기만 하면 사이트가 자동으로 갱신됩니다.**

---

## 4. 도메인(tgrzspace.com) 연결하기

### 이미 Direct Upload로 만든 프로젝트가 있는 경우 — 순서가 중요합니다

Cloudflare는 직접 업로드로 만든 프로젝트에 나중에 Git을 붙이는 것을 지원하지 않습니다.
**새 프로젝트를 만들고 도메인만 옮기는** 것이 확실합니다.

1. 위 3번대로 Git 연동 **새 프로젝트**를 먼저 만들어 `pages.dev` 주소로 잘 열리는지 확인합니다.
2. **기존 프로젝트** → **Custom domains** → `tgrzspace.com` 옆 **Remove** (여기서 먼저 떼어내야 합니다)
3. **새 프로젝트** → **Custom domains** → **Set up a custom domain** → `tgrzspace.com` 입력 → **Activate domain**
4. `www.tgrzspace.com`도 같은 방법으로 추가한 뒤, **Rules → Redirect Rules**에서 www를 루트로 보내는 규칙을 하나 만들어 주소를 하나로 통일합니다.
5. 잘 열리는 것을 확인하고 나면 **기존 프로젝트 → Settings → Delete project**로 정리합니다.

### 처음 연결하는 경우

**새 프로젝트 → Custom domains → Set up a custom domain →** 도메인 입력 → **Activate domain**. 끝입니다.

### 주의사항 세 가지

- **DNS에 CNAME을 직접 만들지 마세요.** 반드시 Custom domains 절차를 거쳐야 합니다. 수동으로 만들면 522 오류가 납니다.
- **SSL 인증서는 자동 발급**되며 보통 5~15분, 길면 몇 시간 걸립니다. 바로 안 열려도 조금 기다려 주세요.
- 도메인을 다른 주소로 바꾸실 경우 `build.py` 맨 위의 `SITE = "https://tgrzspace.com"` 한 줄만 고치고 `python3 build.py`를 실행하면 canonical, OG, 사이트맵, robots.txt가 전부 새 주소로 바뀝니다.

---

## 5. 내용 수정하기

### 간단한 수정

`.html` 파일을 직접 열어 글자를 고쳐도 됩니다. GitHub 웹에서 파일을 열고 연필 아이콘을 눌러 수정한 뒤 **Commit changes**를 누르면 곧바로 반영됩니다.

### 여러 페이지에 걸친 수정

연락처, 주소, 공통 문구처럼 모든 페이지에 들어가는 항목은 `build.py` 위쪽에 모여 있습니다.

```python
SITE  = "https://tgrzspace.com"
TEL_TXT = "010-2384-9580"
MAIL  = "spaceblank0100@gmail.com"
ADDR  = "서울특별시 강남구 선릉로121길 29"
```

수정 후 터미널에서 `python3 build.py`를 실행하면 5개 HTML 파일이 다시 만들어집니다.

### 문의 메일 주소 변경

`assets/main.js` 안의 `var TO = 'spaceblank0100@gmail.com';` 부분을 바꾸면 됩니다.

---

## 6. 디자인 기준

임대인이 한눈에 이해하도록 **밝은 배경 + 브라스 포인트 컬러**로 잡았습니다.

| 용도 | 색상 |
|---|---|
| 기본 배경 | `#ffffff` |
| 섹션 교차 배경 | `#f2f3f1` (연한 무채색) |
| 본문 | `#0f1317` / `#4c545e` |
| 포인트 (브라스) | `#c6963f` · 글자용 `#8a6011` |
| 공실 위험 강조 | `#bf3f2a` (한 곳에만 사용) |

- 서체: 본문 **Pretendard**, 숫자·라벨 **IBM Plex Mono**
- 시그니처 요소: 히어로의 **건물 단면도** — 공실 6개 층이 각각 용도를 갖는 층으로 바뀌는 도면
- 자바스크립트가 막혀도 본문이 전부 보이도록 만들었고, 모션을 끄는 설정(`prefers-reduced-motion`)도 반영했습니다.

---

## 7. 공개 전 확인할 것

- [ ] 사업자 정보(상호·사업자등록번호)를 푸터에 넣을지 결정
- [ ] 선수·연예인·IP 이미지나 이름을 추가로 노출할 경우 권리 승인 범위 확인
- [ ] 문의 메일 주소가 실제로 확인 가능한 계정인지 확인
- [ ] `assets/og.png`가 카톡 공유 시 잘 뜨는지 확인 (카카오 [디버거](https://developers.kakao.com/tool/clear/og)에서 캐시 초기화)
