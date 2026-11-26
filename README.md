# CSV 성적 데이터 검증 프로그램

## 무엇을 하나요? (What)
CSV 파일에서 학생 이름과 점수를 읽어 유효한 데이터와 잘못된 데이터를 구분하는 프로그램입니다.

## 왜 만들었나요? (Why)
CSV 데이터에는 빈 값, 잘못된 점수, 범위를 벗어난 점수 등이 포함될 수 있습니다. 이러한 데이터를 확인하고 오류 없이 처리하기 위해 만들었습니다.

## 어떻게 실행하나요? (How)
Python과 pytest가 필요합니다.
설치: py -m pip install pytest pytest-cov
실행: py -m pytest -v

## 어떻게 테스트하나요?
실행 명령어:
py -m pytest -v

전체 테스트 결과: 23개 중 21개 통과, 2개 실패
실패한 2개 테스트는 bug3_logic.py의 find_max 함수가 마지막 원소를 확인하지 못하는 오류를 발견한 것입니다.

코드 커버리지 실행:
py -m pytest test_load_scores.py test_ai_A.py test_ai_B.py --cov=load_scores --cov-report=term-missing

코드 커버리지 결과: 78%, 18개 테스트 통과

## 파일 구성
| 파일 | 역할 |
| --- | --- |
| load_scores.py | CSV 데이터 읽기 및 검증 |
| scores.csv | 정상 데이터 |
| empty.csv | 빈 데이터 |
| weird.csv | 비정상 데이터 |
| bug3_logic.py | 논리 오류 확인용 코드 |
| test_load_scores.py | 기본 기능 테스트 |
| test_ai_A.py | AI 테스트 A |
| test_ai_B.py | AI 테스트 B |
| test_ai_bug.py | 논리 오류 검증 테스트 |
| prompts.txt | 프롬프트 기록 |
| README.md | 프로젝트 설명 문서 |

## 만든 사람 및 AI 활용
- 만든 사람: (본인 이름 입력)
- AI 활용: 테스트 코드 작성과 오류 분석에 활용했습니다.
- 직접 판단한 점: 테스트를 실행하고 결과를 확인했으며, 마지막 원소를 확인하지 못하는 논리 오류를 발견했습니다.

## 라이선스
MIT License
