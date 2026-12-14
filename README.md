# 현대로템 K-방산 AI모델 개발과정

**6기 | 한재현 | 2026년 7월 28일 최종 발표**

드론 비행 전 공역과 날씨를 확인하는 웹 서비스를 만들고, 시뮬레이션 데이터로 배터리 소모율을 예측해 같은 서비스에 연결했다. 마지막 프로젝트에서는 ROS 2 기반 자율주행 시스템을 통합하고 두 경로의 주행 결과를 비교했다.

[과정 노션](https://app.notion.com/p/348901a9dc9d800c9cd3d5c4e7d944f9) / [실습 원본](https://drive.google.com/drive/folders/1Cyina4qhEwxEWb9W7oNWj95klGsvUmuI) / [프로젝트 자료](https://drive.google.com/drive/folders/1nX9LUkwKU0xiRidV8NtCJrFkodHqrPGB)

[실습 파일 색인](courses/README.md) / [웹 서비스](projects/01-web/) / [배터리 모델](projects/02-battery/) / [SPEAR 데이터 처리](projects/03-spear/)

## 목차

1. [팀 프로젝트](#팀-프로젝트)
2. [수업 실습](#수업-실습)
3. [원본과 실행 환경](#원본과-실행-환경)

## 팀 프로젝트

### 01. 드론 비행 안전 및 허가 시스템

**2026.03.06 ~ 03.17 | 4팀 | Flask, MariaDB, JavaScript**

지도에서 비행 지점을 선택하면 공역과 기상 정보를 조회한다. 사용자가 신청서를 제출한 뒤에는 마이페이지에서 내역을 확인하고 관리자가 별도 화면에서 처리한다.

| 기능 | 코드와 데이터 흐름 |
| --- | --- |
| 지도와 날씨 | `map_section.js`, `weather_section.js`에서 Flask의 `/api/zones`, `/api/weather` 호출 |
| 비행 신청 | 신청 화면에서 `/api/permit/submit`으로 전송하고 마이페이지에서 이력 조회 |
| 관리 | `admin_routes.py`와 `admin.html`에서 관리자 기능 분리 |

[웹 소스](https://drive.google.com/drive/folders/1lf1TrZSIPqbbD81bgQw1BLXZdiqNYwq4) / [발표 PDF](https://drive.google.com/file/d/1SuGqTwiOm589RQlqmTSr3gAaz6jfQCa4/view?usp=drivesdk) / [개발 기록](https://app.notion.com/p/348901a9dc9d81ea9269cb74025fe902)

### 02. ArduPilot SITL 기반 드론 배터리 소모율 예측

**2026.04.21 ~ 04.28 | 4팀 | Gazebo, scikit-learn, Optuna, Flask**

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

### 03. SPEAR 자율주행 통합과 검증

**2026.06 ~ 07 | 2팀 | Unity, ROS 2 Humble, Python, RViz**

ROS 2 시스템 통합, 분산 실행 환경 구성, 자동 실행과 시나리오 검증을 담당했다. 경로 계획과 주행 제어는 팀원과 함께 맡았다.

| 최종 발표의 주행 지표 | Route A | Route B |
| --- | ---: | ---: |
| 실제 이동거리 | 319.00 m | 418.26 m |
| 재계획 횟수 | 16회 | 22회 |
| 평균 추종 오차 | 0.70 m | 0.57 m |
| 최종 목표 오차 | 1.24 m | 0.37 m |

Route B는 99.26 m 더 길었지만 평균 추종 오차는 0.13 m 작았다. 센서 융합 평가는 객체 클래스와 위치를 함께 비교했다. 허용 거리 3 m에서 16개, 4 m에서 18개가 일치했다. 18개 객체의 위치 RMSE는 2.385 m였다.

[주행 프로젝트 기록](https://app.notion.com/p/348901a9dc9d81148944eaa583547418) / [최종 발표 PDF](https://drive.google.com/file/d/1tAz7S6OcpnMrwVfEcbps8vh-XifqVmUp/view?usp=drivesdk) / [보고서](https://drive.google.com/file/d/13lsf3vqqu07QjljY5hufV9p-Gm_Jtg5F/view?usp=drivesdk)

## 수업 실습

[MariaDB SQL 실습 11개](https://github.com/hanjeahyun22/mariaDB_SQL)에서 SELECT, GROUP BY, JOIN, 서브쿼리, VIEW와 평가 문제를 확인할 수 있다.

| 순서 | 실습 폴더 | 주요 내용 |
| ---: | --- | --- |
| 1 | [Python 기초](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro1) | 자료형, 함수, 객체지향, 파일 입출력과 MariaDB 연결 |
| 2 | [네트워크](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro2network) | 소켓 통신, HTTP 서버와 CGI |
| 3 | [웹 기초](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro3web) | HTML, CSS와 JavaScript 이벤트 처리 |
| 4 | [Flask](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro4flask) | 라우팅, 쿠키와 세션, 장바구니, CRUD와 REST |
| 5 | [데이터 분석](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro5anal) | NumPy, pandas, 데이터 결합과 시각화 |
| 6 | [통계](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro6anal) | 가설검정, t 검정, 카이제곱 검정 |
| 7 | [회귀 분석](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro7ML) | OLS 회귀, 예측값과 모델 해석 |
| 8 | [지도학습](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro8ML) | 로지스틱 회귀, ROC, 트리, 랜덤 포레스트, XGBoost, SVM, MLP |
| 9 | [비지도학습](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro9ML) | K-means, DBSCAN과 군집 결과 비교 |
| 10 | [자료구조와 평가](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro10data_structure) | 선형 리스트와 머신러닝 평가 실습 |
| 11 | [자료구조 구현](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro10data_stru) | 연결 리스트, 스택, 큐 |
| 12 | [TensorFlow 기초](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro11deeptrf) | 텐서 연산, TensorBoard, 회귀 |
| 13 | [분류 실습](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/pro12deepltf) | 와인 및 입학 데이터 분류 |
| 14 | [CNN](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/tensorflow) | 이미지 증강, 분류와 전이학습 |
| 15 | [순환신경망](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/rnn) | 문자 단위 시퀀스, 문장 처리와 스팸 분류 |
| 16 | [자연어 처리](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/nlp) | 뉴스 텍스트, 희소 벡터와 단어 빈도 |
| 17 | [벡터 검색](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/vector_db) | 임베딩과 유사 이미지 검색 |
| 18 | [검색 증강 생성](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/rag) | 웹과 PDF 문서를 이용한 질의응답 |
| 19 | [LangChain](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/lang_chain) | 모델 호출과 에이전트 구성 |
| 20 | [도구 연동](https://drive.google.com/drive/folders/1FAGP1EJq5vH-svjjopANIl8YA0Pn2fXR) | 서버와 클라이언트 분리, LangChain 연동 |
| 21 | [컴퓨터 비전](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/yolo) | 객체 검출, 세분화, 웹캠 추론 |
| 22 | [LiDAR](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/lidar) | 2차원 거리 데이터와 분류 실습 |
| 23 | [강화학습](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp/tree/main/rl) | 미니카와 주식 거래 환경 실습 |

## 원본과 실행 환경

- [수업 실습](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp), [SQL](https://github.com/hanjeahyun22/mariaDB_SQL), [시뮬레이션](https://github.com/hanjeahyun22/TankSimulation)의 기존 커밋 이력은 각 저장소에 유지한다.
- 수업 실습은 단원별로 실행한다. 웹 실습에는 별도 MariaDB와 API 환경 변수가 필요하며 학습 노트북은 데이터 경로와 GPU 환경을 먼저 확인한다.
- Drive와 Notion 자료는 기존 공유 권한이 있는 계정으로 열 수 있다. 계정 정보, API 키, 사용자 업로드와 DB 덤프는 통합 대상에서 제외했다.

