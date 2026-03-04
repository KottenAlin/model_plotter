import numpy as np
from scipy.optimize import curve_fit

# Your data
cost = np.array([0.5, 1.2, 1.65, 1.35, 0.60, 1.10, 0.69, 0.26, 0.20])
speed = np.array([40, 65, 69, 65, 55, 144, 126, 284, 145])
intel = np.array([42, 47, 50, 45, 42, 42, 37, 33, 30])
params = np.array([650, 950, 750, 400, 230, 122, 35, 120, 330])
Tokens = np.array([60, 90, 110, 86, 56, 91, 95, 80, 97])
resonse_time = np.array([80,  38, 36, 40, 60, 20, 22, 10, 18])

# Define a linear function: params = a*cost + b/speed + d


def model(X, a, b, c):

    cost, speed = X
    return a * cost + b / speed**2 + c


# Fit the function
popt, _ = curve_fit(model, (cost, speed), params, p0=[1, 100, 100], maxfev=500000)


# popt contains the best-fit parameters: a, c
print("Fitted parameters:", popt)

# Example: predict params for new data
new_cost = 5
new_speed = 70
predicted_params = model((np.array([new_cost]), np.array(
    [new_speed])), *popt)
print("Predicted params:", predicted_params[0])


# Second model: fit tokens and params to intelligence
def model2(X, a, b, c, d, p1, p2):
    tokens, params_val = X
    return a * tokens**p1 + b / params_val**p2 + c * d


# Fit the second function
popt2, _ = curve_fit(model2, (Tokens, params), intel, p0=[1, 1, 40, 0.1, 0.1, 0.1], maxfev=50000)

# popt2 contains the best-fit parameters: a, b, c, d, p1, p2
print("Fitted parameters (model2):", popt2)

# Example: predict intel for new data using model2
new_tokens = 20
new_params = 1500
predicted_intel = model2((np.array([new_tokens]), np.array(
    [new_params])), *popt2)
print("Predicted intel (model2):", predicted_intel[0])
