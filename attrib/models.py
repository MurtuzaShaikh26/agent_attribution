"""Model registry: resolved Fireworks IDs and prices (USD per 1M tokens)."""
B = "accounts/fireworks/models/"
# name: (id, uncached, cached, output, role)
MODELS = {
    "kimi-k3.1-pro":  (B+"kimi-k3p1-pro",        2.00, 0.20,  10.00, "test,untouched"),
    "muse-spark-open":(B+"muse-spark-open",      1.25, 0.15,  4.25,  "test,fix,untouched"),
    "qwen-4-max":     (B+"qwen4-max",            1.50, 0.075, 4.50,  "pilot,test,fix,S5,strong"),
    "nemotron-3-ultra":(B+"nemotron-3-ultra-nvfp4",0.60,0.12,  2.40,  "test,fix,untouched"),
    "minimax-m3":     (B+"minimax-m3",           0.30, 0.06,  1.20,  "pilot,test,fix,judge"),
    "deepseek-v4.1-flash":(B+"deepseek-v4p1-flash",0.30,0.006, 1.20,  "pilot,dev,S5,judge"),
    "glm-5.3-flash":  (B+"glm-5p3-flash",        0.15, 0.03,  0.50,  "dev,judge,generator"),
    "hy4-flash":      (B+"hy4-flash",            0.07, 0.003, 0.281, "test,fix,untouched"),
    # G9 register rater only (family distinct from all subjects/generators). Price conservatively assumed; see D15.
    # strong reader when subject is Qwen; price not in section-4 table -> conservatively assumed at Qwen 4 Max level (D26)
    "glm-5.3":        (B+"glm-5p3",              1.50, 0.075, 4.50,  "strong-reader"),
    "inkling-2-mini": (B+"inkling-2-mini",       0.50, 0.50,  2.00,  "rater"),
}
UNTOUCHED = ["kimi-k3.1-pro", "muse-spark-open", "nemotron-3-ultra", "hy4-flash"]
BASE_URL = "https://api.fireworks.ai/inference/v1"

def cost_usd(name, prompt_tokens, completion_tokens, cached_tokens=0):
    _, u, c, o, _ = MODELS[name]
    return ((prompt_tokens - cached_tokens) * u + cached_tokens * c + completion_tokens * o) / 1e6
