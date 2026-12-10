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


def bt_dang13_p3_b2_c3_ds11(self):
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
            u0 = random.choice([10, 11, 12, 15])
            h = random.choice([3, 4, 5])
            
            # Sinh 20 số liệu thập phân 1 chữ số phân bố vào 5 nhóm
            # Đảm bảo nhóm 3 chứa trung vị
            f1 = randint(2, 4)
            f2 = randint(3, 5)
            f3 = randint(4, 6)
            f4 = randint(3, 5)
            f5 = 20 - (f1 + f2 + f3 + f4)
            
            if f5 < 2 or not (f1 + f2 < 10 < f1 + f2 + f3):
                continue
                
            freqs = [f1, f2, f3, f4, f5]
            raw_data = []
            for idx, count in enumerate(freqs):
                low = (u0 + idx * h) * 10 + 1
                high = (u0 + (idx + 1) * h) * 10 - 1
                for _ in range(count):
                    val = Rational(randint(low, high), 10)
                    raw_data.append(val)
                    
            sorted_data = sorted(raw_data)
            # Trung vị mẫu gốc (n=20 -> trung bình cộng số thứ 10 và thứ 11)
            me_goc = Rational(sorted_data[9] + sorted_data[10], 2)
            
            # Trung vị mẫu ghép nhóm (thuộc nhóm 3)
            u3 = u0 + 2 * h
            c2 = f1 + f2
            me_gn = u3 + Rational(10 - c2, f3) * h
            
            if me_goc == me_gn:
                continue
                
            sai_so = abs(me_gn - me_goc) / me_goc * 100
            kq_float = float(sai_so)
            
            if 1 <= kq_float < 10:
                kq_str = format_num(sai_so, 2) # Dạng x,xx (4 ký tự)
                round_text = "hàng phần trăm"
                if len(kq_str) == 4:
                    break
    
        # Xáo trộn dữ liệu hiển thị đề bài thành 2 dòng x 10 số
        display_data = raw_data[:]
        random.shuffle(display_data)
        row1_str = " \\quad ".join([fmt_vn(float(v)) for v in display_data[:10]])
        row2_str = " \\quad ".join([fmt_vn(float(v)) for v in display_data[10:]])
        sorted_str = ";\\; ".join([fmt_vn(float(v)) for v in sorted_data])
    
        g1 = "[%s; %s)" % (u0, u0 + h)
        g2 = "[%s; %s)" % (u0 + h, u0 + 2*h)
        g3 = "[%s; %s)" % (u0 + 2*h, u0 + 3*h)
        g4 = "[%s; %s)" % (u0 + 3*h, u0 + 4*h)
        g5 = "[%s; %s)" % (u0 + 4*h, u0 + 5*h)
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Doanh thu bán hàng (đơn vị: triệu đồng) trong $20$ ngày liên tiếp của một cửa hàng được ghi lại như sau:
    $$%s$$
    $$%s$$
    Người quản lý lập bảng tần số ghép nhóm với nhóm đầu tiên là $%s$ và độ dài mỗi nhóm bằng $%s$. Tính sai số tương đối của trung vị mẫu số liệu ghép nhóm so với trung vị của mẫu số liệu gốc (đơn vị: $\\%%$, làm tròn kết quả đến %s).'''
                         % (row1_str, row2_str, g1, h, round_text))
    
        # Nội dung lời giải
        loigiai = ('''Sắp xếp $20$ số liệu gốc theo thứ tự không giảm:
    $$%s.$$
    Vì cỡ mẫu $n = 20$ chẵn nên trung vị của mẫu số liệu gốc là trung bình cộng của giá trị thứ $10$ và thứ $11$:
    $$M_{e0} = \\dfrac{%s + %s}{2} = %s.$$
    Lập bảng tần số ghép nhóm từ mẫu số liệu trên với độ dài mỗi nhóm bằng $%s$:
    \\begin{center}
    \\begin{tabular}{|l|c|c|c|c|c|}
    \\hline
    Doanh thu (triệu đồng) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    Số ngày & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    Ta có $\\dfrac{n}{2} = 10$. Tần số tích lũy của nhóm $2$ là $C_2 = %s + %s = %s < 10$ và của nhóm $3$ là $C_3 = %s + %s = %s > 10$. \\\\
    Do đó, nhóm chứa trung vị là nhóm $%s$ có đầu mút dưới $u_3 = %s$, tần số $n_3 = %s$ và tần số tích lũy nhóm trước $C_2 = %s$. \\\\
    Trung vị của mẫu số liệu ghép nhóm là:
    $$M_e = %s + \\dfrac{10 - %s}{%s} \\cdot %s = %s.$$
    Sai số tương đối của trung vị mẫu số liệu ghép nhóm so với trung vị mẫu số liệu gốc là:
    $$\\delta = \\dfrac{|M_e - M_{e0}|}{M_{e0}} \\cdot 100\\%% = \\dfrac{\\left|%s - %s\\right|}{%s} \\cdot 100\\%% \\approx %s\\%%.$$'''
                   % (sorted_str,
                      fmt_vn(float(sorted_data[9])), fmt_vn(float(sorted_data[10])), latex(me_goc),
                      h, g1, g2, g3, g4, g5, f1, f2, f3, f4, f5,
                      f1, f2, c2, c2, f3, c2 + f3,
                      g3, u3, f3, c2,
                      u3, c2, f3, h, latex(me_gn),
                      latex(me_gn), latex(me_goc), latex(me_goc), kq_str))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    
    # Xuất câu hỏi
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

