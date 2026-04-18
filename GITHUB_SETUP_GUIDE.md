# GitHub 업로드 완전 가이드 | Complete GitHub Upload Guide

**하게도른-뉴트로소피 패러다임** 프로젝트를 GitHub에 업로드하는 단계별 가이드입니다.

---

## 📋 사전 준비 | Prerequisites

### 1단계: Git 설치 확인
```powershell
git --version
```

**결과**: `git version 2.xx.x` 같은 버전 정보가 나타나면 설치됨

### 2단계: Git 설정 (처음 한 번만)
```powershell
git config --global user.name "수달대표"
git config --global user.email "kym072806@gmail.com"
```

### 3단계: GitHub 계정 확인
- GitHub 로그인: https://github.com/login
- 새 계정 생성: https://github.com/signup (필요시)

---

## 🚀 GitHub 저장소 생성 | Create Repository

### 방법 A: GitHub 웹사이트에서 생성 (추천)

#### 1️⃣ GitHub 접속
```
https://github.com/new
```

#### 2️⃣ 저장소 정보 입력

| 항목 | 입력값 |
|------|---------|
| **Repository name** | `Hagendoborn-Neutrosophy-Paradigm` |
| **Description** | `(과학)시가 기반 귀납의 종말 - 추론을 넘어서 직접실현` |
| **Public/Private** | ✅ **Public** (공개) |
| **Initialize with README** | ❌ 체크 해제 (이미 만들었음) |
| **Add .gitignore** | ❌ 체크 해제 (이미 만들었음) |
| **Choose a license** | ❌ 체크 해제 (이미 만들었음) |

#### 3️⃣ "Create repository" 클릭

**완료!** 이제 다음과 같은 주소를 받게 됩니다:
```
https://github.com/[당신의username]/Hagendoborn-Neutrosophy-Paradigm
```

---

## 💾 로컬 폴더 설정 | Local Setup

### 1단계: 프로젝트 폴더 생성

```powershell
# 문서 폴더로 이동 (또는 원하는 위치)
cd "Z:\99_Develop\00_philosophy"

# 새 폴더 생성
mkdir "Hagendoborn-Neutrosophy-Paradigm"

# 폴더로 이동
cd "Hagendoborn-Neutrosophy-Paradigm"
```

### 2단계: 파일 복사

생성한 다음 파일들을 프로젝트 폴더에 복사:

```
├── README.md                                          ✅
├── LICENSE                                            ✅
├── .gitignore                                         ✅
├── CONTRIBUTING.md                                     ✅
├── 20260418_Hagedorn-Neutrosophy Paradigm.html        ✅
└── 20260406_하게도른-뉴트로소피_패러다임_v2_클로드.docx  (원본 파일)
```

**복사 명령어**:
```powershell
# 이미 생성된 파일들이 있다면:
# Copy-Item "원본경로\README.md" -Destination "."
# Copy-Item "원본경로\LICENSE" -Destination "."
# Copy-Item "원본경로\.gitignore" -Destination "."
```

### 3단계: Git 저장소 초기화

```powershell
# 현재 폴더가 Hagendoborn-Neutrosophy-Paradigm인지 확인
pwd

# Git 저장소 초기화
git init

# 초기 브랜치를 'main'으로 설정
git branch -M main

# 결과 확인 (완료!)
git status
```

**예상 출력**:
```
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        LICENSE
        README.md
        .gitignore
        CONTRIBUTING.md
        20260418_Hagedorn-Neutrosophy Paradigm.html
        20260406_하게도른-뉴트로소피_패러다임_v2_클로드.docx

nothing added to commit but untracked files present (tracked)
```

---

## 📤 GitHub에 업로드 | Upload to GitHub

### 방법 1: HTTPS 방식 (간단함, 추천)

#### 1️⃣ 원격 저장소 연결

GitHub에서 받은 저장소 URL을 사용합니다:

```powershell
git remote add origin https://github.com/[당신의username]/Hagendoborn-Neutrosophy-Paradigm.git
```

**예시**:
```powershell
git remote add origin https://github.com/sudal/Hagendoborn-Neutrosophy-Paradigm.git
```

#### 2️⃣ 파일 스테이징 (모든 파일 준비)

```powershell
git add .
```

#### 3️⃣ 커밋 (변경 사항 저장)

```powershell
git commit -m "Initial commit: 하게도른-뉴트로소피 패러다임 프로젝트 시작"
```

#### 4️⃣ GitHub에 푸시 (업로드)

```powershell
git push -u origin main
```

**첫 푸시 시 로그인 요청**:
- 창이 뜨면 GitHub 계정으로 로그인
- 또는 personal access token 입력

#### ✅ 완료!

GitHub에서 확인:
```
https://github.com/[당신의username]/Hagendoborn-Neutrosophy-Paradigm
```

---

### 방법 2: SSH 방식 (보안성 높음)

SSH 키가 설정되어 있다면:

```powershell
# 원격 저장소 연결 (SSH)
git remote add origin git@github.com:[username]/Hagendoborn-Neutrosophy-Paradigm.git

# 파일 스테이징
git add .

# 커밋
git commit -m "Initial commit: 하게도른-뉴트로소피 패러다임 프로젝트 시작"

# 푸시
git push -u origin main
```

---

## 🎯 이후 작업 | Subsequent Updates

### 파일 수정 후 업로드

```powershell
# 1. 수정된 파일 확인
git status

# 2. 변경 사항 스테이징
git add .

# 또는 특정 파일만:
git add "수정된_파일.md"

# 3. 커밋 (의미있는 메시지 작성)
git commit -m "문서 업데이트: 핵심 개념 설명 추가"

# 4. 푸시
git push
```

### 자주 사용하는 명령어

```powershell
# 현재 상태 확인
git status

# 커밋 역사 확인
git log

# 특정 파일 변경 사항 확인
git diff

# 마지막 커밋 수정 (아직 푸시 안 했을 때)
git commit --amend

# 원격 저장소 확인
git remote -v
```

---

## ⚠️ 트러블슈팅 | Troubleshooting

### 문제 1: "fatal: not a git repository"
```powershell
# 현재 디렉토리가 Git 저장소인지 확인
git status

# 아니면 처음부터 다시:
git init
```

### 문제 2: 권한 오류 ("Permission denied")
```powershell
# GitHub 로그인 다시 시도
git push

# 또는 SSH 키 설정 필요
```

### 문제 3: ".gitignore가 작동하지 않음"
```powershell
# 캐시 클리어 후 다시 추가
git rm -r --cached .
git add .
git commit -m "Remove cached files"
git push
```

### 문제 4: 실수로 푸시한 경우
```powershell
# 마지막 커밋 취소 (로컬만)
git reset --soft HEAD~1

# 마지막 커밋 취소 (원격도)
git reset --hard HEAD~1
git push --force
```

---

## 📚 추가 자료 | Resources

- **GitHub 공식 가이드**: https://guides.github.com/
- **Git 명령어 치트시트**: https://git-scm.com/cheatsheet
- **GitHub 데스크톱 (GUI)**: https://desktop.github.com/

---

## ✅ 체크리스트 | Checklist

업로드 전 확인 사항:

- [ ] Git 설치 확인 (`git --version`)
- [ ] GitHub 계정 생성 및 로그인
- [ ] GitHub에 새 저장소 생성
- [ ] README.md, LICENSE, .gitignore 준비
- [ ] 원본 선언문 파일 복사
- [ ] 로컬 폴더에서 `git init` 실행
- [ ] `git remote add origin` 실행
- [ ] `git add .` 실행
- [ ] `git commit -m "..."` 실행
- [ ] `git push -u origin main` 실행
- [ ] GitHub에서 저장소 확인

---

## 🎉 완성!

이제 당신의 **"하게도른-뉴트로소피 패러다임"** 프로젝트가 GitHub에 공개되었습니다!

다음 단계:
1. ⭐ 저장소에 스타 추가 (여유가 있으면)
2. 🔗 친구, 동료와 링크 공유
3. 📝 Issues를 통한 토론 시작
4. 🚀 지속적인 개선 및 업데이트

---

**문의**: kym072806@gmail.com  
**작성**: 2026년 4월 18일
