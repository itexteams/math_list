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


def bt_dang12_p3_b2_c3_ds11(self):
    def format_num(val, dec_places=2):
        d = Decimal(str(float(val)))
        if dec_places == 1:
            q = d.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        else:
            q = d.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        return str(q).replace('.', ',')
    
    def fmt_vn(val):
        return str(val).replace('.', ',')
    
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            u0 = Rational(10, 10) # 1,0
            h = Rational(2, 10)   # 0,2
            
            n1 = randint(6, 12)
            x_val = randint(14, 24)
            n3 = randint(24, 34)
            y_val = randint(14, 24)
            n5 = randint(6, 12)
            
            N = n1 + x_val + n3 + y_val + n5
            if N % 4 != 0 or x_val == y_val:
                continue
                
            pos_q1 = Rational(N, 4)
            pos_q3 = Rational(3 * N, 4)
            
            c1 = n1
            c2 = n1 + x_val
            c3 = c2 + n3
            c4 = c3 + y_val
            
            # Đảm bảo Q1 thuộc nhóm 2 và Q3 thuộc nhóm 4
            if (c1 < pos_q1 < c2) and (c3 < pos_q3 < c4):
                m1, m2, m3, m4, m5 = Rational(11, 10), Rational(13, 10), Rational(15, 10), Rational(17, 10), Rational(19, 10)
                tong_gia_tri = n1 * m1 + x_val * m2 + n3 * m3 + y_val * m4 + n5 * m5
                x_tb = Rational(tong_gia_tri, N)
                
                # Kiểm tra x_tb là số thập phân hữu hạn gọn (tối đa 3 chữ số thập phân)
                if (x_tb * 1000).is_integer:
                    u2 = u0 + h
                    u4 = u0 + 3 * h
                    q1_val = u2 + Rational(pos_q1 - c1, x_val) * h
                    q3_val = u4 + Rational(pos_q3 - c3, y_val) * h
                    delta_q = q3_val - q1_val
                    
                    kq_float = float(delta_q)
                    if 0 < kq_float < 1:
                        kq_str = format_num(delta_q, 2) # Dạng 0,xx (4 ký tự)
                        round_text = "hàng phần trăm"
                        if len(kq_str) == 4 and int(delta_q * 100) != delta_q * 100:
                            break
    
        x_tb_str = fmt_vn(float(x_tb))
        tong_xy = x_val + y_val
        he_so_vp = float(tong_gia_tri - n1 * m1 - n3 * m3 - n5 * m5)
        he_so_vp_str = fmt_vn(round(he_so_vp, 2))
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Cân nặng (đơn vị: kg) của $%s$ quả bưởi thu hoạch tại một nhà vườn được thống kê như sau:
    \\begin{center}
    \\begin{tabular}{|l|c|c|c|c|c|}
    \\hline
    Cân nặng (kg) & $[1,0; 1,2)$ & $[1,2; 1,4)$ & $[1,4; 1,6)$ & $[1,6; 1,8)$ & $[1,8; 2,0)$ \\\\
    \\hline
    Số quả & $%s$ & $x$ & $%s$ & $y$ & $%s$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    Biết cân nặng trung bình của mẫu số liệu ghép nhóm trên là $%s\\text{ kg}$. Tính khoảng tứ phân vị $\\Delta_Q = Q_3 - Q_1$ của mẫu số liệu ghép nhóm trên (làm tròn kết quả đến %s).'''
                         % (N, n1, n3, n5, x_tb_str, round_text))
    
        # Nội dung lời giải
        loigiai = ('''Tổng cỡ mẫu là $n = %s$ nên ta có phương trình:
    $$%s + x + %s + y + %s = %s \\Leftrightarrow x + y = %s \\quad (1)$$
    Giá trị đại diện của năm nhóm lần lượt là $c_1 = 1,1$; $c_2 = 1,3$; $c_3 = 1,5$; $c_4 = 1,7$; $c_5 = 1,9$. \\\\
    Từ giả thiết số trung bình cộng $\\overline{x} = %s$, ta có phương trình:
    $$\\dfrac{%s \\cdot 1,1 + 1,3x + %s \\cdot 1,5 + 1,7y + %s \\cdot 1,9}{%s} = %s \\Leftrightarrow 1,3x + 1,7y = %s \\quad (2)$$
    Giải hệ phương trình gồm $(1)$ và $(2)$, ta được $x = %s$ và $y = %s$. \\\\
    Ta có $\\dfrac{n}{4} = %s$ và $\\dfrac{3n}{4} = %s$. \\\\
    Tứ phân vị thứ nhất $Q_1$ thuộc nhóm $[1,2; 1,4)$ nên:
    $$Q_1 = 1,2 + \\dfrac{%s - %s}{%s} \\cdot 0,2 = %s.$$
    Tứ phân vị thứ ba $Q_3$ thuộc nhóm $[1,6; 1,8)$ nên:
    $$Q_3 = 1,6 + \\dfrac{%s - %s}{%s} \\cdot 0,2 = %s.$$
    Vậy khoảng tứ phân vị của mẫu số liệu ghép nhóm trên là:
    $$\\Delta_Q = Q_3 - Q_1 = %s - %s = %s \\approx %s.$$'''
                   % (N, n1, n3, n5, N, tong_xy,
                      x_tb_str,
                      n1, n3, n5, N, x_tb_str, he_so_vp_str,
                      x_val, y_val,
                      latex(pos_q1), latex(pos_q3),
                      latex(pos_q1), c1, x_val, latex(q1_val),
                      latex(pos_q3), c3, y_val, latex(q3_val),
                      latex(q3_val), latex(q1_val), latex(delta_q), kq_str))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    
    # Xuất câu hỏi
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

