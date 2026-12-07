# KANT Physical AI 5강 실습

자기 노트북에서 실습합니다. Windows는 WSL Ubuntu 터미널, Mac은 터미널 앱에서 아래 명령을 한 줄씩 입력합니다. VS Code에는 Python과 Jupyter 확장이 있어야 합니다(WSL이면 WSL 쪽에 설치).

## 설치

```bash
cd ~
git clone https://github.com/WOULDU-pres/kant-l5.git
cd kant-l5
python3 -m venv .venv
source .venv/bin/activate
pip install --no-index --find-links ./wheels kantlab
python -m pip install ipykernel numpy matplotlib
pip freeze > requirements.txt
code .
```

- `python3 --version`이 3.12가 아니면 Mac은 `brew install python@3.12`로 설치하고 `python3.12 -m venv .venv`로 만듭니다.
- Ubuntu에서 `ensurepip is not available`이 나오면 `sudo apt install -y python3.12-venv`를 실행하고 `rm -rf .venv` 뒤 다시 만듭니다.

## 커널 선택

`M01.ipynb`를 열고 오른쪽 위 Select Kernel → Python Environments... → `.venv (Python 3.12.x)`를 고릅니다. 목록에 없으면 F1 → Developer: Reload Window를 실행한 뒤 다시 고릅니다.

## 3D 화면

셀에서 `TurtleBot(...)`이나 `RaspberryPi()`를 만들면 출력에 `kantlab: 3D 화면 http://127.0.0.1:...` 링크가 나옵니다. 내 컴퓨터 브라우저에서 엽니다.

## lab 함수

| 코드 | 하는 일 |
|---|---|
| `from kantlab import lab` | lab 함수 불러오기 |
| `lab.start("5")` | 처음 한 번 실행하고 VS Code 위쪽 입력 칸에 채점용 이름을 넣습니다 |
| `lab.show("M02")` | 문제 카드와 공개 세계를 띄웁니다 |
| `lab.check("M02", solve)` | 공개 세계와 숨은 세계에서 답을 판정합니다 |

## 문제

순서: M01 → M02 → 게임 G01~G08 → M03 → … → M12. 도전 과제 C01~C14는 관련 미션 뒤에 골라서 풉니다.

게임은 터틀봇으로 상자를 집어 배송지에 옮기는 단계입니다. 시작 셀의 숫자나 코드를 바꿔 실행하고, 마지막 줄 `lab.check("G01")`로 결과를 확인합니다.

G09~G16은 집 맵(원룸, 거실과 주방, 아이 방)에서 합니다. 로봇은 `bot.go_to(x, y)`로 가구를 피해 스스로 길을 찾고, 여러분은 tuple, dict, set, 함수, 모듈, 클래스, 상속, 매직 메서드로 배달 계획을 짭니다. 3D 화면 왼쪽 위의 3인칭, 위에서, 전체 보기 버튼으로 시점을 바꿉니다.

## 6강 NumPy 게임

`l6` 폴더의 N01~N06을 순서대로 풉니다. 교안의 한 부가 끝날 때마다 그 부의 게임을 엽니다.

| 번호 | 제목 | 교안 | 맵 |
|---|---|---|---|
| N01 | 정밀 배송 | 1부 배열과 벡터 연산 | 연습 바닥 |
| N02 | 검사대 배송 | 2부 배열의 구조 | 원룸 |
| N03 | 갈림길 탐색 | 3부 배열의 선택 | 거실과 주방 |
| N04 | 안전 정차 | 4부 조건과 데이터 선별 | 빨래하는 집 |
| N05 | 스마트 수거 | 5부 배열의 확장과 좌표 계산 | 84㎡ 아파트 |
| N06 | 집 안전 순찰 | 6부 로봇 센서 데이터 처리 | 아이 방 |

노트북의 준비 셀(맨 위 코드 셀)을 먼저 실행합니다. 시작 셀은 TODO를 채우기 전에는 `NotImplementedError: TODO`에서 멈춥니다. TODO를 채우고 다시 실행하면 마지막 줄 `lab.check("N01")`이 결과와 별을 보여 줍니다.

## 업데이트

이미 받은 폴더를 새 판으로 바꿀 때는 터미널에서 실행합니다.

```bash
curl -fsSL https://kant-robot.vercel.app/lab/5/update.sh | bash
```

## C01 진단 커널

C01을 풀 때만 만듭니다. 터미널에서 실행합니다.

```bash
python3 -m venv ~/.kant-c01-wrong
~/.kant-c01-wrong/bin/python -m pip install ipykernel
~/.kant-c01-wrong/bin/python -m ipykernel install --user --name kant-c01-wrong --display-name "Python (kant-c01-wrong)"
```

C01.ipynb에서 Select Kernel → Jupyter Kernel... → `Python (kant-c01-wrong)`을 고릅니다.
