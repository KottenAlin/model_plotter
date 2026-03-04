import math
import numpy as np
import os



models = [
    {"name": "GPT_oss_120", "speed": 284, "cost": 0.30, "tokens": 80},
    {"name": "GPT_5.2", "speed": 62, "cost": 5, "tokens": 80},
    {"name": "Opus_4.6", "speed": 40, "cost": 10, "tokens": 15},
    {"name": "Deepseek_v3.2", "speed": 35, "cost": 0.35, "tokens": 61},
    {"name": "Kimi_k2.5", "speed": 60, "cost": 1.2, "tokens": 100},
    {"name": "GLM_5", "speed": 69, "cost": 1.65, "tokens": 110},
    {"name": "Qwen_3.5", "speed": 65, "cost": 1.35, "tokens": 91},
    {"name": "Minimax_m2.5", "speed": 50, "cost": 0.53, "tokens": 56},
    {"name": "MIMo_v2", "speed": 152, "cost": 0.15, "tokens": 91},
    {"name": "Grook_4.1", "speed": 126, "cost": 0.28, "tokens": 53},
]

def predict_params(cost, speed, a=4000):
    params = a * (cost / math.sqrt(speed))
    print(f"Predicted params: {params:.1f}b parameters")
    return params





def predict_intel(tokens, params, a=3.6):
    intel = a * np.log10(tokens + 20) * np.log(params + 1)
    print(f"Predicted intel: {intel:.1f} (arbitrary units)")
    return intel


def predict_response_time(tokens, speed, a=40):
    response_time = a*(tokens / speed)
    print(f"Predicted response time: {response_time:.1f}s")
    return response_time

print(40*"-")

while True:

    for i, model in enumerate(models):
        print(f"{i+1}. {model['name']}")
    try:
        input_index = int(input("Select a model by number (press 0 to exit): ")) - 1
    except ValueError:
        print("Closing program.")
        break
    if input_index < 0:
        break
    Current_model = models[input_index]

    tokens = Current_model['tokens']
    cost = Current_model['cost']
    speed = Current_model['speed']
    print (40*"-")
    print(f"Selected model: {Current_model['name']} with cost {cost}, speed {speed}, and tokens {tokens}")
    print(40*"-")


    predict_intel(tokens, predict_params(cost, speed))
    predict_response_time(tokens, speed)

    print(40*"-")
    input("Press Enter to continue...")
    os.system('cls' if os.name == 'nt' else 'clear')