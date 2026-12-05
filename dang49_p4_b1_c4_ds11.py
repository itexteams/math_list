import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang49_p4_b1_c4_ds11(self):
    
    def format_term_first(coeff, var_str):
        if coeff == 1:
            return var_str
        elif coeff == -1:
            return "-" + var_str
        else:
            return f"{coeff}{var_str}"
    
    def format_term_next(coeff, var_str):
        if coeff == 0:
            return ""
        elif coeff == 1:
            return f" + {var_str}" if var_str else " + 1"
        elif coeff == -1:
            return f" - {var_str}" if var_str else " - 1"
        elif coeff > 0:
            return f" + {coeff}{var_str}"
        else:
            return f" - {abs(coeff)}{var_str}"
    
    # Khai báo biến
    
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Dạng bài: lim (cbrt(a*n^3 + b*n^2 + c*n + d) - k*n + e) với a = k^3 (k >= 1) để tạo dạng vô định vô cùng - vô cùng
        # (Lưu ý trong ảnh gốc gõ nhầm chỉ số căn thành 2 nhưng giải bằng nhân liên hợp bậc 3 nên là căn bậc 3)
        k = randint(1, 4)
        a = k ** 3
        b = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
        c = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
        d = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
        e = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
    
        # Biểu thức trong căn bậc 3: a*n^3 + b*n^2 + c*n + d
        rad_str = format_term_first(a, "n^3") + format_term_next(b, "n^2") + format_term_next(c, "n") + format_term_next(d, "")
        
        # Phần ngoài căn trong đề bài: - k*n + e
        out_str = format_term_next(-k, "n") + format_term_next(e, "")
        
        # Nhóm thành hiệu (A - B) với A = \sqrt[3]{rad_str} và B = (k*n - e)
        b_group_str = format_term_first(k, "n") + format_term_next(-e, "")
        
        # Biểu thức liên hợp bậc 3: A^2 + A*B + B^2
        # B^2 = (k*n - e)^2 = k^2*n^2 - 2*k*e*n + e^2
        b2_coef_n2 = k ** 2
        b2_coef_n = -2 * k * e
        b2_coef_0 = e ** 2
        b2_str = format_term_first(b2_coef_n2, "n^2") + format_term_next(b2_coef_n, "n") + format_term_next(b2_coef_0, "")
        
        conj_str = f"\\sqrt[3]{{\\left( {rad_str} \\right)^2}} + \\left( {b_group_str} \\right)\\sqrt[3]{{{rad_str}}} + \\left( {b_group_str} \\right)^2"
        
        # Khai triển B^3 = (k*n - e)^3 = k^3*n^3 - 3*k^2*e*n^2 + 3*k*e^2*n - e^3
        b3_coef_n2 = -3 * (k ** 2) * e
        b3_coef_n = 3 * k * (e ** 2)
        b3_coef_0 = -(e ** 3)
        b3_str = format_term_first(a, "n^3") + format_term_next(b3_coef_n2, "n^2") + format_term_next(b3_coef_n, "n") + format_term_next(b3_coef_0, "")
        
        # Rút gọn tử số A^3 - B^3 = (b + 3*k^2*e)*n^2 + (c - 3*k*e^2)*n + (d + e^3)
        num_n2 = b + 3 * (k ** 2) * e
        num_n = c - 3 * k * (e ** 2)
        num_0 = d + (e ** 3)
        
        # Tạo chuỗi tử số rút gọn
        terms_num = []
        if num_n2 != 0:
            terms_num.append(format_term_first(num_n2, "n^2"))
        if num_n != 0:
            if not terms_num:
                terms_num.append(format_term_first(num_n, "n"))
            else:
                terms_num.append(format_term_next(num_n, "n"))
        if num_0 != 0:
            if not terms_num:
                terms_num.append(f"{num_0}")
            else:
                terms_num.append(format_term_next(num_0, ""))
        num_simp_str = "".join(terms_num) if terms_num else "0"
    
        # Chia tử và mẫu cho n^2
        div_terms_num = []
        if num_n2 != 0:
            div_terms_num.append(f"{num_n2}")
        if num_n != 0:
            if not div_terms_num:
                div_terms_num.append(f"\\dfrac{{{num_n}}}{{n}}" if num_n > 0 else f"-\\dfrac{{{abs(num_n)}}}{{n}}")
            else:
                div_terms_num.append(f" + \\dfrac{{{num_n}}}{{n}}" if num_n > 0 else f" - \\dfrac{{{abs(num_n)}}}{{n}}")
        if num_0 != 0:
            if not div_terms_num:
                div_terms_num.append(f"\\dfrac{{{num_0}}}{{n^2}}" if num_0 > 0 else f"-\\dfrac{{{abs(num_0)}}}{{n^2}}")
            else:
                div_terms_num.append(f" + \\dfrac{{{num_0}}}{{n^2}}" if num_0 > 0 else f" - \\dfrac{{{abs(num_0)}}}{{n^2}}")
        num_div_str = "".join(div_terms_num) if div_terms_num else "0"
    
        term_b_n = f" + \\dfrac{{{b}}}{{n}}" if b > 0 else f" - \\dfrac{{{abs(b)}}}{{n}}"
        term_c_n2 = f" + \\dfrac{{{c}}}{{n^2}}" if c > 0 else f" - \\dfrac{{{abs(c)}}}{{n^2}}"
        term_d_n3 = f" + \\dfrac{{{d}}}{{n^3}}" if d > 0 else f" - \\dfrac{{{abs(d)}}}{{n^3}}"
        term_e_n = f" - \\dfrac{{{e}}}{{n}}" if e > 0 else f" + \\dfrac{{{abs(e)}}}{{n}}"
    
        rad_div_str = f"{a}{term_b_n}{term_c_n2}{term_d_n3}"
        b_div_str = f"{k}{term_e_n}"
        
        den_div_str = f"\\sqrt[3]{{\\left( {rad_div_str} \\right)^2}} + \\left( {b_div_str} \\right)\\sqrt[3]{{{rad_div_str}}} + \\left( {b_div_str} \\right)^2"
    
        # Kết quả giới hạn
        ans = Rational(num_n2, 3 * (k ** 2))
        den_lim_str = f"\\sqrt[3]{{{a ** 2}}} + {k} \\cdot \\sqrt[3]{{{a}}} + {k ** 2}"
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Tính giới hạn $\\lim \\left( \\sqrt[3]{%s}%s \\right)$.'''
                         %(rad_str, out_str
                         ))
        
        # Nội dung lời giải
        loigiai = ('''Ta có đây là giới hạn dãy số có dạng vô định $\\infty - \\infty$.\\\\
    Áp dụng hằng đẳng thức $A - B = \\dfrac{A^3 - B^3}{A^2 + AB + B^2}$, nhân cả tử và mẫu với biểu thức liên hợp bậc ba, ta được:\\\\
    $\\lim \\left( \\sqrt[3]{%s}%s \\right) = \\lim \\left[ \\sqrt[3]{%s} - \\left( %s \\right) \\right]$\\\\
    $= \\lim \\dfrac{\\left[ \\sqrt[3]{%s} - \\left( %s \\right) \\right]\\left[ %s \\right]}{%s}$\\\\
    $= \\lim \\dfrac{%s - \\left( %s \\right)}{%s} = \\lim \\dfrac{%s}{%s}$.\\\\
    Chia cả tử và mẫu cho $n^2$ (với $n > 0$), ta được:\\\\
    $\\lim \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s$.'''
                   %(rad_str, out_str, rad_str, b_group_str,
                     rad_str, b_group_str, conj_str, conj_str,
                     rad_str, b3_str, conj_str, num_simp_str, conj_str,
                     num_div_str, den_div_str,
                     num_n2, den_lim_str, latex(ans)
                   ))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n')
    return content