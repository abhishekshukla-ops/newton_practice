import pandas as pd
import numpy as np
x0 = 10.0
x = x0
x_new = 0.0
epsilon = 1e-5
it_threshold = 1e+4

def func_x(x):
    res = x**3 - x**2 - 1
    return res

def func_x_1(x, epsilon = epsilon):
    res = (func_x(x+epsilon) - func_x(x))/epsilon
    return res

def func_x_2(x, epsilon = epsilon):
    res = (func_x_1(x+epsilon) - func_x_1(x))/epsilon
    return res

fx_1 = 0
fx_2 = 0

diff = 100
diff_threshold = 1e-5

def optimize(func_x = func_x, func_x_1 = func_x_1, func_x_2 = func_x_2, x = x0, epsilon = epsilon, diff_threshold = diff_threshold):
    diff = diff_threshold + 1
    i = 0
    while(diff > diff_threshold):
        fx = func_x(x)
        fx_1 = func_x_1(x, epsilon)
        fx_2 = func_x_2(x, epsilon)
        x_new = x-(fx_1/fx_2)
        diff = abs(x-x_new)
        # if(i%10 == 0):
        #     print("Iteration #"+ str(i+1))
        #     print(x)
        #     print("f(x):", fx)
        #     print("f'(x):", fx_1)
        #     print("f''(x):", fx_2)
        #     print("x_new:", x_new)
        #     print("diff", diff)
        i += 1
        if(i >= it_threshold):
            print('Optimization exceeded ', i)
            break
    return x_new


x = optimize (func_x, func_x_1, func_x_2, x, epsilon)


print("optimized value of x", x)
