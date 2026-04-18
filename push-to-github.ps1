# ==============================================================
# GitHub 푸시 자동화 스크립트
# Hagendoborn-Neutrosophy Paradigm Project
# ==============================================================

# 설정 | Configuration
$projectName = "Hagendoborn-Neutrosophy-Paradigm"
$projectPath = "Z:\99_Develop\00_philosophy\$projectName"
$githubUsername = ""  # 수정 필요: 당신의 GitHub 사용자명
$repositoryUrl = ""   # 수정 필요: GitHub 저장소 URL

# ==============================================================
# 함수 정의 | Function Definitions
# ==============================================================

function Show-Header {
    Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "  GitHub 업로드 자동화 스크립트" -ForegroundColor Green
    Write-Host "  Hagendoborn-Neutrosophy Paradigm Project" -ForegroundColor Green
    Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
}

function Show-Menu {
    Write-Host "`n┌─ 메뉴 | Menu ─────────────────────────────────────────────┐" -ForegroundColor Yellow
    Write-Host "│" -ForegroundColor Yellow
    Write-Host "│  1) 초기 설정 | Initial Setup" -ForegroundColor White
    Write-Host "│     - Git 저장소 초기화 및 GitHub 연결" -ForegroundColor Gray
    Write-Host "│" -ForegroundColor Yellow
    Write-Host "│  2) 파일 업로드 | Push Files" -ForegroundColor White
    Write-Host "│     - 현재 변경 사항을 GitHub에 업로드" -ForegroundColor Gray
    Write-Host "│" -ForegroundColor Yellow
    Write-Host "│  3) 상태 확인 | Check Status" -ForegroundColor White
    Write-Host "│     - Git 저장소 상태 확인" -ForegroundColor Gray
    Write-Host "│" -ForegroundColor Yellow
    Write-Host "│  4) 커밋 이력 | View History" -ForegroundColor White
    Write-Host "│     - 최근 커밋 10개 표시" -ForegroundColor Gray
    Write-Host "│" -ForegroundColor Yellow
    Write-Host "│  5) 종료 | Exit" -ForegroundColor White
    Write-Host "│" -ForegroundColor Yellow
    Write-Host "└────────────────────────────────────────────────────────────┘" -ForegroundColor Yellow
}

function Check-Prerequisites {
    Write-Host "`n✓ 사전 조건 확인 중... | Checking prerequisites..." -ForegroundColor Cyan

    # Git 설치 확인
    try {
        $gitVersion = git --version
        Write-Host "  ✅ Git 설치됨: $gitVersion" -ForegroundColor Green
    } catch {
        Write-Host "  ❌ Git이 설치되지 않았습니다. 다음 링크에서 설치하세요:" -ForegroundColor Red
        Write-Host "     https://git-scm.com/download/win" -ForegroundColor Yellow
        return $false
    }

    # 폴더 존재 여부 확인
    if (-Not (Test-Path $projectPath)) {
        Write-Host "  ❌ 프로젝트 폴더를 찾을 수 없습니다: $projectPath" -ForegroundColor Red
        return $false
    }
    Write-Host "  ✅ 프로젝트 폴더 확인: $projectPath" -ForegroundColor Green

    # GitHub 정보 입력 확인
    if ([string]::IsNullOrWhiteSpace($githubUsername) -or [string]::IsNullOrWhiteSpace($repositoryUrl)) {
        Write-Host "  ⚠️  GitHub 정보가 설정되지 않았습니다." -ForegroundColor Yellow
        Write-Host "     이 스크립트의 상단에서 다음을 설정하세요:" -ForegroundColor Yellow
        Write-Host "     - `$githubUsername" -ForegroundColor Yellow
        Write-Host "     - `$repositoryUrl" -ForegroundColor Yellow
        return $false
    }

    Write-Host "  ✅ 모든 사전 조건 충족" -ForegroundColor Green
    return $true
}

function Initialize-Repository {
    Write-Host "`n📦 Git 저장소 초기화 중... | Initializing repository..." -ForegroundColor Cyan

    # 프로젝트 폴더로 이동
    Set-Location $projectPath
    Write-Host "  → 폴더 이동: $projectPath" -ForegroundColor Gray

    # Git 초기화 확인
    if (Test-Path ".git") {
        Write-Host "  ℹ️  이미 Git 저장소입니다. 초기화를 건너뜁니다." -ForegroundColor Cyan
    } else {
        Write-Host "  → Git 저장소 초기화..." -ForegroundColor Gray
        git init
        git branch -M main
        Write-Host "  ✅ Git 저장소 초기화 완료" -ForegroundColor Green
    }

    # 원격 저장소 확인
    $remoteExists = git config --get remote.origin.url
    if ([string]::IsNullOrWhiteSpace($remoteExists)) {
        Write-Host "  → 원격 저장소 연결 중..." -ForegroundColor Gray
        git remote add origin $repositoryUrl
        Write-Host "  ✅ 원격 저장소 연결 완료" -ForegroundColor Green
    } else {
        Write-Host "  ℹ️  이미 원격 저장소가 연결되어 있습니다." -ForegroundColor Cyan
        Write-Host "     URL: $remoteExists" -ForegroundColor Gray
    }

    Write-Host "`n✅ 초기 설정 완료!" -ForegroundColor Green
}

function Push-ToGithub {
    Write-Host "`n📤 GitHub에 파일 업로드 중... | Pushing to GitHub..." -ForegroundColor Cyan

    Set-Location $projectPath

    # 변경 사항 확인
    Write-Host "  → 변경 사항 확인 중..." -ForegroundColor Gray
    $status = git status --porcelain

    if ([string]::IsNullOrWhiteSpace($status)) {
        Write-Host "  ℹ️  변경할 파일이 없습니다." -ForegroundColor Yellow
        return
    }

    Write-Host "  → 변경 사항:" -ForegroundColor Gray
    $status | ForEach-Object { Write-Host "     $_" -ForegroundColor Gray }

    # 커밋 메시지 입력
    Write-Host "`n📝 커밋 메시지를 입력하세요 | Enter commit message:" -ForegroundColor Yellow
    $commitMessage = Read-Host "메시지"

    if ([string]::IsNullOrWhiteSpace($commitMessage)) {
        $commitMessage = "Update: 자동화 스크립트로 파일 업로드"
    }

    # 모든 파일 스테이징
    Write-Host "  → 파일 스테이징..." -ForegroundColor Gray
    git add .

    # 커밋
    Write-Host "  → 커밋 중... ($commitMessage)" -ForegroundColor Gray
    git commit -m $commitMessage

    if ($LASTEXITCODE -ne 0) {
        Write-Host "  ❌ 커밋 실패" -ForegroundColor Red
        return
    }

    # 푸시
    Write-Host "  → GitHub에 푸시 중..." -ForegroundColor Gray
    git push -u origin main

    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✅ 업로드 완료!" -ForegroundColor Green
        Write-Host "     GitHub URL: https://github.com/$githubUsername/$projectName" -ForegroundColor Cyan
    } else {
        Write-Host "  ❌ 업로드 실패" -ForegroundColor Red
        Write-Host "     GitHub 계정 정보를 확인하세요." -ForegroundColor Yellow
    }
}

function Show-Status {
    Write-Host "`n📊 Git 상태 | Repository Status" -ForegroundColor Cyan

    Set-Location $projectPath

    Write-Host "`n현재 브랜치:" -ForegroundColor Yellow
    git branch -a

    Write-Host "`n파일 상태:" -ForegroundColor Yellow
    git status

    Write-Host "`n원격 저장소:" -ForegroundColor Yellow
    git remote -v
}

function Show-History {
    Write-Host "`n📜 커밋 이력 | Commit History (최근 10개)" -ForegroundColor Cyan

    Set-Location $projectPath

    git log --oneline -10 --graph --decorate --all
}

# ==============================================================
# 메인 루프 | Main Loop
# ==============================================================

function Main {
    Show-Header

    # 사전 조건 확인
    if (-Not (Check-Prerequisites)) {
        Write-Host "`n❌ 사전 조건을 충족하지 못했습니다." -ForegroundColor Red
        exit 1
    }

    # 메뉴 루프
    while ($true) {
        Show-Menu
        Write-Host "`n선택 | Choose an option (1-5): " -ForegroundColor Yellow -NoNewline
        $choice = Read-Host

        switch ($choice) {
            "1" {
                Initialize-Repository
            }
            "2" {
                Push-ToGithub
            }
            "3" {
                Show-Status
            }
            "4" {
                Show-History
            }
            "5" {
                Write-Host "`n👋 종료합니다 | Goodbye!" -ForegroundColor Green
                exit 0
            }
            default {
                Write-Host "❌ 잘못된 선택입니다. 1-5 사이의 숫자를 입력하세요." -ForegroundColor Red
            }
        }

        Write-Host "`n계속 진행 (엔터 키 누르기)..." -ForegroundColor Gray
        Read-Host
    }
}

# ==============================================================
# 스크립트 시작 | Script Start
# ==============================================================

# 관리자 권한 확인
$isAdmin = ([System.Security.Principal.WindowsPrincipal] [System.Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([System.Security.Principal.WindowsBuiltInRole] "Administrator")

if (-Not $isAdmin) {
    Write-Host "⚠️  경고: 관리자 권한이 없습니다." -ForegroundColor Yellow
    Write-Host "   일부 기능이 제한될 수 있습니다." -ForegroundColor Yellow
}

# 메인 함수 실행
try {
    Main
} catch {
    Write-Host "`n❌ 오류가 발생했습니다:" -ForegroundColor Red
    Write-Host "   $_" -ForegroundColor Red
    exit 1
}
