# -*- coding: utf-8 -*-

""" Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien """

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

def bt_dang47_p4_b1_c4_ds11(self):
    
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
        # Dạng bài: lim (sqrt(a*n^2 + b*n + c) - d*n + e) với a = d^2 (d >= 1) để tạo dạng vô định vô cùng - vô cùng
        d = randint(1, 5)
        a = d ** 2
        b = random.choice([-7, -6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7])
        c = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
        e = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
    
        # Biểu thức trong căn: a*n^2 + b*n + c
        rad_str = format_term_first(a, "n^2") + format_term_next(b, "n") + format_term_next(c, "")
        
        # Phần ngoài căn trong đề bài: - d*n + e
        out_str = format_term_next(-d, "n") + format_term_next(e, "")
        
        # Nhóm thành hiệu (A - B) với A = sqrt(rad_str) và B = (d*n - e)
        b_group_str = format_term_first(d, "n") + format_term_next(-e, "")
        
        # Biểu thức liên hợp (A + B) = sqrt(rad_str) + d*n - e
        conj_str = f"\\sqrt{{{rad_str}}}" + format_term_next(d, "n") + format_term_next(-e, "")
        
        # Khai triển B^2 = (d*n - e)^2 = d^2*n^2 - 2*d*e*n + e^2
        b2_coef_n = -2 * d * e
        b2_coef_0 = e ** 2
        b2_str = format_term_first(a, "n^2") + format_term_next(b2_coef_n, "n") + format_term_next(b2_coef_0, "")
        
        # Rút gọn tử số A^2 - B^2 = (b + 2*d*e)*n + (c - e^2)
        num_n = b + 2 * d * e
        num_0 = c - e ** 2
        
        if num_n == 0 and num_0 == 0:
            num_simp_str = "0"
        elif num_n == 0:
            num_simp_str = f"{num_0}"
        else:
            num_simp_str = format_term_first(num_n, "n") + format_term_next(num_0, "")
    
        # Chia tử và mẫu cho n
        if num_n == 0:
            if num_0 == 0:
                num_div_str = "0"
            elif num_0 > 0:
                num_div_str = f"\\dfrac{{{num_0}}}{{n}}"
            else:
                num_div_str = f"-\\dfrac{{{abs(num_0)}}}{{n}}"
        else:
            if num_0 == 0:
                num_div_str = f"{num_n}"
            elif num_0 > 0:
                num_div_str = f"{num_n} + \\dfrac{{{num_0}}}{{n}}"
            else:
                num_div_str = f"{num_n} - \\dfrac{{{abs(num_0)}}}{{n}}"
    
        term_b_n = f" + \\dfrac{{{b}}}{{n}}" if b > 0 else f" - \\dfrac{{{abs(b)}}}{{n}}"
        term_c_n2 = f" + \\dfrac{{{c}}}{{n^2}}" if c > 0 else f" - \\dfrac{{{abs(c)}}}{{n^2}}"
        term_e_n = f" - \\dfrac{{{e}}}{{n}}" if e > 0 else f" + \\dfrac{{{abs(e)}}}{{n}}"
    
        den_div_str = f"\\sqrt{{{a}{term_b_n}{term_c_n2}}} + {d}{term_e_n}"
    
        # Kết quả giới hạn
        ans = Rational(num_n, 2 * d)
        den_lim_str = f"\\sqrt{{{a}}} + {d}"
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Tính giới hạn $\\lim \\left( \\sqrt{%s}%s \\right)$.'''
                         %(rad_str, out_str
                         ))
        
        # Nội dung lời giải
        loigiai = ('''Ta có đây là giới hạn dãy số có dạng vô định $\\infty - \\infty$.\\\\
    Nhân cả tử và mẫu với biểu thức liên hợp, ta được:\\\\
    $\\lim \\left( \\sqrt{%s}%s \\right) = \\lim \\left[ \\sqrt{%s} - \\left( %s \\right) \\right]$\\\\
    $= \\lim \\dfrac{\\left( \\sqrt{%s} - \\left( %s \\right) \\right)\\left( %s \\right)}{%s}$\\\\
    $= \\lim \\dfrac{%s - \\left( %s \\right)}{%s} = \\lim \\dfrac{%s}{%s}$.\\\\
    Chia cả tử và mẫu cho $n$ (với $n > 0$), ta được:\\\\
    $\\lim \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s$.'''
                   %(rad_str, out_str, rad_str, b_group_str,
                     rad_str, b_group_str, conj_str, conj_str,
                     rad_str, b2_str, conj_str, num_simp_str, conj_str,
                     num_div_str, den_div_str,
                     num_n, den_lim_str, latex(ans)
                   ))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n')

    return content