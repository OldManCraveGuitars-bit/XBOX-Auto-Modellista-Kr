![아우토 모델리스타 한글 타이틀 화면 — v0.96 참고 캡처](docs/images/00-title.png)

# XBOX-Auto-Modellista-Kr

**아우토 모델리스타(auto modellista) Xbox판 한글 패치 v0.965**

메뉴·차고·튜닝·메일·안내문·Xbox Live 화면을 한글화한 Windows용 EXE 패처입니다.

**[v0.965 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/tag/v0.965)** · [EXE 바로 받기](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/download/v0.965/XBOX-Auto-Modellista-Kr-Patcher-v0.965.exe) · [검수 기록](docs/VALIDATION.md) · [이전 v0.96](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/tag/v0.96)

## v0.965 수정

- **제한 시간**: 실제 표시되는 83×15픽셀 UV 범위 안으로 문구를 옮겨 마지막 글자가 잘리는 문제를 수정했습니다.
- **미국 / 전 세계**: 같은 Noto Sans KR Medium 서체·15픽셀 크기·글자 높이로 통일했습니다. 글자의 보이는 중심을 버튼 중심에 맞추고, 전 세계에 남아 있던 영문 기준선 보정을 제거했습니다.

세 언어의 해당 모델 6개만 수정했습니다. v0.96 대비 AFS 3개가 바뀌었으며, 실행 파일·별도 폰트를 포함한 나머지 **511개 디스크 파일은 바이트 단위로 동일**합니다. 다른 메뉴 글씨·버튼 그림·재질·팔레트·UV를 유지했습니다.

![제한 시간 및 미국·전 세계 수정 전후 — 실제 메시·UV 재구성](docs/images/v0965-native-uv.png)

위 비교 이미지는 최종 패킹 데이터의 메시와 UV를 재구성한 결과이며 게임 실행 스크린샷이 아닙니다.

## 적용 방법

1. Windows 10/11 x64에서 `XBOX-Auto-Modellista-Kr-Patcher-v0.965.exe`를 실행합니다. Python 설치가 필요 없습니다.
2. **원본 XISO → 찾아보기**에서 아래 지원 원본을 선택합니다.
3. 약 2 GB의 여유 공간이 있는 위치에 **새 출력 파일 이름**을 지정합니다.
4. **한글 패치 적용**을 누르고 원본 검사·패치·완성 파일 검사가 끝날 때까지 기다립니다.
5. 새 `Auto-Modellista-Kr-v0.965.xiso.iso`를 사용합니다. 이전 한글판에 덧씌우지 않습니다.

원본과 기존 출력 파일은 덮어쓰지 않습니다. 지원 크기·SHA-256과 다른 원본은 거부합니다.

![v0.965 Windows 한글 패처의 실제 창](docs/images/patcher.png)

## 지원 원본과 SHA-256

| 항목 | 크기(바이트) | SHA-256 |
| --- | ---: | --- |
| 원본 XISO | 1,615,659,008 | `3643799a4218f6739c3c2223481036c8c496f2de49f2554efe37b37880ff299e` |
| 완성 한글 XISO | 1,618,804,736 | `ae436154403c73861aae4611ea09606369a5199b96c791a82eb836dd06bb4ef9` |
| 배포 EXE | 21,280,085 | `78fc17720ccdeddda6c416357eea2b48ddaf564e570cfd0dc34ff08084d8216e` |
| 내장 델타 | 9,556,529 | `5da2505a91ee5bc7d8cb376b00774ef83c696d746bb98125a3b5e83e00eb03b3` |

대상 원본은 **Auto Modellista (Xbox), USA/Japan, En/Ja/Fr/De/Es/It, XISO**입니다. 파일명: `Auto Modellista (USA, Japan) (En,Ja,Fr,De,Es,It).xiso.iso`.

릴리스의 `SHA256SUMS.txt`에 EXE와 ZIP 체크섬이 있습니다. PowerShell의 `Get-FileHash -Algorithm SHA256 -LiteralPath '파일 경로'`로 비교할 수 있습니다.

## 화면과 검수

상단 타이틀과 아래 메인 메뉴는 **v0.96의 xemu 실행 참고 캡처**입니다. 해당 화면 자산은 v0.965에서도 바이트 단위로 동일합니다. 각 이미지의 버전·출처·해시는 [screenshots.json](docs/screenshots.json)에 기록했습니다.

![v0.96 메인 메뉴 참고 화면](docs/images/01-main-menu.png)

v0.965은 최종 모델 6개·문구 9건의 약한 안티앨리어싱 픽셀까지 실제 표시 범위 안에 들어가는지 검사했습니다. 독립 글자 래스터와 대조하여 획 누락이 없음을 확인하고, 514개 디스크 파일의 변경 범위를 비교했습니다. 최종 EXE로 전체 ISO를 생성해 결과 해시와 원본 보존을 독립적으로 재확인했습니다. 파일 보호·오류 처리 자동 검증 8개도 통과했습니다.

이전 전체 UI 검수는 [v0.96 검수 기록](docs/VALIDATION-v0.96.md)에 보존했습니다. **Xbox 실기 및 온라인 연결 테스트는 하지 않았습니다.** 이번 검수는 데이터 비교·부분 원본 코드 실행·패처 검증입니다.

## 패처 소스 빌드

Python 3.13 x64와 PowerShell에서:

```powershell
python -m pip install -r requirements-build.txt
python -m unittest discover -s tests -v
./scripts/build.ps1
```

`dist/XBOX-Auto-Modellista-Kr-Patcher-v0.965.exe`가 생성됩니다. 저장소에는 패처 소스와 델타 데이터가 있으며 원본·완성 게임 ISO는 포함하지 않습니다. 제3자 고지와 폰트 라이선스는 [licenses](licenses)를 참고하세요.

비공식 팬 번역 패치입니다. 원작 및 상표는 CAPCOM과 각 권리자에게 있습니다. 한글 패치 배포: GiKakNo / OldManCraveGuitars-bit.
