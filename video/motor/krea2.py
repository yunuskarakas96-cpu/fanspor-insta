import json, sys, time, urllib.request, os
API = "http://127.0.0.1:8188"

def wf(s):
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "krea2_raw_bf16.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": "krea2_turbo_lora_rank_64_bf16.safetensors", "strength_model": s.get("lora", 1.0)}},
        "3": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_4b_bf16.safetensors", "type": "krea2", "device": "default"}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["3", 0], "text": s["prompt"]}},
        "5": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["4", 0]}},
        "6": {"class_type": "EmptyLatentImage", "inputs": {"width": s.get("w", 896), "height": s.get("h", 1600), "batch_size": 1}},
        "7": {"class_type": "KSampler", "inputs": {"model": ["2", 0], "seed": s["seed"], "steps": s.get("steps", 8), "cfg": 1.0,
              "sampler_name": s.get("sampler", "er_sde"), "scheduler": "simple", "positive": ["4", 0], "negative": ["5", 0],
              "latent_image": ["6", 0], "denoise": 1.0}},
        "8": {"class_type": "VAELoader", "inputs": {"vae_name": s.get("vae", "qwen_image_vae.safetensors")}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["7", 0], "vae": ["8", 0]}},
        "10": {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": "mc/" + s["name"]}},
    }

shots = json.load(open(sys.argv[1]))
only = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
for s in shots:
    if only and s["name"] not in only:
        continue
    t = time.time()
    try:
        r = urllib.request.urlopen(urllib.request.Request(API + "/prompt", json.dumps({"prompt": wf(s)}).encode(), {"Content-Type": "application/json"}))
    except urllib.error.HTTPError as e:
        print(s["name"], "ERR", e.read().decode()[:1500], flush=True); continue
    pid = json.loads(r.read())["prompt_id"]
    while True:
        time.sleep(1)
        h = json.loads(urllib.request.urlopen(f"{API}/history/{pid}").read())
        if pid in h:
            st = h[pid].get("status", {})
            print(s["name"], st.get("status_str"), round(time.time() - t, 1), flush=True)
            if st.get("status_str") != "success":
                print(json.dumps(st)[:1500], flush=True)
            break
print("ALL DONE", flush=True)
