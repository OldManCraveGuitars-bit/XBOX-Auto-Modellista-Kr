![아우토 모델리스타 한글 타이틀 화면 — v0.96 참고 캡처](docs/images/00-title.png)

# XBOX-Auto-Modellista-Kr

**아우토 모델리스타(auto modellista) Xbox판 한글 패치 v0.97**

메뉴·차고·튜닝·메일·안내문·Xbox Live 화면을 한글화한 Windows용 EXE 패처입니다.

**[v0.97 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/tag/v0.97)** · [EXE 바로 받기](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/download/v0.97/XBOX-Auto-Modellista-Kr-Patcher-v0.97.exe) · [검수 기록](docs/VALIDATION.md) · [이전 v0.965](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/tag/v0.965)

## v0.97 수정

- **재도전 설명**: 위쪽 문장 끝에 들어간 불필요한 `(`를 제거했습니다. 아래 `(이번 주행 기록은 사라집니다.)`는 유지합니다.
- **워밍업의 레이스 / 랩**: 같은 Noto Sans KR Medium 서체·18 크기로 통일하고, 각각의 칸에서 보이는 글자의 가로·세로 중심을 맞췄습니다.
- **VJ 재생 / 소스 테두리**: 원본의 검은 테두리가 존재함을 확인했습니다. 원래 테두리의 모양·색·폭을 보존하며, 안쪽 색면과 겹칠 여지를 줄이도록 테두리의 깊이 층만 분리했습니다. 새 테두리 그림을 덧붙이지 않았습니다.

v0.965 대비 **509개 디스크 파일은 동일**합니다. 변경은 워밍업 모델 3개, VJ 모델 묶음의 기존 테두리 정점 20개, 설명 문장 끝 두 바이트와 이에 따른 XBE 섹션 체크섬으로 제한했습니다. 별도 폰트 파일과 다른 메뉴·그림은 보존했습니다.

![레이스·랩의 크기와 중앙 정렬 수정 전후](docs/images/v097-warmup.png)

![원본 테두리 모양을 보존하고 깊이만 분리한 VJ 패널](docs/images/v097-vj-frames.png)

위 두 이미지는 최종 데이터의 메시·UV를 재구성한 결과이며 게임 실행 스크린샷이 아닙니다. 테두리 비교는 같은 윤곽을 보존했음을 보여 주며 촬영 장치 GPU에서의 동작 재현을 뜻하지 않습니다.

## 적용 방법

1. Windows 10/11 x64에서 `XBOX-Auto-Modellista-Kr-Patcher-v0.97.exe`를 실행합니다. Python 설치가 필요 없습니다.
2. **원본 XISO → 찾아보기**에서 아래 지원 원본을 선택합니다.
3. 약 2 GB의 여유 공간이 있는 위치에 **새 출력 파일 이름**을 지정합니다.
4. **한글 패치 적용**을 누르고 원본 검사·패치·완성 파일 검사가 끝날 때까지 기다립니다.
5. 새 `Auto-Modellista-Kr-v0.97.xiso.iso`를 사용합니다. 이전 한글판에 덧씌우지 않습니다.

원본과 기존 출력 파일은 덮어쓰지 않습니다. 지원 크기·SHA-256과 다른 원본은 거부합니다.

![v0.97 Windows 한글 패처의 실제 창](docs/images/patcher.png)

## 지원 원본과 SHA-256

| 항목 | 크기(바이트) | SHA-256 |
| --- | ---: | --- |
| 원본 XISO | 1,615,659,008 | `3643799a4218f6739c3c2223481036c8c496f2de49f2554efe37b37880ff299e` |
| 완성 한글 XISO | 1,618,804,736 | `d69ba1c2bb6ed1de6bc71d436d1b97fcf6c1f0662aca9e6cf13fbcbf5db88420` |
| 배포 EXE | 21,284,607 | `17fc490c48621a6e05ed88e1f97f323311916aee620d403efdb8bacd9dbfd48a` |
| 내장 델타 | 9,559,524 | `065f69a508b4c7c2d75aad44db2f4da91174bee3d799b43fb8273f276082605a` |

대상은 **Auto Modellista (Xbox), USA/Japan, En/Ja/Fr/De/Es/It, XISO**입니다. 원본 파일명: `Auto Modellista (USA, Japan) (En,Ja,Fr,De,Es,It).xiso.iso`.

릴리스의 `SHA256SUMS.txt`에 EXE와 ZIP 체크섬이 있습니다. PowerShell의 `Get-FileHash -Algorithm SHA256 -LiteralPath '파일 경로'`로 비교할 수 있습니다.

## 화면과 검수

상단 타이틀과 아래 메인 메뉴는 **v0.96의 xemu 실행 참고 캡처**입니다. 해당 화면 자산은 v0.97에서도 동일합니다. 각 이미지의 버전·출처·해시는 [screenshots.json](docs/screenshots.json)에 기록했습니다.

![v0.96 메인 메뉴 참고 화면](docs/images/01-main-menu.png)

세 언어의 워밍업 모델 3개에서 레이스·랩·구분 기호 9건을 실제 UV와 독립 글자 래스터로 대조했습니다. VJ 테두리의 원본 도형·색·폭·UV와 주변 그림을 검사하고, 514개 디스크 파일의 변경 범위를 비교했습니다. 최종 EXE로 전체 ISO를 생성해 결과 해시와 원본 보존을 독립적으로 확인했습니다. 파일 보호·오류 처리 자동 검증 8개도 통과했습니다.

**실기 및 온라인 연결 테스트는 하지 않았습니다.** 특히 촬영 장치에서 테두리가 부분적으로 보인 원인은 재현·확정하지 않았으며, 데이터의 겹친 깊이 층을 분리한 수정입니다. 이전 검수는 [v0.965](docs/VALIDATION-v0.965.md), [v0.96](docs/VALIDATION-v0.96.md) 기록에 보존했습니다.

## 패처 소스 빌드

Python 3.13 x64와 PowerShell에서:

```powershell
python -m pip install -r requirements-build.txt
python -m unittest discover -s tests -v
./scripts/build.ps1
```

`dist/XBOX-Auto-Modellista-Kr-Patcher-v0.97.exe`가 생성됩니다. 저장소에는 패처 소스와 델타 데이터가 있으며 원본·완성 게임 ISO는 포함하지 않습니다. 제3자 고지와 폰트 라이선스는 [licenses](licenses)를 참고하세요.

비공식 팬 번역 패치입니다. 원작 및 상표는 CAPCOM과 각 권리자에게 있습니다. 한글 패치 배포: GiKakNo / OldManCraveGuitars-bit.
