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

def bt_dang48_p4_b1_c4_ds11(self):
    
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
        # Dạng bài: lim (d*n + e - sqrt(a*n^2 + b*n + c)) với a = d^2 (d >= 1) để tạo dạng vô định vô cùng - vô cùng
        d = randint(1, 5)
        a = d ** 2
        b = random.choice([-7, -6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7])
        c = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
        e = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
    
        # Phần ngoài căn trong đề bài: d*n + e
        out_str = format_term_first(d, "n") + format_term_next(e, "")
        
        # Biểu thức trong căn: a*n^2 + b*n + c
        rad_str = format_term_first(a, "n^2") + format_term_next(b, "n") + format_term_next(c, "")
        
        # Nhóm thành hiệu (A - B) với A = (d*n + e) và B = sqrt(rad_str)
        a_group_str = out_str
        
        # Biểu thức liên hợp (A + B) = d*n + e + sqrt(rad_str)
        conj_str = f"{out_str} + \\sqrt{{{rad_str}}}"
        
        # Khai triển A^2 = (d*n + e)^2 = d^2*n^2 + 2*d*e*n + e^2
        a2_coef_n = 2 * d * e
        a2_coef_0 = e ** 2
        a2_str = format_term_first(a, "n^2") + format_term_next(a2_coef_n, "n") + format_term_next(a2_coef_0, "")
        
        # Rút gọn tử số A^2 - B^2 = (2*d*e - b)*n + (e^2 - c)
        num_n = 2 * d * e - b
        num_0 = e ** 2 - c
        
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
    
        term_e_n = f" + \\dfrac{{{e}}}{{n}}" if e > 0 else f" - \\dfrac{{{abs(e)}}}{{n}}"
        term_b_n = f" + \\dfrac{{{b}}}{{n}}" if b > 0 else f" - \\dfrac{{{abs(b)}}}{{n}}"
        term_c_n2 = f" + \\dfrac{{{c}}}{{n^2}}" if c > 0 else f" - \\dfrac{{{abs(c)}}}{{n^2}}"
    
        den_div_str = f"{d}{term_e_n} + \\sqrt{{{a}{term_b_n}{term_c_n2}}}"
    
        # Kết quả giới hạn
        ans = Rational(num_n, 2 * d)
        den_lim_str = f"{d} + \\sqrt{{{a}}}"
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Tính giới hạn $\\lim \\left( %s - \\sqrt{%s} \\right)$.'''
                         %(out_str, rad_str
                         ))
        
        # Nội dung lời giải
        loigiai = ('''Ta có đây là giới hạn dãy số có dạng vô định $\\infty - \\infty$.\\\\
    Nhân cả tử và mẫu với biểu thức liên hợp, ta được:\\\\
    $\\lim \\left( %s - \\sqrt{%s} \\right) = \\lim \\left[ \\left( %s \\right) - \\sqrt{%s} \\right]$\\\\
    $= \\lim \\dfrac{\\left( \\left( %s \\right) - \\sqrt{%s} \\right)\\left( %s \\right)}{%s}$\\\\
    $= \\lim \\dfrac{\\left( %s \\right) - \\left( %s \\right)}{%s} = \\lim \\dfrac{%s}{%s}$.\\\\
    Chia cả tử và mẫu cho $n$ (với $n > 0$), ta được:\\\\
    $\\lim \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s$.'''
                   %(out_str, rad_str, a_group_str, rad_str,
                     a_group_str, rad_str, conj_str, conj_str,
                     a2_str, rad_str, conj_str, num_simp_str, conj_str,
                     num_div_str, den_div_str,
                     num_n, den_lim_str, latex(ans)
                   ))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n')

    return content