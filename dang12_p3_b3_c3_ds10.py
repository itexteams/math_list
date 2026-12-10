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


def bt_dang12_p3_b3_c3_ds10(self):
    def format_num(val, dec_places=2):
        d = Decimal(str(float(val)))
        if dec_places == 1:
            q = d.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        else:
            q = d.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        return str(q).replace('.', ',')
    
    def fmt_vn(val):
        if int(val) == val:
            return str(int(val))
        return str(val).replace('.', ',')
    
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            # Sinh 10 số nguyên tăng dần: a1 <= a2 <= a3 <= a4 <= x <= y <= a7 <= a8 <= a9 <= a10
            a1 = randint(10, 14)
            a2 = a1 + randint(1, 2)
            a3 = a2 + randint(1, 3)
            a4 = a3 + randint(1, 2)
            x_val = a4 + randint(1, 3)
            y_val = x_val + randint(1, 4)
            a7 = y_val + randint(1, 3)
            a8 = a7 + randint(1, 2)
            a9 = a8 + randint(1, 3)
            a10 = a9 + randint(1, 3)
            
            arr = [a1, a2, a3, a4, x_val, y_val, a7, a8, a9, a10]
            # Với n=10:
            # Me = (x + y)/2
            # Nửa dưới gồm 5 số: a1, a2, a3, a4, x => Q1 = a3
            # Nửa trên gồm 5 số: y, a7, a8, a9, a10 => Q3 = a8
            me_val = Rational(x_val + y_val, 2)
            x_tb = Rational(sum(arr), 10)
            delta_q = a8 - a3
            
            # Đảm bảo x_tb có 1 chữ số thập phân (dạng xx,x - 4 ký tự)
            if 10 <= float(x_tb) < 100 and (x_tb * 10).is_integer and int(x_tb) != x_tb:
                kq_str = format_num(x_tb, 1)
                if len(kq_str) == 4:
                    break
    
        tong_con_lai = sum(arr) - x_val - y_val
        tong_xy = x_val + y_val
        
        # Nội dung câu hỏi (đề cho biết Delta_Q và Me hoặc cho biết x_tb và Me để tính Delta_Q)
        # Để kết quả ra số thập phân 4 ký tự đẹp, ta cho biết Me và Delta_Q (hoặc Q3), hỏi số trung bình x_tb
        # Hoặc cho x_tb, tính số trung bình của mẫu mới, ở đây ta cho biết Me và x + 2y, hỏi x_tb!
        bieu_thuc_phu = x_val + 2 * y_val
    
        noidungcauhoi = ('''Cho mẫu số liệu gồm $10$ số nguyên được sắp xếp theo thứ tự tăng dần như sau:
    $$%s;\\; %s;\\; %s;\\; %s;\\; x;\\; y;\\; %s;\\; %s;\\; %s;\\; %s.$$
    Biết trung vị của mẫu số liệu trên bằng $%s$ và $x + 2y = %s$. Tính số trung bình cộng của mẫu số liệu trên (làm tròn kết quả đến hàng phần mười).'''
                         % (a1, a2, a3, a4, a7, a8, a9, a10,
                            fmt_vn(float(me_val)), bieu_thuc_phu))
    
        # Nội dung lời giải
        loigiai = ('''Vì mẫu số liệu gồm $n = 10$ số đã sắp xếp theo thứ tự tăng dần nên trung vị là trung bình cộng của số thứ $5$ và số thứ $6$:
    $$M_e = \\dfrac{x + y}{2} = %s \\Leftrightarrow x + y = %s \\quad (1)$$
    Kết hợp với giả thiết $x + 2y = %s \\quad (2)$, lấy $(2)$ trừ $(1)$ theo vế với vế ta được:
    $$y = %s - %s = %s.$$
    Thay $y = %s$ vào $(1)$, ta được $x = %s - %s = %s$ (thỏa mãn $%s < %s < %s < %s$). \\\\
    Vậy số trung bình cộng của mẫu số liệu trên là:
    $$\\overline{x} = \\dfrac{%s + %s + %s + %s + %s + %s + %s + %s + %s + %s}{10} = \\dfrac{%s}{10} = %s.$$'''
                   % (fmt_vn(float(me_val)), tong_xy,
                      bieu_thuc_phu,
                      bieu_thuc_phu, tong_xy, y_val,
                      y_val, tong_xy, y_val, x_val, a4, x_val, y_val, a7,
                      a1, a2, a3, a4, x_val, y_val, a7, a8, a9, a10, sum(arr), kq_str))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    
    # Xuất câu hỏi
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

