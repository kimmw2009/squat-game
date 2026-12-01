# FacePass — 얼굴 인식 출입 확인 시스템
김민우

## 무엇을 만들었나

HuskyLens 얼굴 인식 센서를 이용해 등록된 얼굴과 등록되지 않은 얼굴을 구분하고, OLED 화면과 RGB LED로 출입 가능 여부를 표시하는 시스템을 만들었다.

## 어떤 부품으로

- 라즈베리파이 피코 2 W
- HuskyLens 얼굴 인식 센서
- OLED 디스플레이
- WS2813 RGB LED

## 어떻게 연결했나

| 부품 | 피코 핀 |
|---|---|
| HuskyLens SDA | GP6 |
| HuskyLens SCL | GP7 |
| OLED SDA | GP8 |
| OLED SCL | GP9 |
| RGB LED | GP16 |

## 어떻게 작동하나

1. HuskyLens가 사람의 얼굴을 인식한다.
2. 인식된 얼굴의 ID를 확인한다.
3. 등록된 얼굴이면 초록색 LED가 켜지고 OLED에 `OPEN`이 표시된다.
4. 미등록 얼굴이거나 인식되지 않으면 빨간색 LED가 켜지고 OLED에 `CLOSE`가 표시된다.
5. 얼굴 인식 결과에 따라 LED와 OLED가 계속 업데이트된다.

## 자세한 과정

HuskyLens의 I2C 통신 오류와 OLED 연결 문제 등 프로젝트를 진행하면서 발생한 오류와 해결 과정은 LOG.md에 정리했다.
