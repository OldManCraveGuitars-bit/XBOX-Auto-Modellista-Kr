![아우토 모델리스타 한글 타이틀 — v0.96 참고 캡처](docs/images/00-title.png)

# XBOX-Auto-Modellista-Kr

**아우토 모델리스타(auto modellista) Xbox판 한글 패치 v0.971**

메뉴·차고·튜닝·메일·안내문·Xbox Live 화면을 한글화한 Windows용 EXE 패처입니다.

**[v0.971 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/tag/v0.971)** · [EXE 바로 받기](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/download/v0.971/XBOX-Auto-Modellista-Kr-Patcher-v0.971.exe) · [검수 기록](docs/VALIDATION.md) · [이전 v0.97](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/tag/v0.97)

## v0.971 수정

- 레이스 선택과 워밍업에서 **금·은·동·빈 트로피 네 종류**를 원본 팔레트 인덱스와 픽셀로 복원했습니다.
- ‘뒤로/확인’의 잘못된 32픽셀 글자칸이 트로피 왼쪽을 지우고 글씨를 덮던 문제를 수정했습니다. 글자칸을 트로피 앞의 전용 영역으로 좁히고 중심을 옮겼습니다.
- 글꼴·글씨 크기·획 크기·세로 위치는 유지했습니다. 트로피 영역은 마지막 글씨 합성에서도 보호해 같은 침범이 다시 생기지 않게 했습니다.

![원본·v0.97·v0.971 트로피 텍스처 비교](docs/images/v0971-trophy-restoration.png)

위 이미지는 실제 패킹 데이터에서 추출한 텍스처를 4배 확대해 비교한 것이며 게임 실행 스크린샷이 아닙니다. 원본 원형 그림·컵·손잡이·받침대와 투명 여백을 그대로 복원했습니다.

수정은 세 언어의 관련 모델 **6개**, AFS 파일 **3개**로 한정했습니다. v0.97 대비 실행 파일·폰트·VJ 데이터를 포함한 나머지 **511개 디스크 파일은 바이트 단위로 동일**합니다. v0.97의 레이스/랩 정렬과 앞선 수정도 유지됩니다.

## 적용 방법

1. Windows 10/11 x64에서 `XBOX-Auto-Modellista-Kr-Patcher-v0.971.exe`를 실행합니다. Python 설치가 필요 없습니다.
2. **원본 XISO → 찾아보기**에서 지원 원본을 선택합니다.
3. 약 2 GB의 여유 공간이 있는 위치에 **새 출력 파일 이름**을 지정합니다.
4. **한글 패치 적용**을 누르고 원본·패치·완성 파일 검사가 끝날 때까지 기다립니다.
5. 새 `Auto-Modellista-Kr-v0.971.xiso.iso`를 사용합니다. 이전 한글판에 덧씌우지 않습니다.

원본과 기존 출력 파일은 덮어쓰지 않습니다. 지원 크기·SHA-256과 다른 원본은 거부합니다.

![v0.971 패처의 실제 창](docs/images/patcher.png)

## 지원 원본과 SHA-256

| 항목 | 크기(바이트) | SHA-256 |
| --- | ---: | --- |
| 원본 XISO | 1,615,659,008 | `3643799a4218f6739c3c2223481036c8c496f2de49f2554efe37b37880ff299e` |
| 완성 한글 XISO | 1,618,804,736 | `b9ad3397f6cbeda7e1efb8c73ee945d12590dee412aeab005e6b7daebbe86adb` |
| 배포 EXE | 21,113,488 | `c5a50fb1555ea855cf9265571d6af7048f434698b78491682fa6467a2a2525de` |
| 내장 델타 | 9,389,174 | `378ef49e6ebae2ba5b584d54298deef8bc36c234af0fe31ed446367a26240a53` |

대상: **Auto Modellista (Xbox), USA/Japan, En/Ja/Fr/De/Es/It, XISO**. 원본 파일명: `Auto Modellista (USA, Japan) (En,Ja,Fr,De,Es,It).xiso.iso`.

릴리스의 `SHA256SUMS.txt`에 EXE와 ZIP 체크섬이 있습니다. PowerShell의 `Get-FileHash -Algorithm SHA256 -LiteralPath '파일 경로'`로 비교할 수 있습니다.

## 화면과 검수

상단 타이틀과 아래 메인 메뉴는 변경되지 않은 자산의 **v0.96 xemu 참고 캡처**입니다. 이미지마다 버전·출처·해시를 [screenshots.json](docs/screenshots.json)에 기록했습니다.

![v0.96 메인 메뉴 참고 화면](docs/images/01-main-menu.png)

트로피 4종 × 모델 2종 × 언어 사본 3개, **24건을 원본 인덱스·RGBA와 대조**했습니다. 이동한 안내 문구 12건의 글꼴·크기 유지와 획 누락을 확인하고, 다른 그림·메시·UV·재질·팔레트·헤더와 514개 디스크 파일의 변경 범위를 비교했습니다.

최종 EXE로 전체 ISO를 생성해 결과 해시와 원본 보존을 독립적으로 확인했습니다. 파일 보호·오류 처리 자동 검증 8개도 통과했습니다. **실기·온라인 연결 테스트는 하지 않았습니다.**

이전 검수 기록: [v0.97](docs/VALIDATION-v0.97.md), [v0.965](docs/VALIDATION-v0.965.md), [v0.96](docs/VALIDATION-v0.96.md).

## 패처 소스 빌드

Python 3.13 x64와 PowerShell에서:

```powershell
python -m pip install -r requirements-build.txt
python -m unittest discover -s tests -v
./scripts/build.ps1
```

`dist/XBOX-Auto-Modellista-Kr-Patcher-v0.971.exe`가 생성됩니다. 저장소에는 패처 소스와 델타 데이터가 있으며 원본·완성 게임 ISO는 포함하지 않습니다. 제3자 고지와 폰트 라이선스는 [licenses](licenses)를 참고하세요.

비공식 팬 번역 패치입니다. 원작 및 상표는 CAPCOM과 각 권리자에게 있습니다. 한글 패치 배포: GiKakNo / OldManCraveGuitars-bit.
