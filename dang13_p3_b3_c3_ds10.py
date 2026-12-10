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


def bt_dang13_p3_b3_c3_ds10(self):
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
            # Sinh 9 số liệu bình thường quanh mức 20-25 và 1 số liệu bất thường (outlier) cao hơn hẳn
            base = randint(20, 24)
            normal_data = [Rational(randint(base * 10, (base + 4) * 10), 10) for _ in range(9)]
            outlier = Rational(randint((base + 12) * 10, (base + 18) * 10), 10)
            
            full_data = normal_data + [outlier]
            
            # Tính độ lệch chuẩn mẫu đầy đủ (n=10)
            mean_full = sum(full_data) / 10
            var_full = sum([(v - mean_full)**2 for v in full_data]) / 10
            sd_full = math.sqrt(float(var_full))
            
            # Tính độ lệch chuẩn mẫu sau khi loại bỏ giá trị bất thường (n=9)
            mean_norm = sum(normal_data) / 9
            var_norm = sum([(v - mean_norm)**2 for v in normal_data]) / 9
            sd_norm = math.sqrt(float(var_norm))
            
            # Tỉ số giảm độ lệch chuẩn (hoặc sai số tương đối giữa hai độ lệch chuẩn)
            sai_so = abs(sd_full - sd_norm) / sd_full * 100
            kq_float = float(sai_so)
            
            if 10 <= kq_float < 100:
                kq_str = format_num(sai_so, 1) # Dạng xx,x (4 ký tự)
                round_text = "hàng phần mười"
                if len(kq_str) == 4:
                    break
    
        display_data = full_data[:]
        random.shuffle(display_data)
        data_str = ";\\; ".join([fmt_vn(float(v)) for v in display_data])
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Thời gian chạy cự li $100\\text{ m}$ (đơn vị: giây) của một vận động viên trong $10$ lần tập luyện được ghi lại như sau:
    $$%s.$$
    Do một lần xuất phát lỗi nên có một kết quả bất thường lớn hơn hẳn các lần còn lại. Nếu loại bỏ giá trị bất thường đó thì độ lệch chuẩn của mẫu số liệu mới giảm đi bao nhiêu phần trăm so với độ lệch chuẩn của mẫu số liệu ban đầu? (Làm tròn kết quả đến %s).'''
                         % (data_str, round_text))
    
        # Nội dung lời giải
        loigiai = ('''Mẫu số liệu ban đầu gồm $n = 10$ giá trị có số trung bình cộng là:
    $$\\overline{x}_1 = %s.$$
    Phương sai và độ lệch chuẩn của mẫu số liệu ban đầu lần lượt là:
    $$s_1^2 = %s \\Rightarrow s_1 = \\sqrt{%s} \\approx %s.$$
    Giá trị bất thường trong mẫu số liệu là $%s$. Sau khi loại bỏ giá trị này, mẫu số liệu mới gồm $9$ giá trị có số trung bình cộng là:
    $$\\overline{x}_2 = %s.$$
    Phương sai và độ lệch chuẩn của mẫu số liệu mới lần lượt là:
    $$s_2^2 = %s \\Rightarrow s_2 = \\sqrt{%s} \\approx %s.$$
    Vậy độ lệch chuẩn của mẫu số liệu mới giảm đi so với độ lệch chuẩn ban đầu là:
    $$\\dfrac{s_1 - s_2}{s_1} \\cdot 100\\%% = \\dfrac{\\sqrt{%s} - \\sqrt{%s}}{\\sqrt{%s}} \\cdot 100\\%% \\approx %s\\%%.$$'''
                   % (latex(mean_full),
                      latex(var_full), latex(var_full), format_num(sd_full, 2),
                      fmt_vn(float(outlier)),
                      latex(mean_norm),
                      latex(var_norm), latex(var_norm), format_num(sd_norm, 2),
                      latex(var_full), latex(var_norm), latex(var_full), kq_str))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    
    # Xuất câu hỏi
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

