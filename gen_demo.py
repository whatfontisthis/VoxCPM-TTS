"""VoxCPM2 첫 음성 생성 테스트.
처음 실행 시 HuggingFace에서 openbmb/VoxCPM2 모델(수 GB)을 자동 다운로드합니다.
"""
import time
import soundfile as sf
from voxcpm import VoxCPM

print("[1/3] 모델 로드 중 (첫 실행은 다운로드 때문에 오래 걸립니다)...", flush=True)
t0 = time.time()
model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
print(f"    로드 완료 ({time.time()-t0:.1f}s)", flush=True)

text = "안녕하세요. 이것은 복스 씨피엠 투로 생성한 첫 번째 음성 테스트입니다."
print(f"[2/3] 음성 합성 중: {text}", flush=True)
t1 = time.time()
wav = model.generate(text=text, cfg_value=2.0, inference_timesteps=10)
print(f"    합성 완료 ({time.time()-t1:.1f}s)", flush=True)

out = "demo.wav"
sf.write(out, wav, model.tts_model.sample_rate)
print(f"[3/3] 저장 완료 -> {out}  (sample_rate={model.tts_model.sample_rate})", flush=True)
