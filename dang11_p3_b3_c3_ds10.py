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


def bt_dang11_p3_b3_c3_ds10(self):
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
            v1 = randint(5, 6)
            v2, v3, v4, v5 = v1 + 1, v1 + 2, v1 + 3, v1 + 4
            
            n1 = randint(4, 10)
            x_val = randint(18, 28) # Mốt duy nhất tại v2
            n3 = randint(10, 16)
            y_val = randint(6, 15)
            n5 = randint(4, 9)
            
            if not (x_val > n1 and x_val > n3 and x_val > y_val and x_val > n5 and x_val != y_val):
                continue
                
            N = n1 + x_val + n3 + y_val + n5
            tong_diem = n1 * v1 + x_val * v2 + n3 * v3 + y_val * v4 + n5 * v5
            x_tb = Rational(tong_diem, N)
            
            # Đảm bảo số trung bình là số thập phân gọn (tối đa 2 chữ số thập phân)
            if not (x_tb * 100).is_integer:
                continue
                
            tong_binh_phuong = n1 * (v1**2) + x_val * (v2**2) + n3 * (v3**2) + y_val * (v4**2) + n5 * (v5**2)
            phuong_sai = Rational(tong_binh_phuong, N) - x_tb**2
            do_lech_chuan = math.sqrt(float(phuong_sai))
            
            if 1 <= do_lech_chuan < 10:
                kq_str = format_num(do_lech_chuan, 2) # Dạng x,xx (4 ký tự)
                round_text = "hàng phần trăm"
                if len(kq_str) == 4 and int(do_lech_chuan * 100) != do_lech_chuan * 100:
                    break
    
        x_tb_str = fmt_vn(float(x_tb))
        tong_xy = x_val + y_val
        vp_2 = tong_diem - (n1 * v1 + n3 * v3 + n5 * v5)
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Thống kê điểm kiểm tra môn Toán của $%s$ học sinh lớp $10A$, ta thu được bảng phân bố tần số sau:
    \\begin{center}
    \\begin{tabular}{|l|c|c|c|c|c|}
    \\hline
    Điểm & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    Số học sinh & $%s$ & $x$ & $%s$ & $y$ & $%s$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    Biết điểm trung bình của mẫu số liệu trên là $%s$ và mốt của mẫu số liệu là $M_o = %s$. Tính độ lệch chuẩn của mẫu số liệu trên (làm tròn kết quả đến %s).'''
                         % (N, v1, v2, v3, v4, v5,
                            n1, n3, n5,
                            x_tb_str, v2, round_text))
    
        # Nội dung lời giải
        loigiai = ('''Tổng số học sinh là $n = %s$ nên ta có phương trình:
    $$%s + x + %s + y + %s = %s \\Leftrightarrow x + y = %s \\quad (1)$$
    Điểm trung bình của mẫu số liệu là $\\overline{x} = %s$ nên ta có phương trình:
    $$\\dfrac{%s \\cdot %s + %s x + %s \\cdot %s + %s y + %s \\cdot %s}{%s} = %s \\Leftrightarrow %s x + %s y = %s \\quad (2)$$
    Giải hệ phương trình gồm $(1)$ và $(2)$, ta được $x = %s$ và $y = %s$ (thỏa mãn điều kiện mốt duy nhất $M_o = %s$ ứng với tần số lớn nhất $x = %s$). \\\\
    Phương sai của mẫu số liệu là:
    $$s^2 = \\dfrac{%s \\cdot %s^2 + %s \\cdot %s^2 + %s \\cdot %s^2 + %s \\cdot %s^2 + %s \\cdot %s^2}{%s} - (%s)^2 = %s.$$
    Vậy độ lệch chuẩn của mẫu số liệu trên là:
    $$s = \\sqrt{%s} \\approx %s.$$'''
                   % (N, n1, n3, n5, N, tong_xy,
                      x_tb_str,
                      n1, v1, v2, n3, v3, v4, n5, v5, N, x_tb_str, v2, v4, vp_2,
                      x_val, y_val, v2, x_val,
                      n1, v1, x_val, v2, n3, v3, y_val, v4, n5, v5, N, x_tb_str, latex(phuong_sai),
                      latex(phuong_sai), kq_str))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    
    # Xuất câu hỏi
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

