""" 数学练习题验证
"""
# %% %% %% %% %% %% %% %% %% %% %% %% %% %% %% %%
from sympy import Eq, solve, solveset
from sympy.abc import *

P = 3.14

# X = "((62.8/PI/2)**2)*PI*2"
# expr = sympify(str_expr)
# y = expand(X)
# factor(x**3 - x**2 + x - 1)
# expr = x*y + x - 3 + 2*x**2 - z*x**2 + x**3
# collect(expr, x)
# cancel((x**2 + 2*x + 1)/(x**2 + x))
# apart(expr)
# sympy.solve(Eq(PI*r*r, 12.56),r)
# sympy.solveset(Eq(2*PI*r*9, 226.08),r)

# 解方程
# solveset([x+y-10,x*y-100],[x,y])
# solve([Eq(160/(160+40),x)],[x])

E =1/7+1/3+1/5-71/105

# x**2 + y**2 = z**2
# x + y + z = 12
# x * y = 12
solve(
    [Eq(x**2 + y**2, z**2),
     Eq(x + y + z, 12),
     Eq(x * y, 12)
    ],
    [x,y,z])


# %% %% %% %% %% %% %% %% %% %% %% %% %% %% %% %% %%

# %%
