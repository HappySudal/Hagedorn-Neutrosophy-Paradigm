# 빠른 시작 가이드 | Quick Start Guide

**5분 안에 GitHub에 업로드하기** ⚡

---

## 📋 준비물 | What You Need

- ✅ Git 설치 ([다운로드](https://git-scm.com/download/win))
- ✅ GitHub 계정 ([가입](https://github.com/signup))
- ✅ 선언문 파일 (docx)
- ✅ README.md, LICENSE, .gitignore

---

## 🚀 5단계 빠른 설정 | 5-Step Setup

### ▶️ 1단계: GitHub 저장소 생성 (1분)

```
https://github.com/new
```

입력:
- **Repository name**: `Hagendoborn-Neutrosophy-Paradigm`
- **Description**: `(과학)시가 기반 귀납의 종말 - 추론을 넘어서 직접실현`
- **Public** 선택
- **Create repository** 클릭

---

### ▶️ 2단계: 로컬 폴더 준비 (1분)

PowerShell 열기:

```powershell
cd "Z:\99_Develop\00_philosophy"
mkdir "Hagendoborn-Neutrosophy-Paradigm"
cd "Hagendoborn-Neutrosophy-Paradigm"
```

필요한 파일들을 폴더에 복사:
- `README.md`
- `LICENSE`
- `.gitignore`
- `CONTRIBUTING.md`
- `20260418_Hagedorn-Neutrosophy Paradigm.html`
- `20260406_하게도른-뉴트로소피_패러다임_v2_클로드.docx`

---

### ▶️ 3단계: Git 초기화 (1분)

PowerShell에서:

```powershell
git init
git branch -M main
```

---

### ▶️ 4단계: GitHub 연결 (1분)

GitHub 저장소 주소 확인 후:

```powershell
# 아래의 [YOUR_URL]을 GitHub에서 받은 주소로 바꾸세요
git remote add origin [YOUR_URL]

# 예시:
# git remote add origin https://github.com/sudal/Hagendoborn-Neutrosophy-Paradigm.git
```

---

### ▶️ 5단계: 업로드! (1분)

```powershell
# 모든 파일 준비
git add .

# 첫 커밋
git commit -m "Initial commit: 하게도른-뉴트로소피 패러다임 프로젝트 시작"

# GitHub에 푸시
git push -u origin main
```

로그인 창이 뜨면 GitHub 계정으로 로그인합니다.

---

## ✅ 완료!

GitHub에서 확인:
```
https://github.com/[username]/Hagendoborn-Neutrosophy-Paradigm
```

---

## 🔄 이후 업데이트하기 | Update Later

파일 수정 후:

```powershell
git add .
git commit -m "설명: 무엇을 바꿨는지"
git push
```

---

## 💡 팁 | Tips

**명령어가 길면 PowerShell 프로필에 저장하기:**

```powershell
# 프로필 열기
notepad $PROFILE

# 다음 추가:
Set-Alias -Name ggit -Value "C:\path\to\your\project"
```

**GitHub CLI 사용 (선택사항):**

```powershell
# 설치
choco install gh  # 또는 수동 다운로드

# 인증
gh auth login

# 저장소 생성
gh repo create Hagendoborn-Neutrosophy-Paradigm --public
```

---

## ❓ 문제 해결 | Troubleshooting

| 문제 | 해결방법 |
|------|--------|
| **"fatal: not a git repository"** | `git init` 다시 실행 |
| **"Permission denied"** | GitHub 로그인 다시 시도 |
| **".gitignore가 작동 안 함"** | `git rm -r --cached .` 후 `git add .` |
| **실수로 푸시했을 때** | `git push --force` (주의!) |

---

## 📚 더 알아보기 | Learn More

- [GITHUB_SETUP_GUIDE.md](GITHUB_SETUP_GUIDE.md) - 완전한 가이드
- [GitHub 공식 문서](https://docs.github.com/)
- [Git 공식 사이트](https://git-scm.com/)

---

## 🎯 다음 단계 | Next Steps

1. ⭐ GitHub에서 저장소에 스타 추가
2. 🔗 친구와 링크 공유
3. 📝 Issues 탭에서 피드백 수집
4. 🚀 지속적인 업데이트

---

**준비 완료!** 🎉

이제 세계와 당신의 선언문을 공유할 수 있습니다.

*"추론을 넘어서 직접실현으로"*
