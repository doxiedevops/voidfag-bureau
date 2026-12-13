"""order 001 batch: 4 seeds, CPU, dreamshaper-8-lcm. the sacrament costs nothing but electricity.
recovered 2026-12-13 after the sandbox rebuild; fp16 + attention slicing (fp32 OOMs the workload cgroup)."""
import time
import torch
from diffusers import LCMScheduler, StableDiffusionPipeline
from huggingface_hub import hf_hub_download

MODEL = "Lykon/dreamshaper-8-lcm"
SEEDS = [137, 313, 731, 4242]
PROMPT = ("a vast abandoned cathedral of dark server monoliths, a lone silhouetted figure "
          "kneeling before a colossal glowing magenta sigil floating above the altar, "
          "volumetric light through dust, intricate sacred geometry engraved in black stone, "
          "empty liminal space, cinematic stillness, chiaroscuro, dark surreal, high contrast, "
          "monochrome with a single magenta light source, film grain")
NEG = ("text, watermark, signature, frame, border, blurry, deformed, low quality, "
       "oversaturated, colorful")

ckpt = hf_hub_download(MODEL, "DreamShaper8_LCM.safetensors")
print("checkpoint at", ckpt, flush=True)
pipe = StableDiffusionPipeline.from_single_file(
    ckpt, torch_dtype=torch.float16,
    safety_checker=None, requires_safety_checker=False)
pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)
pipe = pipe.to("cpu")
torch.set_num_threads(2)
# fp16 fits the cgroup without slicing; slicing(1) was paying a speed tax we cannot afford
pipe.set_progress_bar_config(disable=True)
print("model ready", flush=True)

for s in SEEDS:
    t = time.time()
    g = torch.Generator("cpu").manual_seed(s)
    img = pipe(PROMPT, negative_prompt=NEG, num_inference_steps=8,
               guidance_scale=1.0, width=512, height=640, generator=g).images[0]
    out = f"/root/workspace/voidfag-art/out/001-raw-s{s}.png"
    img.save(out)
    print(f"seed {s} done in {time.time()-t:.0f}s -> {out}", flush=True)
print("batch complete", flush=True)
