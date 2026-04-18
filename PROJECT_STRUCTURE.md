# 프로젝트 구조 | Project Structure

## 📁 폴더 및 파일 구성

```
Hagendoborn-Neutrosophy-Paradigm/
│
├── 📄 README.md
│   └─ 프로젝트 소개, 핵심 개념, 사용 방법 설명
│
├── 📄 LICENSE
│   └─ Creative Commons Attribution 4.0 라이선스
│
├── 📄 .gitignore
│   └─ Git에서 추적하지 않을 파일 목록
│
├── 📄 GITHUB_SETUP_GUIDE.md
│   └─ GitHub 저장소 생성 및 업로드 완전 가이드
│
├── 📄 QUICK_START.md
│   └─ 5분 안에 업로드하는 빠른 시작 가이드
│
├── 📄 PROJECT_STRUCTURE.md
│   └─ 본 파일 (프로젝트 구조 설명)
│
├── 🔧 push-to-github.ps1
│   └─ PowerShell 자동화 스크립트 (선택사항)
│
├── 📄 CONTRIBUTING.md
│   └─ 기여 방법 및 협업 가이드
│
├── 📄 20260418_Hagedorn-Neutrosophy Paradigm.html
│   └─ 영-한 합본 선언문 (HTML 버전)
│
└── 📘 20260406_하게도른-뉴트로소피_패러다임_v2_클로드.docx
    └─ 원본 선언문 (Word 문서)
```

---

## 📝 각 파일의 역할 | File Descriptions

### 1. **README.md** ⭐ (가장 중요!)
- **목적**: 프로젝트 개요 및 소개
- **내용**:
  - 프로젝트 제목 및 설명
  - 핵심 메시지
  - 주요 개념 설명
  - 대상 독자
  - 사용 방법

**GitHub에서 가장 먼저 보이는 파일입니다. 철저히 작성하세요!**

---

### 2. **LICENSE**
- **목적**: 저작권 및 사용 권리 규정
- **선택**: Creative Commons Attribution 4.0 (CC BY 4.0)
- **의미**:
  - 누구나 자유롭게 공유, 수정, 배포 가능
  - 저작자(수달대표) 표시 필수

---

### 3. **.gitignore**
- **목적**: Git이 추적하지 않을 파일 지정
- **포함 내용**:
  - OS 파일 (Thumbs.db, .DS_Store 등)
  - IDE 파일 (.vscode, .idea 등)
  - 백업 파일 (~$ 접두사 docx 파일)
  - 임시 파일 (.tmp, .bak 등)
  - 로그 파일

**이 파일이 있으면 불필요한 파일이 GitHub에 올라가지 않습니다.**

---

### 4. **GITHUB_SETUP_GUIDE.md**
- **목적**: 단계별 상세 설명서
- **대상**: 처음 GitHub을 사용하는 사람
- **포함**:
  - 사전 준비 (Git 설치, GitHub 계정)
  - GitHub 저장소 생성 방법
  - 로컬 설정 (폴더 구성, Git 초기화)
  - 업로드 절차 (이후 업데이트)
  - 트러블슈팅

**어려움을 겪을 때 이 문서를 참고하세요!**

---

### 5. **QUICK_START.md**
- **목적**: 빠른 시작 가이드
- **소요 시간**: 약 5분
- **대상**: 빠르게 진행하고 싶은 사람
- **포함**: 5단계 최소 필수 명령어

**시간이 없으면 이 파일만 보세요!**

---

### 6. **push-to-github.ps1**
- **목적**: PowerShell 자동화 스크립트
- **기능**:
  - 메뉴 기반 인터페이스
  - Git 저장소 초기화
  - 파일 자동 업로드
  - 상태 확인
  - 커밋 이력 조회

**사용법**:
```powershell
# 1단계: 스크립트에서 GitHub 정보 수정
# - $githubUsername = "당신의사용자명"
# - $repositoryUrl = "저장소URL"

# 2단계: PowerShell에서 실행
.\push-to-github.ps1

# 또는 제한된 스크립트 실행 정책이 있다면:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

### 7. **20260406_하게도른-뉴트로소피_패러다임_v2_클로드.docx**
- **목적**: 원본 선언문
- **형식**: Microsoft Word (.docx)
- **역할**: 프로젝트의 핵심 콘텐츠
- **관리**: GitHub에 포함 (바이너리 파일)

---

## 🎯 GitHub 저장소에 포함될 파일들

저장소에 올라갈 파일:

```
✅ README.md                                  (필수!)
✅ LICENSE                                    (필수!)
✅ .gitignore                                 (필수!)
✅ GITHUB_SETUP_GUIDE.md                      (권장)
✅ QUICK_START.md                             (권장)
✅ PROJECT_STRUCTURE.md                       (권장)
✅ CONTRIBUTING.md                            (권장)
✅ push-to-github.ps1                         (선택)
✅ 20260418_Hagedorn-Neutrosophy Paradigm.html (필수!)
✅ 20260406_하게도른-뉴트로소피_패러다임_v2_클로드.docx  (필수!)

❌ .git/                                      (자동 생성)
❌ __pycache__/, .vscode/ 등 (자동 제외 - .gitignore)
```

---

## 📊 GitHub 저장소 구조 (온라인)

```
GitHub Repository
├── 📄 README.md (GitHub에서 자동 표시)
├── 📄 LICENSE
├── 📄 .gitignore
├── 📄 GITHUB_SETUP_GUIDE.md
├── 📄 QUICK_START.md
├── 📄 PROJECT_STRUCTURE.md
├── 🔧 push-to-github.ps1
└── 📘 20260406_하게도른-뉴트로소피_패러다임_v2_클로드.docx

+ Issues 탭 (피드백 수집)
+ Discussions 탭 (토론)
+ Releases 탭 (버전 관리)
```

---

## 🚀 워크플로우 | Workflow

### 초기 설정 (처음 한 번)

```
1. GitHub 저장소 생성
   ↓
2. 로컬 폴더 생성
   ↓
3. Git 초기화 (git init)
   ↓
4. 원격 저장소 연결 (git remote add origin)
   ↓
5. 파일 스테이징 (git add .)
   ↓
6. 첫 커밋 (git commit -m "Initial commit")
   ↓
7. GitHub 푸시 (git push -u origin main)
```

### 이후 업데이트

```
1. 파일 수정
   ↓
2. 변경 확인 (git status)
   ↓
3. 파일 스테이징 (git add .)
   ↓
4. 커밋 (git commit -m "의미있는 메시지")
   ↓
5. 푸시 (git push)
```

---

## 📋 설정 체크리스트 | Checklist

### 파일 준비

- [ ] README.md 생성됨
- [ ] LICENSE 생성됨
- [ ] .gitignore 생성됨
- [ ] GITHUB_SETUP_GUIDE.md 생성됨
- [ ] QUICK_START.md 생성됨
- [ ] 원본 docx 파일 준비됨

### GitHub 준비

- [ ] GitHub 계정 생성/로그인
- [ ] GitHub 저장소 생성
- [ ] 저장소 URL 확인

### 로컬 준비

- [ ] Git 설치 확인 (`git --version`)
- [ ] 프로젝트 폴더 생성
- [ ] 모든 파일을 프로젝트 폴더로 복사

### 업로드

- [ ] `git init` 실행
- [ ] `git remote add origin` 실행
- [ ] `git add .` 실행
- [ ] `git commit -m "..."` 실행
- [ ] `git push -u origin main` 실행

### 확인

- [ ] GitHub에서 저장소 확인
- [ ] 모든 파일이 올라갔는지 확인
- [ ] README.md가 정상 표시되는지 확인
- [ ] docx 파일이 다운로드 가능한지 확인

---

## 🎨 GitHub 저장소 꾸미기 (선택사항)

### Topics 추가 (GitHub 저장소 오른쪽 상단)

추천 Topics:
- `manifesto` (선언문)
- `philosophy` (철학)
- `science` (과학)
- `hagendoborn`
- `neutrosophy`
- `paradigm-shift` (패러다임 변화)
- `korean` (한국어)

### Description 추가

```
(과학)시가 기반 귀납의 종말 - 추론을 넘어서 직접실현
```

### About 섹션 설정

- Description: 위와 동일
- Website: (블로그나 개인 웹사이트 있으면)
- Topics: 위의 Topics 선택

---

## 💡 팁 & 트릭 | Tips & Tricks

### Badge 추가 (README.md 상단에)

```markdown
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)]()
```

### Releases 만들기

주요 버전마다 Release 생성:
```
v1.0 - 초판
v1.1 - 개정판
v2.0 - 제2판
```

### GitHub Pages 활성화 (선택사항)

Settings → Pages에서 README.md를 웹사이트로 자동 변환

---

## 🔗 참고 링크 | References

- [GitHub 가이드](https://guides.github.com/)
- [Git 공식 사이트](https://git-scm.com/)
- [Creative Commons](https://creativecommons.org/licenses/by/4.0/)
- [GitHub CLI](https://cli.github.com/)

---

## 📞 문의 사항 | Questions?

이메일: kym072806@gmail.com

---

**작성**: 2026년 4월 18일  
**버전**: 1.0  
**상태**: 준비 완료 ✅

