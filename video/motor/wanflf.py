# Wan 2.2 ilk kare -> son kare canlandırma (3 aşamalı örnekleme: ilk adımlar tam kalite, sonra hızlı)
import json, sys, time, urllib.request, os
API = "http://127.0.0.1:8188"
NEG = ("static, frozen, still image, slideshow, morphing, warping, melting, extra limbs, extra fingers, extra legs, "
       "deformed hands, deformed feet, two balls, duplicate ball, ball passing through post, blurry, low quality, "
       "jpeg artifacts, flicker, text, watermark, logo, stripes on boots")
L = "lightx2v_I2V_14B_480p_cfg_step_distill_rank128_bf16.safetensors"

def wf(s):
    st = s.get("steps", 10); k1 = s.get("k1", 3); k2 = s.get("k2", 5)
    W = {
      "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_i2v_high_noise_14B_fp16.safetensors", "weight_dtype": "fp8_e4m3fn"}},
      "2": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_i2v_low_noise_14B_fp16.safetensors", "weight_dtype": "fp8_e4m3fn"}},
      "3": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": L, "strength_model": 2.0}},
      "4": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["2", 0], "lora_name": L, "strength_model": 1.2}},
      "5": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["1", 0], "shift": 8.0}},
      "6": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["3", 0], "shift": 8.0}},
      "7": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["4", 0], "shift": 8.0}},
      "8": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan", "device": "default"}},
      "9": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["8", 0], "text": s["prompt"]}},
      "10": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["8", 0], "text": NEG}},
      "11": {"class_type": "VAELoader", "inputs": {"vae_name": "wan_2.1_vae.safetensors"}},
      "12": {"class_type": "LoadImage", "inputs": {"image": s["a"]}},
      "14": ({"class_type": "WanFirstLastFrameToVideo", "inputs": {"positive": ["9", 0], "negative": ["10", 0], "vae": ["11", 0],
             "start_image": ["12", 0], "end_image": ["13", 0], "width": s.get("w", 720), "height": s.get("h", 1280),
             "length": s.get("frames", 81), "batch_size": 1}} if s.get("b") else
             {"class_type": "WanImageToVideo", "inputs": {"positive": ["9", 0], "negative": ["10", 0], "vae": ["11", 0],
             "start_image": ["12", 0], "width": s.get("w", 720), "height": s.get("h", 1280),
             "length": s.get("frames", 81), "batch_size": 1}}),
      "15": {"class_type": "KSamplerAdvanced", "inputs": {"model": ["5", 0], "add_noise": "enable", "noise_seed": s["seed"], "steps": st, "cfg": 3.5,
             "sampler_name": "euler", "scheduler": "simple", "positive": ["14", 0], "negative": ["14", 1], "latent_image": ["14", 2],
             "start_at_step": 0, "end_at_step": k1, "return_with_leftover_noise": "enable"}},
      "16": {"class_type": "KSamplerAdvanced", "inputs": {"model": ["6", 0], "add_noise": "disable", "noise_seed": s["seed"], "steps": st, "cfg": 1.0,
             "sampler_name": "euler", "scheduler": "simple", "positive": ["14", 0], "negative": ["14", 1], "latent_image": ["15", 0],
             "start_at_step": k1, "end_at_step": k2, "return_with_leftover_noise": "enable"}},
      "17": {"class_type": "KSamplerAdvanced", "inputs": {"model": ["7", 0], "add_noise": "disable", "noise_seed": s["seed"], "steps": st, "cfg": 1.0,
             "sampler_name": "euler", "scheduler": "simple", "positive": ["14", 0], "negative": ["14", 1], "latent_image": ["16", 0],
             "start_at_step": k2, "end_at_step": 10000, "return_with_leftover_noise": "disable"}},
      "18": {"class_type": "VAEDecode", "inputs": {"samples": ["17", 0], "vae": ["11", 0]}},
      "19": {"class_type": "RIFE VFI", "inputs": {"frames": ["18", 0], "ckpt_name": "rife47.pth", "clear_cache_after_n_frames": 10, "multiplier": 2,
             "fast_mode": True, "ensemble": True, "scale_factor": 1.0, "dtype": "float16", "torch_compile": False, "batch_size": 4}},
      "20": {"class_type": "VHS_VideoCombine", "inputs": {"images": ["19", 0], "frame_rate": 32, "loop_count": 0, "filename_prefix": "flf/" + s["name"],
             "format": "video/h264-mp4", "pix_fmt": "yuv420p", "crf": 12, "save_metadata": False, "pingpong": False, "save_output": True}},
    }
    if s.get("b"):
        W["13"] = {"class_type": "LoadImage", "inputs": {"image": s["b"]}}
    return W

shots = json.load(open(sys.argv[1]))
only = set(sys.argv[2].split(",")) if len(sys.argv) > 2 and sys.argv[2] else None
for s in shots:
    if only and s["name"] not in only:
        continue
    t = time.time()
    try:
        r = urllib.request.urlopen(urllib.request.Request(API + "/prompt", json.dumps({"prompt": wf(s)}).encode(), {"Content-Type": "application/json"}))
    except urllib.error.HTTPError as e:
        print(s["name"], "ERR", e.read().decode()[:2000], flush=True); continue
    pid = json.loads(r.read())["prompt_id"]
    while True:
        time.sleep(5)
        h = json.loads(urllib.request.urlopen(f"{API}/history/{pid}").read())
        if pid in h:
            st = h[pid].get("status", {})
            print(s["name"], st.get("status_str"), round(time.time() - t), flush=True)
            if st.get("status_str") != "success":
                print(json.dumps(st)[:2000], flush=True)
            break
print("ALL DONE", flush=True)
