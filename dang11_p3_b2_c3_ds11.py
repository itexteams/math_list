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
from decimal import Decimal, ROUND_HALF_UP


def bt_dang11_p3_b2_c3_ds11(self):
    def format_num(val, dec_places=2):
        d = Decimal(str(float(val)))
        if dec_places == 1:
            q = d.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        else:
            q = d.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        return str(q).replace('.', ',')
    
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            u0 = random.choice([4, 5, 6, 8])
            h = random.choice([2, 3, 4, 5])
            
            x_val = randint(20, 45)
            n2 = randint(55, 80)
            n3 = randint(40, 54)
            y_val = randint(20, 45)
            n5 = randint(10, 25)
            
            N = x_val + n2 + n3 + y_val + n5
            if N % 2 != 0:
                continue
                
            pos_me = Rational(N, 2)
            # Đảm bảo nhóm 2 là nhóm chứa trung vị và nhóm chứa mốt duy nhất
            if x_val < pos_me < x_val + n2 and n2 > x_val and n2 > n3 and n2 > y_val and n2 > n5:
                u2 = u0 + h
                me_val = u2 + Rational(pos_me - x_val, n2) * h
                mo_val = u2 + Rational(n2 - x_val, (n2 - x_val) + (n2 - n3)) * h
                
                kq_float = float(mo_val)
                if 10 <= kq_float < 100:
                    kq_str = format_num(mo_val, 1) # Dạng xx,x (4 ký tự)
                    round_text = "hàng phần mười"
                elif 1 <= kq_float < 10:
                    kq_str = format_num(mo_val, 2) # Dạng x,xx (4 ký tự)
                    round_text = "hàng phần trăm"
                else:
                    continue
                    
                if len(kq_str) == 4 and int(mo_val) != mo_val:
                    break
    
        g1 = "[%s; %s)" % (u0, u0 + h)
        g2 = "[%s; %s)" % (u0 + h, u0 + 2*h)
        g3 = "[%s; %s)" % (u0 + 2*h, u0 + 3*h)
        g4 = "[%s; %s)" % (u0 + 3*h, u0 + 4*h)
        g5 = "[%s; %s)" % (u0 + 4*h, u0 + 5*h)
        
        tong_xy = x_val + y_val
        me_hieu = me_val - u2
        tu_me = pos_me - x_val
        mau_mo = (n2 - x_val) + (n2 - n3)
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Thống kê mức lương khởi điểm (đơn vị: triệu đồng) của $%s$ sinh viên mới ra trường của một trường đại học được cho trong bảng sau:
    \\begin{center}
    \\begin{tabular}{|l|c|c|c|c|c|}
    \\hline
    Mức lương (triệu đồng) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    Số sinh viên & $x$ & $%s$ & $%s$ & $y$ & $%s$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    Biết trung vị của mẫu số liệu ghép nhóm trên là $M_e = %s$. Tính mốt của mẫu số liệu ghép nhóm trên (làm tròn kết quả đến %s).'''
                         % (N, g1, g2, g3, g4, g5,
                            n2, n3, n5,
                            latex(me_val), round_text))
    
        # Nội dung lời giải
        loigiai = ('''Tổng cỡ mẫu là $n = %s$ nên ta có phương trình:
    $$x + %s + %s + y + %s = %s \\Leftrightarrow x + y = %s \\quad (1)$$
    Vì $M_e = %s \\in %s$ nên nhóm chứa trung vị là nhóm $%s$ có đầu mút dưới $u_2 = %s$, độ dài nhóm $h = %s$, tần số $n_2 = %s$ và tần số tích lũy nhóm trước $C_1 = x$. \\\\
    Áp dụng công thức tính trung vị với $\\dfrac{n}{2} = %s$, ta có:
    $$M_e = %s + \\dfrac{%s - x}{%s} \\cdot %s = %s \\Leftrightarrow \\dfrac{%s - x}{%s} \\cdot %s = %s \\Leftrightarrow %s - x = %s \\Leftrightarrow x = %s.$$
    Thay $x = %s$ vào $(1)$, ta được $y = %s - %s = %s$. \\\\
    Quan sát bảng tần số hoàn chỉnh, nhóm có tần số lớn nhất là nhóm $%s$ với $n_2 = %s$, tần số liền trước $n_1 = %s$ và tần số liền sau $n_3 = %s$. \\\\
    Vậy mốt của mẫu số liệu ghép nhóm trên là:
    $$M_o = %s + \\dfrac{%s - %s}{(%s - %s) + (%s - %s)} \\cdot %s = %s + \\dfrac{%s}{%s} \\cdot %s = %s \\approx %s.$$'''
                   % (N,
                      n2, n3, n5, N, tong_xy,
                      latex(me_val), g2, g2, u2, h, n2,
                      latex(pos_me),
                      u2, latex(pos_me), n2, h, latex(me_val), latex(pos_me), n2, h, latex(me_hieu), latex(pos_me), tu_me, x_val,
                      x_val, tong_xy, x_val, y_val,
                      g2, n2, x_val, n3,
                      u2, n2, x_val, n2, x_val, n2, n3, h, u2, n2 - x_val, mau_mo, h, latex(mo_val), kq_str))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    
    # Xuất câu hỏi
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

