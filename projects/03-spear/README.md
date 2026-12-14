# 03. SPEAR 자율주행 통합과 검증

**2026.06 ~ 07 | 2팀 | Unity, ROS 2 Humble, Python, RViz**



![Route A와 B의 평균 추종 오차 및 최종 목표 오차](../../docs/images/route-errors.svg)

*2팀 최종 발표 44쪽의 평균 추종 오차와 최종 목표 오차를 같은 단위로 비교했다.*

[전체 프로젝트로 돌아가기](../../README.md)

---

ROS 2 시스템 통합, 분산 실행 환경 구성, 자동 실행과 시나리오 검증을 담당했다. 경로 계획과 주행 제어는 팀원과 함께 맡았다.

| 최종 발표의 주행 지표 | Route A | Route B |
| --- | ---: | ---: |
| 실제 이동거리 | 319.00 m | 418.26 m |
| 재계획 횟수 | 16회 | 22회 |
| 평균 추종 오차 | 0.70 m | 0.57 m |
| 최종 목표 오차 | 1.24 m | 0.37 m |

Route B는 99.26 m 더 길었지만 평균 추종 오차는 0.13 m 작았다. 센서 융합 평가는 객체 클래스와 위치를 함께 비교했다. 허용 거리 3 m에서 16개, 4 m에서 18개가 일치했다. 18개 객체의 위치 RMSE는 2.385 m였다.

[주행 프로젝트 기록](https://app.notion.com/p/348901a9dc9d81148944eaa583547418) / [최종 발표 PDF](https://drive.google.com/file/d/1tAz7S6OcpnMrwVfEcbps8vh-XifqVmUp/view?usp=drivesdk) / [보고서](https://drive.google.com/file/d/13lsf3vqqu07QjljY5hufV9p-Gm_Jtg5F/view?usp=drivesdk)

## 소스 범위

| 폴더 | 확인할 내용 |
| --- | --- |
| [ground_division](src/ground_division/) | 격자별 높이와 경사에 따른 지면 분리 |
| [lidar](src/lidar/) | 거리 센서 데이터의 좌표 변환과 장애물 정보 관리 |
| [tank_common](src/tank_common/) | PointCloud2 변환과 차량 운동 모델 |
| [examples](examples/) | 경로 곡률 처리, DBSCAN 군집화, 정적 지도 표시 예제 |

원본 TankSimulation의 89b7d05 시점에서 자율주행 및 데이터 처리 모듈을 발췌했다. 외부 ROS 메시지와 시뮬레이터가 필요한 구성으로, 독립 실행 패키지 전체는 포함하지 않는다. 주행 지표는 팀 발표 결과이며 발췌 모듈만으로 재현한 값이 아니다.
