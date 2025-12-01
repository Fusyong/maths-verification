""" validate equations
"""
# %%
import re
# 多行等式，一式一行
# 2的3次方写作2**3
# 比值要注意加括号以标明运算顺序
TEXT = """
7350×160=1176000
π×2**2=12.56
π×3**2=12.56
"""

MY_MAP = [
    ('×',   '*'),
    ('÷',   "/"),
    ('∶',   "/"),
    ('%',  '/100'),
    ('（',  '('),
    ('）',  ')'),
    ('［',  '('),
    ('］',  ')'),
    ('[',  '('),
    (']',  ')'),
    ('π',  '3.14'),
    ]


def replace_chars(text, char_map):
    """ Replace characters"""
    for old, new in char_map:
        text = text.replace(old, new)
    return text

def validate_equation(equation):
    """ Validate"""
    sides = re.split('=|≈', equation)
    if len(sides) != 2:
        return False
    left, right = sides
    v_left = eval(left)
    v_right = eval(right)
    try:
        return abs(v_left - v_right) < 1e-6, v_left, v_right  # 使用小误差范围来处理浮点数精度问题
    except:
        return False, v_left, v_right

# 替换字符
REPLACED_TEXT = replace_chars(TEXT, MY_MAP)

# 处理每一行并验证等式
lines = [line.strip() for line in REPLACED_TEXT.split("\n") if line.strip()]
for line in lines:
    is_valid = validate_equation(line)
    print(f"Equation: {line}")
    print(f"{is_valid}\n")

# %%
