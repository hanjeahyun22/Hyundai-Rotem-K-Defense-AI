# 02. ArduPilot SITL 기반 드론 배터리 소모율 예측

**2026.04.21 ~ 04.28 | 4팀 | Gazebo, scikit-learn, Optuna, Flask**

![지도에 입력한 경로와 예상 배터리 잔량 그래프](../../docs/images/battery.jpg)

*4팀 데이터 프로젝트 발표 12쪽. 왼쪽 지도에 입력한 경로를 따라 오른쪽에 예상 잔량이 표시된다.*

[전체 프로젝트로 돌아가기](../../README.md)

---

풍속(m/s), 고도(m), 수평 이동거리(m), 총회전량(deg)으로 배터리 소모율을 예측했다. 1차 웹 서비스에 `POST /api/battery/predict`를 추가해 조건 변화에 따른 예측 결과를 그래프로 표시했다.

30개 시나리오를 학습 21개와 테스트 9개로 먼저 나눴다. 학습 데이터에만 소모율의 ±2% 범위로 잡음을 추가해 210행으로 늘렸다. SVR 튜닝에는 같은 시나리오가 서로 다른 폴드에 섞이지 않도록 GroupKFold 5분할을 적용했다.

| 모델 | 테스트 MAE (%p) | R² |
| --- | ---: | ---: |
| 선형 회귀 | 7.58 | 0.84 |
| Random Forest | 4.49 | 0.91 |
| XGBoost | 6.55 | 0.89 |
| **SVR** | **4.12** | **0.94** |

최종 보고서의 반올림 값이다. SVR의 case022 오차는 13.87%p로 가장 컸다. 실제 비행에서의 오차는 별도 검증이 필요하다.

[웹과 모델 소스](https://drive.google.com/drive/folders/1C00yHCiYlrDFJVOcYt2OTuxQdlc7AXR3) / [평가 로그](https://drive.google.com/file/d/1_1NGJzY1jZN9hXtDRQycDMhX8Udz_qze/view?usp=drivesdk) / [보고서](https://drive.google.com/file/d/151yjnfUXItAYXCZJ-NO-JlXKohpOXrQx/view?usp=drivesdk) / [발표자료](https://docs.google.com/presentation/d/1CvMKAftXBEwuidMUeBUe03xtZX7rWats/edit?usp=drivesdk&ouid=109322563611184807617&rtpof=true&sd=true) / [개발 기록](https://app.notion.com/p/348901a9dc9d81279296d942d74f000c)

## 모델 학습 과정

| 파일 | 역할 |
| --- | --- |
| [data_prep_noise.py](models/data_prep_noise.py) | 케이스별 분할, 총회전량 계산, 학습 표본 증강 |
| [SVR_kernel.py](models/SVR_kernel.py) | 커널 비교 |
| [SVR_params.py](models/SVR_params.py) | 표준화와 SVR 파이프라인, Optuna 탐색, 테스트 평가 및 모델 저장 |
| [PLOT_SVR.py](models/PLOT_SVR.py) | 결과 시각화 |
| [평가 기록](models/best%20model%20result.txt) | 전체 MAE와 케이스별 오차 |

웹과 별개로 모델을 학습할 수 있다. 아래 명령은 models 폴더의 학습 데이터와 모델 파일을 덮어쓰므로 재실험용 복사본에서 실행한다. 저장된 pkl은 신뢰할 수 있는 출처인 경우에만 불러온다.

```bash
cd models
python data_prep_noise.py
python SVR_params.py
cd ..
```

테스트 9개는 증강하지 않았다. 학습 표본을 생성할 때 소모율에 0.98~1.02를 곱한다. 재학습 결과는 난수와 패키지 버전에 따라 달라질 수 있다.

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

[공역 데이터 원본](https://drive.google.com/drive/folders/1SEX561aiukeTJ4meKj18VKNhEjD74tg4)은 별도 보관한다. 중복 CSV는 [1차 프로젝트](../01-web/data/)를 참고한다.
