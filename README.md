![아우토 모델리스타 한글 타이틀 화면](docs/images/00-title.png)

# XBOX-Auto-Modellista-Kr

**아우토 모델리스타(auto modellista) Xbox판 한글 패치 v0.95**

메뉴·차고·튜닝·메일·각종 안내문과 Xbox Live 화면의 한글화 및 글꼴·크기·정렬 수정 사항을 모은 배포판입니다. Windows용 EXE 하나로 원본 XISO를 검증하고 별도의 한글 XISO를 만듭니다.

**[v0.95 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/tag/v0.95)** · [EXE 바로 받기](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/download/v0.95/XBOX-Auto-Modellista-Kr-Patcher-v0.95.exe) · [검수 기록](docs/VALIDATION.md)

## 적용 방법

1. 릴리스에서 `XBOX-Auto-Modellista-Kr-Patcher-v0.95.exe`를 받습니다. Python이나 별도 패치 프로그램 설치는 필요 없습니다.
2. 패처를 실행하고 **원본 XISO → 찾아보기**에서 아래 대상 원본을 선택합니다.
3. **저장 위치**에서 새 파일 이름을 지정합니다. 저장 드라이브에 약 2 GB의 여유 공간이 필요합니다.
4. **한글 패치 적용**을 누릅니다. 원본 검사 → 패치 적용 → 완성 파일 검사 순서로 진행됩니다.
5. 완료 메시지가 나오면 새 `Auto-Modellista-Kr-v0.95.xiso.iso`를 사용합니다.

패처는 Windows 10/11 x64용입니다. 원본을 덮어쓰지 않으며 기존 출력 파일이 있으면 중단합니다. 원본이나 완성 파일의 해시가 다르면 성공으로 처리하지 않습니다. 파일 이름을 바꾸어도 지원하지 않는 다른 덤프에는 적용할 수 없습니다.

![Windows 한글 패처](docs/images/patcher.png)

## 대상 원본

| 항목 | 값 |
| --- | --- |
| 게임 | Auto Modellista, Xbox |
| 판본 | USA, Japan / En, Ja, Fr, De, Es, It |
| 형식 | XISO (`.xiso.iso`) |
| 기준 파일 이름 | `Auto Modellista (USA, Japan) (En,Ja,Fr,De,Es,It).xiso.iso` |
| 원본 크기 | **1,615,659,008 바이트** |
| 한글 XISO 크기 | **1,618,542,592 바이트** |

원본 게임 이미지는 직접 준비해야 합니다. 이 저장소와 릴리스에는 원본·완성 게임 ISO가 포함되지 않습니다.

## SHA-256

대상 원본 XISO:

```text
3643799a4218f6739c3c2223481036c8c496f2de49f2554efe37b37880ff299e
```

완성 한글 XISO:

```text
dd38cf131af1ab5f0c0e6e0294d503e0695a2d36839af157896d1a25ddb261c3
```

배포 EXE — `XBOX-Auto-Modellista-Kr-Patcher-v0.95.exe` / **20,804,857 바이트**:

```text
350432d9d338e37ede283b30b38faf811e7cdcb9cf1448a5a9a4fe5f9844fb9f
```

내장 델타 패치 — `translation.xdelta` / **9,081,192 바이트**:

```text
9d3c8b8d7baf744260dfc234096ad1d17cd7dcf130f357ab1b15be64e2e318d9
```

ZIP과 EXE의 체크섬은 릴리스의 `SHA256SUMS.txt`에서도 확인할 수 있습니다. Windows PowerShell에서는 `Get-FileHash -Algorithm SHA256 -LiteralPath '파일 경로'`로 비교합니다.

## v0.95 반영 내용

- 메인 메뉴, 차고 생활, 차량 튜닝·꾸미기, 메일, 옵션, 리플레이 및 안내문 한글화.
- 메일 목록·본문의 글꼴과 크기, 줄바꿈 및 읽은 뒤 목록 표기가 흐트러지는 문제 수정.
- 레이스·클럽 목록, 만들기 화면, 코스 선택의 잘림·잔여 글자·띄어쓰기·정렬 수정.
- 경기 결과의 순위 제목과 랩 표기 크기·위치 조정.
- 일시정지, 친구, 플레이어, 온라인 상태, 음성, 로그아웃 화면의 글꼴과 가독성 조정.
- 팝업 본문·예/아니오·확인/뒤로/나가기 및 하단 설명의 번역과 정렬 정리.
- 원본 및 결과 SHA-256 검증을 포함한 독립 실행형 Windows 패처 제공.

차량명·사용자 이름·상표 등 일부 고유명사와 게임 내 영문 그래픽은 원문으로 남아 있습니다. Xbox Live 화면의 번역은 온라인 서비스 연결을 보장하지 않습니다.

## 스크린샷

아래는 **v0.95 XISO의 실제 xemu 실행 캡처**입니다. 창 테두리와 검은 여백만 잘랐습니다.

| 메인 메뉴 | 차고 생활 |
| --- | --- |
| ![메인 메뉴](docs/images/01-main-menu.png) | ![차고 생활](docs/images/02-garage.png) |
| 차량 튜닝 | 튜닝 안내 |
| ![차량 튜닝](docs/images/03-tuning.png) | ![튜닝 안내](docs/images/04-tuning-guide.png) |
| 메일 목록 | 메일 본문 |
| ![메일 목록](docs/images/05-mail-list.png) | ![메일 본문](docs/images/06-mail-body.png) |

## 검수 범위

완성 EXE로 전체 원본 ISO를 실제 패치하고 결과 크기·SHA-256 및 원본 보존을 별도로 확인했습니다. 파일 보호와 오류 처리 자동 검증 8개도 통과했습니다. v0.95를 xemu 0.8.135에서 새로 부팅해 저장 데이터 로드와 메뉴 이동을 확인했습니다.

514개 디스크 파일 및 XBE·AFS 구조에 대한 데이터 검수도 수행했습니다. **Xbox 실기 테스트는 수행하지 않았으며**, 모든 모드의 장시간 실행이나 모든 환경의 동작을 검증한 것은 아닙니다. 구체적인 결과와 한계는 [검수 기록](docs/VALIDATION.md)에 적었습니다.

## 패처 소스 빌드

이 저장소는 패처 소스와 배포용 델타 데이터를 제공합니다. 원본 게임 파일이나 게임 전체 재빌드 도구는 포함하지 않습니다.

Python 3.13 x64와 PowerShell에서:

```powershell
python -m pip install -r requirements-build.txt
python -m unittest discover -s tests -v
.\scripts\build.ps1
```

결과는 `dist/XBOX-Auto-Modellista-Kr-Patcher-v0.95.exe`에 생성됩니다. 빌드 환경에 따라 재빌드 EXE의 해시는 달라질 수 있으며, 패치가 생성하는 XISO의 해시는 위 값과 같아야 합니다.

## 제작 및 라이선스

한글 패치 배포: **GiKakNo / OldManCraveGuitars-bit**

원작: CAPCOM 및 각 권리자. 비공식 팬 번역 패치입니다. 패처 소스와 빌드 스크립트는 [MIT](LICENSE)로 배포합니다. 게임 데이터와 제3자 구성요소에는 각 권리자의 조건이 적용됩니다.

Xdelta 3.2.1, Python, Tcl/Tk, PyInstaller, NeoDunggeunmo, Noto Sans KR, Jua의 고지와 라이선스는 [licenses](licenses/THIRD-PARTY-NOTICES.txt)에 포함되어 있습니다.
