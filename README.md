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
| `lab.check("M02", solve)` | 공개 세계와 숨은 세계에서 답을 판정하고 결과를 강사 화면으로 보냅니다 |

## 문제

정규 미션 M01~M12, 도전 과제 C01~C14. M01부터 순서대로 엽니다.

## C01 진단 커널

C01을 풀 때만 만듭니다. 터미널에서 실행합니다.

```bash
python3 -m venv ~/.kant-c01-wrong
~/.kant-c01-wrong/bin/python -m pip install ipykernel
~/.kant-c01-wrong/bin/python -m ipykernel install --user --name kant-c01-wrong --display-name "Python (kant-c01-wrong)"
```

C01.ipynb에서 Select Kernel → Jupyter Kernel... → `Python (kant-c01-wrong)`을 고릅니다.
