# 현대로템 K-방산 AI모델 개발과정

**한재현　 /　 6기　 /　 2026.07.28 최종 발표**

`Python`　`Flask`　`MariaDB`　`scikit-learn`　`ROS 2 Humble`

[프로젝트](#팀-프로젝트)　 /　[수업 실습](#수업-실습)　 /　[실습 코드 색인](courses/README.md)　 /　[과정 노션](https://app.notion.com/p/348901a9dc9d800c9cd3d5c4e7d944f9)

드론 비행 전 공역과 날씨를 확인하는 웹 서비스를 만들고, 시뮬레이션 데이터로 배터리 소모율을 예측해 같은 서비스에 연결했다. 마지막 프로젝트에서는 ROS 2 기반 자율주행 시스템을 통합하고 두 경로의 주행 결과를 비교했다.

## 팀 프로젝트

### 01　드론 비행 안전 및 허가 시스템

**2026.03.06 ~ 03.17 | 4팀 | Flask, MariaDB, JavaScript**

공역과 기상 정보를 한 화면에서 확인하고 비행 신청 내역을 관리한다.

![비행 구역 지도와 선택한 지점의 기상 정보](docs/images/airspace.jpg)

지도 조회부터 신청 처리까지 Flask와 MariaDB로 연결했다.

[구현 내용과 코드](projects/01-web/)　 /　[발표자료](https://drive.google.com/file/d/1SuGqTwiOm589RQlqmTSr3gAaz6jfQCa4/view?usp=drivesdk)　 /　[개발 기록](https://app.notion.com/p/348901a9dc9d81ea9269cb74025fe902)

---

### 02　드론 배터리 소모율 예측

**2026.04.21 ~ 04.28 | 4팀 | Gazebo, scikit-learn, Optuna, Flask**

ArduPilot SITL 시나리오 30개로 모델 4종을 비교한 뒤, 웹 지도에 경로별 배터리 잔량을 표시했다.

![지도에 입력한 경로와 예상 배터리 잔량 그래프](docs/images/battery.jpg)

**SVR 테스트 MAE 4.12%p　/　R² 0.937**　학습 21개와 평가 9개 시나리오를 분리했다.

[구현 내용과 코드](projects/02-battery/)　 /　[발표자료](https://docs.google.com/presentation/d/1CvMKAftXBEwuidMUeBUe03xtZX7rWats/edit?usp=drivesdk&ouid=109322563611184807617&rtpof=true&sd=true)　 /　[개발 기록](https://app.notion.com/p/348901a9dc9d81279296d942d74f000c)

---

### 03　SPEAR 자율주행 통합과 검증

**2026.06 ~ 07 | 2팀 | Unity, ROS 2 Humble, Python, RViz**

ROS 2 분산 실행 환경을 구성하고 두 경로의 주행 기록과 센서 융합 결과를 비교했다.

![Route A와 B의 평균 추종 오차 및 최종 목표 오차](docs/images/route-errors.svg)

Route B는 99.26 m 더 길었지만 평균 추종 오차는 0.13 m 작았다.

[구현 내용과 코드](projects/03-spear/)　 /　[발표자료](https://drive.google.com/file/d/1tAz7S6OcpnMrwVfEcbps8vh-XifqVmUp/view?usp=drivesdk)　 /　[개발 기록](https://app.notion.com/p/348901a9dc9d81148944eaa583547418)

---

## 수업 실습

[MariaDB SQL 11개](courses/MariaDB/)　 /　[단원별 파일 목록](courses/README.md)

| 순서 | 실습 | 주요 내용 |
| ---: | --- | --- |
| 1 | [Python 기초](courses/pro1/) | 자료형, 함수, 객체지향, 파일 입출력과 MariaDB 연결 |
| 2 | [네트워크](courses/pro2network/) | 소켓 통신, HTTP 서버와 CGI |
| 3 | [웹 기초](courses/pro3web/) | HTML, CSS와 JavaScript 이벤트 처리 |
| 4 | [Flask](courses/pro4flask/) | 라우팅, 쿠키와 세션, 장바구니, CRUD와 REST |
| 5 | [데이터 분석](courses/pro5anal/) | NumPy, pandas, 데이터 결합과 시각화 |
| 6 | [통계](courses/pro6anal/) | 가설검정, t 검정, 카이제곱 검정 |
| 7 | [회귀 분석](courses/pro7ML/) | OLS 회귀, 예측값과 모델 해석 |
| 8 | [지도학습](courses/pro8ML/) | 로지스틱 회귀, ROC, 트리, 랜덤 포레스트, XGBoost, SVM, MLP |
| 9 | [비지도학습](courses/pro9ML/) | K-means, DBSCAN과 군집 결과 비교 |
| 10 | [자료구조와 평가](courses/pro10data_structure/) | 선형 리스트와 머신러닝 평가 실습 |
| 11 | [자료구조 구현](courses/pro10data_stru/) | 연결 리스트, 스택, 큐 |
| 12 | [딥러닝 기초](courses/pro11deeptrf/) | PyTorch, TensorBoard, 회귀 |
| 13 | [분류 실습](courses/pro12deepltf/) | 와인 및 입학 데이터 분류 |
| 14 | [CNN](courses/tensorflow/) | 이미지 증강, 분류와 전이학습 |
| 15 | [순환신경망](courses/rnn/) | 문자 단위 시퀀스, 문장 처리와 스팸 분류 |
| 16 | [자연어 처리](courses/nlp/) | 뉴스 텍스트, 희소 벡터와 단어 빈도 |
| 17 | [벡터 검색](courses/vector_db/) | 임베딩과 유사 이미지 검색 |
| 18 | [검색 증강 생성](courses/rag/) | 웹과 PDF 문서를 이용한 질의응답 |
| 19 | [LangChain](courses/lang_chain/) | 모델 호출과 에이전트 구성 |
| 20 | [도구 연동](courses/MCP/) | 서버와 클라이언트 분리, LangChain 연동 |
| 21 | [컴퓨터 비전](courses/yolo/) | 객체 검출, 세분화, 웹캠 추론 |
| 22 | [LiDAR](courses/lidar/) | 2차원 거리 데이터와 분류 실습 |
| 23 | [강화학습](courses/rl/) | 미니카와 주식 거래 환경 실습 |

## 원본과 실행 환경

- [수업 실습](https://github.com/hanjeahyun22/Hyundai_Rotem_Boodcamp), [SQL](https://github.com/hanjeahyun22/mariaDB_SQL), [시뮬레이션](https://github.com/hanjeahyun22/TankSimulation)의 기존 커밋 이력은 각 저장소에 유지한다.
- 수업 실습은 단원별로 실행한다. 웹 실습에는 별도 MariaDB와 API 환경 변수가 필요하며 학습 노트북은 데이터 경로와 GPU 환경을 먼저 확인한다.
- Drive와 Notion 자료는 기존 공유 권한이 있는 계정으로 열 수 있다. 계정 정보, API 키, 사용자 업로드와 DB 덤프는 통합 대상에서 제외했다.

- [실습 자료 원본](https://drive.google.com/drive/folders/1Cyina4qhEwxEWb9W7oNWj95klGsvUmuI)과 [프로젝트 원본](https://drive.google.com/drive/folders/1nX9LUkwKU0xiRidV8NtCJrFkodHqrPGB)에서 별도 데이터와 발표자료를 확인할 수 있다. SPEAR는 자율주행 관련 모듈을 발췌했다.
