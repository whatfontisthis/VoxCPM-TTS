# VoxCPM 음성 합성 사용 가이드

스크립트(글)를 자연스러운 사람 목소리로 바꿔주는 TTS(Text-to-Speech) 도구입니다.
OpenBMB의 **VoxCPM2** 모델을 로컬 PC에서 직접 돌립니다. (클라우드 X, 인터넷 전송 X — 내 컴퓨터 안에서 처리)

---

## 1. 어떻게 작동하나요? (큰 그림)

```
  글(텍스트)  ──▶  VoxCPM2 AI 모델  ──▶  음성 파일(.wav)
                   (내 PC의 GPU에서 실행)
```

- **입력**: 읽어줄 문장 (한국어·영어 등 30개 언어 지원)
- **처리**: AI가 글을 듣고 발음·억양·감정을 만들어 음성 파형을 생성
- **출력**: `.wav` 오디오 파일 (48kHz 고음질)

목소리를 정하는 **3가지 방식**:

| 모드 | 설명 | 쓰는 경우 |
|------|------|-----------|
| **기본 목소리** | 모델 기본 목소리로 바로 생성 | 빠르게 결과만 필요할 때 |
| **목소리 디자인** | "차분한 30대 여성, 친근한 톤"처럼 글로 묘사 | 원하는 캐릭터 목소리를 만들 때 |
| **목소리 클로닝** | 참조 녹음(30초~1분)을 주면 그 목소리로 생성 | 내 목소리 / 특정 성우 톤 유지 |

> 참고: 처음 실행할 때 모델 파일(수 GB)을 자동으로 한 번 내려받습니다. 이후엔 바로 실행됩니다.

---

## 2. 설치

### 공통 준비물
- **Python 3.10 ~ 3.12** (⚠️ 3.13 이상은 아직 미지원)
- 디스크 여유 공간 약 10GB (모델 + 라이브러리)

설치는 "가상환경(venv)"이라는 격리된 공간에 하는 걸 권장합니다. 시스템 Python을 건드리지 않아 깔끔합니다.

---

### 🪟 Windows (NVIDIA GPU)

```powershell
# 1) 가상환경 만들기 (Python 3.12 기준)
py -3.12 -m venv .venv-voxcpm

# 2) 가상환경 켜기  (켜지면 프롬프트 앞에 (.venv-voxcpm) 표시됨)
.\.venv-voxcpm\Scripts\Activate.ps1

# 3) GPU용 PyTorch 먼저 설치 (RTX 40/50 시리즈는 cu128 권장)
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu128

# 4) VoxCPM 설치
pip install voxcpm
```

> GPU가 없거나 NVIDIA가 아니면 3번을 `pip install torch torchaudio`로 바꿔도 되지만, 속도가 많이 느립니다.

---

### 🍎 Mac (Apple Silicon: M1~M4)

```bash
# 1) 가상환경 만들기
python3.12 -m venv .venv-voxcpm

# 2) 가상환경 켜기
source .venv-voxcpm/bin/activate

# 3) PyTorch + VoxCPM 설치 (Mac은 기본 torch면 충분)
pip install torch torchaudio
pip install voxcpm
```

> Mac에는 NVIDIA CUDA가 없어 Apple GPU(MPS) 또는 CPU로 돌아갑니다. 동작은 하지만 NVIDIA GPU보다 느립니다. 짧은 문장 테스트엔 충분합니다.

---

## 3. 사용법

설치 후 가상환경을 켠 상태에서 아래 3가지 중 편한 방법을 쓰면 됩니다.

### 방법 A. 웹 화면으로 쓰기 (가장 쉬움) 🌐

브라우저에서 클릭으로 사용합니다. **이것저것 들어보며 목소리를 정할 때 최고.**
웹 화면(`app.py`)은 OpenBMB 공식 저장소에 들어 있으니 먼저 내려받습니다.

```bash
git clone https://github.com/OpenBMB/VoxCPM.git
cd VoxCPM
python app.py --port 8808
```

실행 후 브라우저에서 **http://localhost:8808** 접속 → 텍스트 입력 → 생성 → 바로 재생/다운로드.

### 방법 B. 명령어 한 줄로 쓰기 (CLI) ⌨️

코드 없이 파일 하나만 빠르게 뽑을 때.

```bash
# 기본/디자인 생성
voxcpm design --text "안녕하세요, 오늘 영상 시작합니다." --output intro.wav

# 내 목소리로 클로닝
voxcpm clone --text "구독과 좋아요 부탁드려요." --reference-audio my_voice.wav --output outro.wav
```

### 방법 C. 파이썬 코드로 쓰기 (자동화·대량 생산) 🐍

대본 여러 개를 한 번에 처리하거나, 다른 프로그램에 연결할 때.

```python
from voxcpm import VoxCPM
import soundfile as sf

model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)

wav = model.generate(
    text="여기에 읽어줄 대본을 넣으세요.",
    cfg_value=2.0,          # 지시 충실도 (높을수록 톤 지시를 강하게 따름)
    inference_timesteps=10, # 높이면 품질↑, 낮추면 속도↑
)
sf.write("output.wav", wav, model.tts_model.sample_rate)
```

---

## 4. 어떤 방법을 쓸까?

| 상황 | 추천 |
|------|------|
| 처음이라 그냥 들어보고 싶다 | **A. 웹 화면** |
| 파일 하나 빨리 만들고 싶다 | **B. CLI** |
| 대본 수십 개를 한꺼번에, 같은 목소리로 | **C. 파이썬 코드** |

> 제작자 팁: **웹 화면(A)으로 목소리·설정을 정한 다음, 그 설정값을 파이썬 코드(C)에 넣어 대량 생산**하는 조합이 가장 효율적입니다.

---

## 5. 자주 묻는 것

- **인터넷 필요한가요?** → 최초 모델 다운로드 때만 필요. 이후엔 오프라인으로도 작동합니다.
- **느려요** → GPU(NVIDIA)에서 돌고 있는지 확인하세요. CPU면 많이 느립니다.
- **빨간 에러 `ConnectionResetError [WinError 10054]`** → 무해한 경고입니다. 브라우저 연결이 끊길 때 나는 잡음으로, 음성 생성과 무관합니다.
- **목소리가 매번 다르다** → 클로닝 모드로 같은 참조 음성을 쓰면 일관됩니다.

---

## 참고 링크
- GitHub: https://github.com/OpenBMB/VoxCPM
- 모델(HuggingFace): https://huggingface.co/openbmb/VoxCPM2
- 공식 문서: https://voxcpm.readthedocs.io
