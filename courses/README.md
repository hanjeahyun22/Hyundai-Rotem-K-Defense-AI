# 수업 실습 코드

[과정 홈](../README.md)　 /　 [Notion 수업 노트](https://app.notion.com/p/348901a9dc9d800c9cd3d5c4e7d944f9)　 /　 [팀 프로젝트](../projects/)

**24개 폴더　 /　 484개 코드 및 화면 파일**

단원별 실습 제목을 누르면 코드가 열리고, 관련 노트에서 수업 내용을 확인할 수 있다. 기존 파일명은 각 단원의 마지막 열에서 검색할 수 있다.

## 수업에서 프로젝트까지

| 수업 | 실습 코드 | 프로젝트 적용 |
| --- | --- | --- |
| 웹과 데이터베이스 | [Flask](pro4flask/) / [SQL](MariaDB/) | [드론 비행 신청과 관리자 화면](../projects/01-web/) |
| 회귀와 모델 평가 | [회귀 모델](pro7ML/) / [SVM](pro8ML/) | [배터리 소모율 예측과 교차 검증](../projects/02-battery/models/SVR_params.py) |
| 센서 데이터 | [LiDAR](lidar/) | [SPEAR 지면 분리와 주행 분석](../projects/03-spear/) |

## 단원별 목차

[01 국방 산업의 이해](https://app.notion.com/p/348901a9dc9d8115abc9faafa583db36)와 [02 인공지능 수학](https://app.notion.com/p/348901a9dc9d8118ad4bce1785bf45b8)은 Notion 이론 노트에서 시작한다.

| Notion 단원 | GitHub 실습 | 파일 수 |
| --- | --- | ---: |
| [03 Python](https://app.notion.com/p/348901a9dc9d8151b75cfe0cbf324cfe) | [Python 기초](pro1/) | 76 |
| [04 Database](https://app.notion.com/p/348901a9dc9d81fb82f9cfe3799d5a5a) | [MariaDB와 SQL](MariaDB/) | 11 |
| [05 Web](https://app.notion.com/p/348901a9dc9d8125a59cc4e44d84cc1c) | [네트워크](pro2network/) | 16 |
| [05 Web](https://app.notion.com/p/348901a9dc9d8125a59cc4e44d84cc1c) | [웹 기초](pro3web/) | 35 |
| [05 Web](https://app.notion.com/p/348901a9dc9d8125a59cc4e44d84cc1c) | [Flask](pro4flask/) | 67 |
| [06 Data Analysis](https://app.notion.com/p/348901a9dc9d819a99dad11eadf50c33) | [데이터 분석](pro5anal/) | 59 |
| [07 Statistics](https://app.notion.com/p/348901a9dc9d8150b916f7ab3081e926) | [통계](pro6anal/) | 28 |
| [08 Machine Learning](https://app.notion.com/p/348901a9dc9d810ab161f841606eb25f) | [회귀 분석](pro7ML/) | 21 |
| [08 Machine Learning](https://app.notion.com/p/348901a9dc9d810ab161f841606eb25f) | [지도학습](pro8ML/) | 43 |
| [08 Machine Learning](https://app.notion.com/p/348901a9dc9d810ab161f841606eb25f) | [비지도학습](pro9ML/) | 10 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [자료구조와 평가](pro10data_structure/) | 2 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [자료구조 구현](pro10data_stru/) | 3 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [PyTorch와 회귀 모델](pro11deeptrf/) | 11 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [TensorFlow와 Keras 분류](pro12deepltf/) | 4 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [CNN](tensorflow/) | 19 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [순환신경망](rnn/) | 18 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [자연어 처리](nlp/) | 4 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [벡터 검색](vector_db/) | 12 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [검색 증강 생성](rag/) | 11 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [LangChain](lang_chain/) | 6 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [도구 연동](MCP/) | 3 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [컴퓨터 비전](yolo/) | 15 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [LiDAR](lidar/) | 2 |
| [09 Deep Learning / Algorithm](https://app.notion.com/p/348901a9dc9d8170a3acc9ea07b8a831) | [강화학습](rl/) | 8 |

## 파일명과 실행 환경

- 독립 예제의 이름은 폴더 내 순서와 실습 주제로 구성했다. 과제와 풀이, 평가 파일은 기존 폴더를 유지했다.
- 모듈, 웹 템플릿, 정적 자원처럼 경로 의존성이 있는 파일은 기존 이름을 유지하고 단원별 표에 역할을 표시했다.
- 수업 당시의 DB, 데이터셋, 모델 가중치와 API 키가 필요한 예제가 있다. 실습별 상대 경로는 해당 폴더에서 확인한다.
- [정리 전 파일 보기](https://github.com/hanjeahyun22/Hyundai-Rotem-K-Defense-AI/tree/029869085e5cd89c01c9b0c0f45e4cee80122bed/courses)
