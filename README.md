![아우토 모델리스타 한글 타이틀 화면](docs/images/00-title.png)

# XBOX-Auto-Modellista-Kr

**아우토 모델리스타(auto modellista) Xbox판 한글 패치 v0.96**

메뉴·차고·튜닝·메일·안내문·Xbox Live 화면을 한글화한 Windows용 EXE 패처입니다. v0.96은 원본 그림 복원, 글씨 잔여물 제거, 코스명 서체 통일과 순위·AT/MT 잘림을 수정한 버전입니다.

**[v0.96 다운로드](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/tag/v0.96)** · [EXE 바로 받기](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/download/v0.96/XBOX-Auto-Modellista-Kr-Patcher-v0.96.exe) · [검수 기록](docs/VALIDATION.md) · [이전 v0.95](https://github.com/OldManCraveGuitars-bit/XBOX-Auto-Modellista-Kr/releases/tag/v0.95)

## 적용 방법

1. `XBOX-Auto-Modellista-Kr-Patcher-v0.96.exe`를 실행합니다. Python이나 별도 패치 프로그램은 필요 없습니다.
2. **원본 XISO → 찾아보기**에서 아래 대상 원본을 선택합니다.
3. 약 2 GB의 여유 공간이 있는 위치에 **새 파일 이름**을 지정합니다.
4. **한글 패치 적용**을 누르고 원본 검사·패치·완성 파일 검사가 끝날 때까지 기다립니다.
5. 새 `Auto-Modellista-Kr-v0.96.xiso.iso`를 사용합니다. v0.95 결과가 아니라 원본 XISO에 적용합니다.

Windows 10/11 x64용입니다. 원본을 보존하며 기존 출력 파일을 덮어쓰지 않습니다. 크기나 SHA-256이 다른 원본은 거부합니다.

![Windows 한글 패처](docs/images/patcher.png)

## v0.96 수정

- 원문 글자 픽셀을 제거한 뒤 배경과 글씨를 분리하여 합성합니다. 타이어는 글씨 없는 원본 그림을 재사용했고, 로고·버튼·종이 아이콘·숫자·번호 그림을 보존했습니다.
- 코스명은 같은 서체·크기·폭 비율과 반각 공백으로 통일했습니다. 도쿄 1구역 누락을 보완하고 원래 코스 ID와 순서를 유지했습니다.
- 순위 제목은 전용 크기와 UV 범위로, AT/MT는 실제 62×30 샘플 범위로 맞췄습니다.
- 제조사/커스텀 경계, 등록·팀 이름·외선 발신 번호, 하단 안내와 일부 선택 문구의 잔여 글자·번역 누락·정렬을 수정했습니다.
- 예/아니오와 관련 버튼을 정리했습니다. 좁은 스티커 확인 문구는 원래 비어 있던 공간을 사용하며 버튼 쪽 끝 위치를 유지합니다.

v0.95와 비교해 UI가 든 AFS 3개가 바뀌었습니다. 실행 파일·별도 폰트 파일을 포함한 나머지 **511개 디스크 파일은 동일**합니다.

## 대상 원본과 SHA-256

| 항목 | 값 |
| --- | --- |
| 게임 | Auto Modellista, Xbox |
| 판본 | USA, Japan / En, Ja, Fr, De, Es, It |
| 형식 | XISO |
| 원본 파일명 | `Auto Modellista (USA, Japan) (En,Ja,Fr,De,Es,It).xiso.iso` |
| 원본 크기 | 1,615,659,008 바이트 |
| 한글 XISO 크기 | 1,618,804,736 바이트 |

원본 XISO:

```text
3643799a4218f6739c3c2223481036c8c496f2de49f2554efe37b37880ff299e
```

완성 한글 XISO:

```text
d1476d654ddb65d1edcd2e52c9f23dd649fe18fd8fb9079bc013de89f0555e12
```

배포 EXE — **21,264,916 바이트**:

```text
4527af0651720f3767f8b7cde28ecd38bba02530fac96b2d3eee89f626967d44
```

내장 델타 패치 — **9,540,860 바이트**:

```text
add6dae3fc5b9499942ada2cb7c28dbab2cd68b64a3b3e0c26db2ca0dd2143b0
```

EXE와 ZIP의 체크섬은 릴리스의 `SHA256SUMS.txt`에도 있습니다. PowerShell의 `Get-FileHash -Algorithm SHA256 -LiteralPath '파일 경로'`로 비교할 수 있습니다.

## 화면과 비교 검수

상단 타이틀과 아래 메인 메뉴는 **최종 v0.96 XISO의 xemu 실행 캡처**입니다. 창 테두리와 여백만 잘랐습니다.

![v0.96 메인 메뉴](docs/images/01-main-menu.png)

![v0.96 데이터 로드 확인 화면](docs/images/v096-load-prompt.png)

아래 세 이미지는 **최종 텍스처 추출 및 메시·UV 재구성 결과**입니다. 게임 실행 스크린샷과 구분해 제공합니다.

![원본·복원 배경·글씨 레이어·합성 결과](docs/images/v096-tyre-layers.png)

![원본 그림 보존과 폰트 비교](docs/images/v096-source-art-fonts.png)

![AT MT와 순위 제목의 실제 UV 재구성](docs/images/v096-native-uv.png)

## 검수 범위

UI 텍스처 274개와 세 언어 사본 **822개 면**, 독립 글자 래스터 **1,226건**, 원본 그림·글자 높이 비교 및 실제 UV를 검사했습니다. 최종 검사에서 글자 획 누락, 선언 영역 밖 변경, 그림 침범 및 고정 UV 잘림 후보는 0건입니다. 후보 판정 근거는 [검수 기록](docs/VALIDATION.md)에 있습니다.

514개 디스크 파일과 XBE·AFS·원본 적재 메모리 경계를 비교했습니다. 완성 EXE로 전체 원본 ISO를 실제 패치하고, 결과 해시와 원본 보존을 별도로 확인했습니다. 파일 보호·오류 처리 자동 검증 8개도 통과했습니다.

**Xbox 실기 테스트는 하지 않았습니다.** 데이터 검사와 xemu 메뉴 확인은 전체 게임의 장시간 실행이나 온라인 연결 검증을 뜻하지 않습니다. 원래 문자 조회용 글자판, 상표·고유명사 및 사용하지 않는 취소선 구형 그래픽은 남아 있습니다.

## 패처 소스 빌드

이 저장소는 패처 소스와 델타 데이터를 제공합니다. 게임 전체 재빌드 도구와 원본·완성 게임 ISO는 포함하지 않습니다.

Python 3.13 x64와 PowerShell에서:

```powershell
python -m pip install -r requirements-build.txt
python -m unittest discover -s tests -v
./scripts/build.ps1
```

배포 EXE는 `dist/XBOX-Auto-Modellista-Kr-Patcher-v0.96.exe`에 생성됩니다. 제3자 고지와 폰트 라이선스는 [licenses](licenses)를 참고하세요.

비공식 팬 번역 패치입니다. 원작 및 상표는 CAPCOM과 각 권리자에게 있습니다. 한글 패치 배포: GiKakNo / OldManCraveGuitars-bit.
