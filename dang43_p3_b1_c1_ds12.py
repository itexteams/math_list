import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP
def bt_dang43_p3_b1_c1_ds12(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        x = symbols('x')
        
        # Chọn tham số để đạo hàm y' = 3a(x - x1)(x - x2) có 2 nghiệm nguyên phân biệt
        a = random.choice([-1, 1])
        x1 = randint(-2, 2)
        k = randint(1, 3)
        x2 = x1 + 2 * k
        m = (x1 + x2) // 2
        
        b = -3 * a * m
        c = 3 * a * x1 * x2
        d = randint(-5, 5)
        
        f = a * x**3 + b * x**2 + c * x + d
        dh1 = 3 * a * x**2 + 2 * b * x + c
        
        # Tọa độ hai điểm cực trị A(x1; y1) và B(x2; y2)
        y1 = f.subs(x, x1)
        y2 = f.subs(x, x2)
        
        # Tính độ dài đoạn thẳng AB
        dx = x2 - x1
        dy = y2 - y1
        AB_sq = dx**2 + dy**2
        AB = sqrt(AB_sq)
        
        # Làm tròn đến hàng đơn vị
        number = Decimal(str(float(AB)))
        kq = number.quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')
        
        # Nội dung câu hỏi
        noidungcauhoi = ('''Cho hàm số $y = %s$ có đồ thị $(C)$. Gọi $A, B$ là hai điểm cực trị của $(C)$. Độ dài đoạn thẳng $AB$ bằng bao nhiêu? (kết quả làm tròn đến hàng đơn vị).'''
                         % (latex(f)))
        
        # Nội dung lời giải
        loigiai = ('''Ta có $y' = %s$. \\\\
                   Giải phương trình $y' = 0 \\Leftrightarrow %s = 0 \\Leftrightarrow \\left[\\begin{array}{l} x = %s \\\\ x = %s \\end{array}\\right.$ \\\\
                   Với $x = %s$ suy ra $y = %s$, ta được điểm cực trị $A(%s; %s)$. \\\\
                   Với $x = %s$ suy ra $y = %s$, ta được điểm cực trị $B(%s; %s)$. \\\\
                   Suy ra $\\overrightarrow{AB} = (%s; %s)$. \\\\
                   Do đó độ dài đoạn thẳng $AB$ là: \\\\
                   $AB = \\sqrt{(%s)^2 + (%s)^2} = \\sqrt{%s} = %s \\approx %s$.'''
                   % (latex(dh1),
                      latex(dh1), latex(x1), latex(x2),
                      latex(x1), latex(y1), latex(x1), latex(y1),
                      latex(x2), latex(y2), latex(x2), latex(y2),
                      latex(dx), latex(dy),
                      latex(dx), latex(dy), latex(AB_sq), latex(AB), str(kq_str)))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    
    return content
