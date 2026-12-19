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
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP
def bt_dang24_p3_b3_c1_hh12(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            xA, yA, zA = randint(-5, 5), randint(-5, 5), randint(-5, 5)
            xB, yB, zB = randint(-5, 5), randint(-5, 5), randint(-5, 5)
            xC, yC, zC = randint(-5, 5), randint(-5, 5), randint(-5, 5)
            
            ab_vec = (xB - xA, yB - yA, zB - zA)
            ac_vec = (xC - xA, yC - yA, zC - zA)
            bc_vec = (xC - xB, yC - yB, zC - zB)
            
            # Kiểm tra 3 điểm không thẳng hàng bằng tích có hướng
            cp_x = ab_vec[1] * ac_vec[2] - ab_vec[2] * ac_vec[1]
            cp_y = ab_vec[2] * ac_vec[0] - ab_vec[0] * ac_vec[2]
            cp_z = ab_vec[0] * ac_vec[1] - ab_vec[1] * ac_vec[0]
            
            if cp_x != 0 or cp_y != 0 or cp_z != 0:
                AB2 = ab_vec[0]**2 + ab_vec[1]**2 + ab_vec[2]**2
                AC2 = ac_vec[0]**2 + ac_vec[1]**2 + ac_vec[2]**2
                BC2 = bc_vec[0]**2 + bc_vec[1]**2 + bc_vec[2]**2
                
                AB = sqrt(AB2)
                AC = sqrt(AC2)
                BC = sqrt(BC2)
                
                chu_vi = AB + AC + BC
                number = Decimal(str(float(chu_vi)))
                kq = number.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
                
                if -999 < float(kq) < 9999:
                    break
    
        kq_str = str(kq).replace('.', ',')
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Trong không gian $Oxyz$, cho ba điểm $A(%s; %s; %s)$, $B(%s; %s; %s)$ và $C(%s; %s; %s)$. Chu vi của tam giác $ABC$ bằng bao nhiêu? (kết quả làm tròn đến hàng phần mười).'''
                         % (xA, yA, zA,
                            xB, yB, zB,
                            xC, yC, zC))
    
        # Nội dung lời giải
        loigiai = ('''Ta có: \\\\
    $\\overrightarrow{AB} = (%s; %s; %s) \\Rightarrow AB = \\sqrt{(%s)^2 + (%s)^2 + (%s)^2} = \\sqrt{%s} = %s$. \\\\
    $\\overrightarrow{AC} = (%s; %s; %s) \\Rightarrow AC = \\sqrt{(%s)^2 + (%s)^2 + (%s)^2} = \\sqrt{%s} = %s$. \\\\
    $\\overrightarrow{BC} = (%s; %s; %s) \\Rightarrow BC = \\sqrt{(%s)^2 + (%s)^2 + (%s)^2} = \\sqrt{%s} = %s$. \\\\
    Chu vi của tam giác $ABC$ là: \\\\
    $P = AB + AC + BC = %s + %s + %s \\approx %s$.'''
                   % (ab_vec[0], ab_vec[1], ab_vec[2], ab_vec[0], ab_vec[1], ab_vec[2], AB2, latex(AB),
                      ac_vec[0], ac_vec[1], ac_vec[2], ac_vec[0], ac_vec[1], ac_vec[2], AC2, latex(AC),
                      bc_vec[0], bc_vec[1], bc_vec[2], bc_vec[0], bc_vec[1], bc_vec[2], BC2, latex(BC),
                      latex(AB), latex(AC), latex(BC), str(kq_str)))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')

    return content
