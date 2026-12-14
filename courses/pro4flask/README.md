# Flask

[전체 실습](../README.md)　 /　 [05 Web](https://app.notion.com/p/348901a9dc9d8125a59cc4e44d84cc1c)

실습 제목을 누르면 코드가 열린다. 오른쪽에는 정리 전 파일 경로를 표시했다.

각 폴더의 app.py에서 라우팅을 확인하고 templates와 static에서 연결된 화면과 동작을 확인한다.

## fpro1　/　Flask 첫 서버 실행

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [Flask 첫 서버 실행](fpro1/app.py) | [Flask 기본 구조](https://app.notion.com/p/348901a9dc9d815bab09c5bf77009d50) | `fpro1/app.py` |

## fpro2　/　요청 정보와 라우팅

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [요청 정보와 라우팅](fpro2/app.py) | — | `fpro2/app.py` |

## fpro3　/　템플릿에 변수 전달

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [템플릿에 변수 전달](fpro3/app.py) | [Routing](https://app.notion.com/p/348901a9dc9d81849e14e6735644c9eb) | `fpro3/app.py` |
| [인사 변수 출력](fpro3/templates/hello.html) | — | `fpro3/templates/hello.html` |
| [인사 화면 이동](fpro3/templates/home.html) | — | `fpro3/templates/home.html` |
| [이미지 출력 화면](fpro3/templates/my.html) | — | `fpro3/templates/my.html` |

## fpro4　/　Jinja 템플릿 라우팅

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [Jinja 템플릿 라우팅](fpro4/app.py) | — | `fpro4/app.py` |
| [공통 레이아웃](fpro4/templates/base.html) | — | `fpro4/templates/base.html` |
| [조건문 템플릿](fpro4/templates/condition.html) | — | `fpro4/templates/condition.html` |
| [필터 템플릿](fpro4/templates/filter.html) | — | `fpro4/templates/filter.html` |
| [Jinja 예제 목록](fpro4/templates/index.html) | — | `fpro4/templates/index.html` |
| [반복문 템플릿](fpro4/templates/loop.html) | [Jinja2 Template](https://app.notion.com/p/348901a9dc9d81bd8553c4ea8f251352) | `fpro4/templates/loop.html` |

## fpro5getpost　/　GET과 POST 요청 비교

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [GET과 POST 요청 비교](fpro5getpost/app.py) | [GET / POST](https://app.notion.com/p/348901a9dc9d81d28c59f969ea240b06) / [request](https://app.notion.com/p/348901a9dc9d81788045d2d23e76ada8) | `fpro5getpost/app.py` |
| [GET 입력 폼](fpro5getpost/templates/get_form.html) | — | `fpro5getpost/templates/get_form.html` |
| [GET 응답 결과](fpro5getpost/templates/get_result.html) | — | `fpro5getpost/templates/get_result.html` |
| [POST 입력 폼](fpro5getpost/templates/post_form.html) | — | `fpro5getpost/templates/post_form.html` |
| [POST 응답 결과](fpro5getpost/templates/post_result.html) | — | `fpro5getpost/templates/post_result.html` |

## fpro6cookie　/　쿠키 저장과 읽기

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [쿠키 저장과 읽기](fpro6cookie/app.py) | — | `fpro6cookie/app.py` |

## fpro7cookie　/　로그인 쿠키 만료 관리

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [로그인 쿠키 만료 관리](fpro7cookie/app.py) | [Cookie](https://app.notion.com/p/348901a9dc9d8123b2d1dd672411e824) | `fpro7cookie/app.py` |
| [쿠키 로그인 상태](fpro7cookie/templates/index.html) | — | `fpro7cookie/templates/index.html` |
| [쿠키 로그인 폼](fpro7cookie/templates/login.html) | — | `fpro7cookie/templates/login.html` |

## fpro8session　/　세션 저장과 조회

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [세션 저장과 조회](fpro8session/app.py) | [Session](https://app.notion.com/p/348901a9dc9d815a9ce9d3931a61c902) | `fpro8session/app.py` |
| [세션 메인](fpro8session/templates/main.html) | — | `fpro8session/templates/main.html` |
| [선호 OS 선택](fpro8session/templates/setos.html) | — | `fpro8session/templates/setos.html` |
| [선호 OS 조회](fpro8session/templates/showos.html) | — | `fpro8session/templates/showos.html` |

## fpro9cart　/　세션 장바구니 처리

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [세션 장바구니 처리](fpro9cart/app.py) | [redirect / url\_for](https://app.notion.com/p/348901a9dc9d816ba237efc70c4e587e) | `fpro9cart/app.py` |
| [장바구니 공통 레이아웃](fpro9cart/templates/base.html) | — | `fpro9cart/templates/base.html` |
| [장바구니 목록](fpro9cart/templates/cart.html) | — | `fpro9cart/templates/cart.html` |
| [상품 목록](fpro9cart/templates/products.html) | — | `fpro9cart/templates/products.html` |

## fpro10db　/　MariaDB 상품 관리

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [MariaDB 상품 관리](fpro10db/app.py) | [Flask DB 연동](https://app.notion.com/p/348901a9dc9d80c9a5b8cf01e0c5b16c) / [Flask와 MariaDB 연동](https://app.notion.com/p/348901a9dc9d8111b355f4cd254f9c9e) | `fpro10db/app.py` |
| [상품 추가 입력 검증](fpro10db/static/validate_add.js) | — | `fpro10db/static/validate_add.js` |
| [상품 등록 폼](fpro10db/templates/form_add.html) | — | `fpro10db/templates/form_add.html` |
| [상품 수정 폼](fpro10db/templates/form_edit.html) | — | `fpro10db/templates/form_edit.html` |
| [상품 목록 조회](fpro10db/templates/list.html) | — | `fpro10db/templates/list.html` |

## fpro11login　/　직원 로그인과 고객 조회

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [직원 로그인과 고객 조회](fpro11login/app.py) | [Login](https://app.notion.com/p/348901a9dc9d81f7b4c1d40a9f708b69) | `fpro11login/app.py` |
| [담당 고객 목록](fpro11login/templates/gogek_list.html) | — | `fpro11login/templates/gogek_list.html` |
| [전체 직원 목록](fpro11login/templates/jikwonlist.html) | — | `fpro11login/templates/jikwonlist.html` |
| [직원 로그인 입력](fpro11login/templates/login.html) | — | `fpro11login/templates/login.html` |

## fpro12album　/　앨범과 사진 업로드

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [앨범과 사진 업로드](fpro12album/app.py) | — | `fpro12album/app.py` |
| [앨범 수정 폼](fpro12album/templates/album_eidt.html) | — | `fpro12album/templates/album_eidt.html` |
| [앨범 목록](fpro12album/templates/albums.html) | — | `fpro12album/templates/albums.html` |
| [사진 수정 폼](fpro12album/templates/photo_edit.html) | — | `fpro12album/templates/photo_edit.html` |
| [사진 목록과 썸네일](fpro12album/templates/photos.html) | — | `fpro12album/templates/photos.html` |

## fpro13rest　/　나이 검증과 JSON API

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [나이 검증과 JSON API](fpro13rest/app.py) | [JSON](https://app.notion.com/p/348901a9dc9d819ca2aaec1c39e4b94a) | `fpro13rest/app.py` |
| [REST 예제 스타일](fpro13rest/static/css/style.css) | — | `fpro13rest/static/css/style.css` |
| [REST 요청과 결과 표시](fpro13rest/static/js/app.js) | — | `fpro13rest/static/js/app.js` |
| [REST 입력 화면](fpro13rest/templates/index.html) | — | `fpro13rest/templates/index.html` |

## fpro14ajax　/　AJAX 상품 조회 서버

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [AJAX 상품 조회 서버](fpro14ajax/app.py) | — | `fpro14ajax/app.py` |
| [비동기 호출 메뉴](fpro14ajax/templates/main.html) | — | `fpro14ajax/templates/main.html` |
| [상품 조회 결과 화면 2](fpro14ajax/templates/show2.html) | — | `fpro14ajax/templates/show2.html` |
| [상품 조회 결과 화면 3](fpro14ajax/templates/show3.html) | — | `fpro14ajax/templates/show3.html` |

## fpro15crud　/　상품 CRUD 라우팅

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [상품 CRUD 라우팅](fpro15crud/app.py) | [CRUD](https://app.notion.com/p/348901a9dc9d81459e91db5800a3e1f3) | `fpro15crud/app.py` |
| [CRUD 데이터베이스 연결](fpro15crud/db.py) | — | `fpro15crud/db.py` |
| [CRUD 화면 이벤트](fpro15crud/static/js/myapp.js) | — | `fpro15crud/static/js/myapp.js` |
| [상품 CRUD 메인](fpro15crud/templates/index.html) | — | `fpro15crud/templates/index.html` |

## fpro16crud　/　JSON CRUD API

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [JSON CRUD API](fpro16crud/app.py) | — | `fpro16crud/app.py` |
| [JSON CRUD DB 연결](fpro16crud/db.py) | — | `fpro16crud/db.py` |
| [CRUD 버튼과 메시지 스타일](fpro16crud/static/css/style.css) | — | `fpro16crud/static/css/style.css` |
| [JSON CRUD 요청 처리](fpro16crud/static/js/app.js) | — | `fpro16crud/static/js/app.js` |
| [CRUD 템플릿 화면](fpro16crud/templates/index.html) | — | `fpro16crud/templates/index.html` |

## fpro17rest　/　직원과 부서 REST API

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [직원과 부서 REST API](fpro17rest/app.py) | [REST API](https://app.notion.com/p/348901a9dc9d81c199e0ea8ab360e384) | `fpro17rest/app.py` |
| [직원과 부서 DB 연결](fpro17rest/db.py) | — | `fpro17rest/db.py` |
| [직원과 부서 비동기 조회](fpro17rest/static/js/app.js) | — | `fpro17rest/static/js/app.js` |
| [인사 조회 화면](fpro17rest/templates/index.html) | — | `fpro17rest/templates/index.html` |

## fpro18db　/　인사 자료 조인 조회

| 실습 | 관련 노트 | 기존 경로 |
| --- | --- | --- |
| [인사 자료 조인 조회](fpro18db/app.py) | — | `fpro18db/app.py` |
| [직원과 부서 결과 표](fpro18db/templates/dbshow.html) | — | `fpro18db/templates/dbshow.html` |
| [인사 조회 메인](fpro18db/templates/index.html) | — | `fpro18db/templates/index.html` |
