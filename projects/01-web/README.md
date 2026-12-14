# 01. 드론 비행 안전 및 허가 시스템

**2026.03.06 ~ 03.17 | 4팀 | Flask, MariaDB, JavaScript**

![비행 구역 지도와 선택한 지점의 기상 정보](../../docs/images/airspace.jpg)

*4팀 웹 프로젝트 발표 17쪽. 지도에서 지점을 선택하면 오른쪽에 공역과 기상 정보가 표시된다.*

[전체 프로젝트로 돌아가기](../../README.md)

---

지도에서 비행 지점을 선택하면 공역과 기상 정보를 조회한다. 사용자가 신청서를 제출한 뒤에는 마이페이지에서 내역을 확인하고 관리자가 별도 화면에서 처리한다.

| 기능 | 코드와 데이터 흐름 |
| --- | --- |
| 지도와 날씨 | `map_section.js`, `weather_section.js`에서 Flask의 `/api/zones`, `/api/weather` 호출 |
| 비행 신청 | 신청 화면에서 `/api/permit/submit`으로 전송하고 마이페이지에서 이력 조회 |
| 관리 | `admin_routes.py`와 `admin.html`에서 관리자 기능 분리 |

[웹 소스](https://drive.google.com/drive/folders/1lf1TrZSIPqbbD81bgQw1BLXZdiqNYwq4) / [발표 PDF](https://drive.google.com/file/d/1SuGqTwiOm589RQlqmTSr3gAaz6jfQCa4/view?usp=drivesdk) / [개발 기록](https://app.notion.com/p/348901a9dc9d81ea9269cb74025fe902)

## 실행 준비

Python 가상환경에서 이 폴더를 작업 디렉터리로 연다.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Windows PowerShell에서는 가상환경을 `.venv\Scripts\Activate.ps1`로 활성화한다. 기존 .env가 있다면 복사 단계는 생략한다.

1. 로컬 MariaDB에 프로젝트 스키마와 공역 데이터를 준비한다. DB 덤프에는 사용자 정보가 포함될 수 있어 이 사본에서 제외했다. 원본 폴더의 data를 참고한다.
2. .env에 DB 접속 정보, Flask 비밀값, VWorld 지도 키와 기상 자료 키를 설정한다. 서비스 키를 커밋하지 않는다.
3. `python app.py`를 실행하고 http://127.0.0.1:5000 에 접속한다. 두 버전은 같은 포트를 사용하므로 하나씩 실행한다.

기존 안내에 있던 setup_airspace_db.sql과 setup_patch.sql은 확인한 data 폴더에 없었다. CSV만으로 회원과 신청 정보 테이블까지 복구할 수 없다. 이 프로젝트는 교육용 신청 절차를 구현한 것이다.

[원본 데이터 폴더](https://drive.google.com/drive/folders/1mjmA6jLsku5F3YTjqeTVVLz_Pkpznyly)에 있는 대용량 행정구역 경계 파일은 별도 보관한다. [배터리 예측을 추가한 버전](../02-battery/)과 구분해 관리한다.
