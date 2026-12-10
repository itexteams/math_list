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


def bt_dang10_p3_b2_c3_ds11(self):
    def format_num(val, dec_places=2):
        d = Decimal(str(float(val)))
        if dec_places == 1:
            q = d.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        else:
            q = d.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        s = str(q).replace('.', ',')
        return s
    
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            u0 = random.choice([0, 10, 20])
            h = random.choice([10, 15, 20, 30])
            
            n1 = randint(8, 18)
            x_val = randint(15, 28)
            n3 = randint(32, 48)
            y_val = randint(15, 28)
            n5 = randint(8, 18)
            
            N = n1 + x_val + n3 + y_val + n5
            
            # Đảm bảo nhóm 3 là nhóm chứa mốt duy nhất và nhóm 4 chứa Q3
            pos_q3 = Rational(3 * N, 4)
            c3 = n1 + x_val + n3
            c4 = c3 + y_val
            
            if n3 > x_val and n3 > y_val and (c3 < pos_q3 < c4):
                # Tính Mốt chính xác
                u3 = u0 + 2 * h
                u4 = u0 + 3 * h
                mo_val = u3 + Rational(n3 - x_val, (n3 - x_val) + (n3 - y_val)) * h
                
                # Tính Q3 chính xác
                q3_val = u4 + Rational(pos_q3 - c3, y_val) * h
                
                # Kiểm tra điều kiện kết quả trong khoảng (-999; 9999) và làm tròn 4 ký tự
                kq_float = float(q3_val)
                if 10 <= kq_float < 100:
                    kq_str = format_num(q3_val, 1) # Dạng xx,x (4 ký tự)
                    round_text = "hàng phần mười"
                elif 1 <= kq_float < 10:
                    kq_str = format_num(q3_val, 2) # Dạng x,xx (4 ký tự)
                    round_text = "hàng phần trăm"
                else:
                    continue
                    
                if len(kq_str) == 4 and int(q3_val) != q3_val:
                    break
    
        # Các đầu mút khoảng
        g1 = "[%s; %s)" % (u0, u0 + h)
        g2 = "[%s; %s)" % (u0 + h, u0 + 2*h)
        g3 = "[%s; %s)" % (u0 + 2*h, u0 + 3*h)
        g4 = "[%s; %s)" % (u0 + 3*h, u0 + 4*h)
        g5 = "[%s; %s)" % (u0 + 4*h, u0 + 5*h)
        
        tong_xy = x_val + y_val
        tu_mo = n3 - x_val
        mau_mo_tong = 2 * n3 - tong_xy
        mo_hieu = mo_val - u3
        ti_le_mo = Rational(mo_hieu, h)
        
        # Nội dung câu hỏi
        noidungcauhoi = ('''Khảo sát thời gian tự học mỗi ngày (đơn vị: phút) của $%s$ học sinh khối $12$ tại một trường THPT, ta thu được bảng tần số ghép nhóm sau:
    \\begin{center}
    \\begin{tabular}{|l|c|c|c|c|c|}
    \\hline
    Thời gian (phút) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    Số học sinh & $%s$ & $x$ & $%s$ & $y$ & $%s$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    Biết mốt của mẫu số liệu ghép nhóm trên là $M_o = %s$. Tính tứ phân vị thứ ba $Q_3$ của mẫu số liệu ghép nhóm trên (làm tròn kết quả đến %s).'''
                         % (N, g1, g2, g3, g4, g5,
                            n1, n3, n5,
                            latex(mo_val), round_text))
    
        # Nội dung lời giải
        loigiai = ('''Tổng cỡ mẫu là $n = %s$ nên ta có phương trình:
    $$%s + x + %s + y + %s = %s \\Leftrightarrow x + y = %s \\quad (1)$$
    Vì $M_o = %s \\in %s$ nên nhóm chứa mốt là nhóm $%s$ với đầu mút dưới $u_3 = %s$, độ dài nhóm $h = %s$, tần số $n_3 = %s$, tần số liền trước $n_2 = x$ và tần số liền sau $n_4 = y$. \\\\
    Áp dụng công thức tính mốt của mẫu số liệu ghép nhóm, ta có:
    $$M_o = %s + \\dfrac{%s - x}{(%s - x) + (%s - y)} \\cdot %s = %s$$
    $$\\Leftrightarrow \\dfrac{%s - x}{%s - (x + y)} \\cdot %s = %s \\Leftrightarrow \\dfrac{%s - x}{%s} = %s \\Leftrightarrow %s - x = %s \\Leftrightarrow x = %s.$$
    Thay $x = %s$ vào $(1)$, ta được $y = %s - %s = %s$. \\\\
    Ta có $\\dfrac{3n}{4} = \\dfrac{3 \\cdot %s}{4} = %s$. \\\\
    Tần số tích lũy của nhóm $3$ là $C_3 = %s + %s + %s = %s < %s$ và tần số tích lũy của nhóm $4$ là $C_4 = %s + %s = %s > %s$. \\\\
    Do đó, nhóm chứa tứ phân vị thứ ba là nhóm $%s$ có đầu mút dưới $u_4 = %s$, tần số $n_4 = %s$ và tần số tích lũy nhóm trước $C_3 = %s$. \\\\
    Vậy tứ phân vị thứ ba của mẫu số liệu ghép nhóm trên là:
    $$Q_3 = %s + \\dfrac{%s - %s}{%s} \\cdot %s = %s \\approx %s.$$'''
                   % (N,
                      n1, n3, n5, N, tong_xy,
                      latex(mo_val), g3, g3, u3, h, n3,
                      u3, n3, n3, n3, h, latex(mo_val),
                      n3, 2*n3, h, latex(mo_hieu), n3, mau_mo_tong, latex(ti_le_mo), n3, tu_mo, x_val,
                      x_val, tong_xy, x_val, y_val,
                      N, latex(pos_q3),
                      n1, x_val, n3, c3, latex(pos_q3), c3, y_val, c4, latex(pos_q3),
                      g4, u4, y_val, c3,
                      u4, latex(pos_q3), c3, y_val, h, latex(q3_val), kq_str))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    
    # Xuất câu hỏi
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

