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

def bt_dang46_p4_b1_c4_ds11(self):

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
        # Hệ số của n và dấu trước căn phải luôn cùng dấu dương để đảm bảo dạng vô cùng trên vô cùng (không bị triệt tiêu thành vô cùng - vô cùng)
        a_root = randint(1, 5)
        a = a_root ** 2
        b = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
        c = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
        
        # d > 0 (cùng dấu "+" với biểu thức căn ở tử số: +sqrt(...) + d*n + e)
        d = randint(1, 7)
        e = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
        
        # f_coeff > 0 (cùng dấu "+" với biểu thức căn ở mẫu số: f_coeff*n + h + sqrt(...))
        f_coeff = randint(1, 7)
        h = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
        
        g_root = randint(1, 5)
        g = g_root ** 2
        k = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
        m = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
    
        # Biểu thức trong căn tử số: a*n^2 + b*n + c
        rad_num_str = format_term_first(a, "n^2") + format_term_next(b, "n") + format_term_next(c, "")
        # Phần ngoài căn tử số: + d*n + e
        out_num_str = format_term_next(d, "n") + format_term_next(e, "")
        
        # Phần ngoài căn mẫu số: f_coeff*n + h
        out_den_str = format_term_first(f_coeff, "n") + format_term_next(h, "")
        # Biểu thức trong căn mẫu số: g*n^2 + k*n + m
        rad_den_str = format_term_first(g, "n^2") + format_term_next(k, "n") + format_term_next(m, "")
    
        # Tạo chuỗi chia cho n chi tiết ở lời giải
        term_b_n = f" + \\dfrac{{{b}}}{{n}}" if b > 0 else f" - \\dfrac{{{abs(b)}}}{{n}}"
        term_c_n2 = f" + \\dfrac{{{c}}}{{n^2}}" if c > 0 else f" - \\dfrac{{{abs(c)}}}{{n^2}}"
        term_d_div = format_term_next(d, "")
        term_e_n = f" + \\dfrac{{{e}}}{{n}}" if e > 0 else f" - \\dfrac{{{abs(e)}}}{{n}}"
    
        term_f_div = f"{f_coeff}"
        term_h_n = f" + \\dfrac{{{h}}}{{n}}" if h > 0 else f" - \\dfrac{{{abs(h)}}}{{n}}"
        term_k_n = f" + \\dfrac{{{k}}}{{n}}" if k > 0 else f" - \\dfrac{{{abs(k)}}}{{n}}"
        term_m_n2 = f" + \\dfrac{{{m}}}{{n^2}}" if m > 0 else f" - \\dfrac{{{abs(m)}}}{{n^2}}"
    
        num_div_str = f"\\sqrt{{{a}{term_b_n}{term_c_n2}}}{term_d_div}{term_e_n}"
        den_div_str = f"{term_f_div}{term_h_n} + \\sqrt{{{g}{term_k_n}{term_m_n2}}}"
    
        # Kết quả giới hạn
        ans = Rational(a_root + d, f_coeff + g_root)
        
        d_sign_str = f" + {d}"
        den_val_str = f"{f_coeff} + {g_root}"
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Tính giới hạn $\\lim \\dfrac{\\sqrt{%s}%s}{%s + \\sqrt{%s}}$.'''
                         %(rad_num_str, out_num_str, out_den_str, rad_den_str
                         ))
        
        # Nội dung lời giải
        loigiai = ('''Ta có đây là giới hạn dãy số có dạng vô định $\\dfrac{\\infty}{\\infty}$.\\\\
    Chia cả tử thức và mẫu thức của biểu thức cho $n$ (với $n > 0$), ta được:\\\\
    $\\lim \\dfrac{\\sqrt{%s}%s}{%s + \\sqrt{%s}} = \\lim \\dfrac{%s}{%s} = \\dfrac{\\sqrt{%s}%s}{%s} = %s$.'''
                   %(rad_num_str, out_num_str, out_den_str, rad_den_str,
                     num_div_str, den_div_str,
                     latex(a), d_sign_str, den_val_str, latex(ans)
                   ))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n')

    return content