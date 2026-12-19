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
def bt_dang18_p3_b2_c2_ds12(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Random số lượng cá trong 5 nhóm
        n1 = randint(3, 8)
        n2 = randint(7, 13)
        n3 = randint(12, 18)
        n4 = randint(6, 12)
        n5 = randint(2, 7)
        n = n1 + n2 + n3 + n4 + n5
    
        # Giá trị đại diện của các nhóm
        c1, c2, c3, c4, c5 = 1.25, 1.75, 2.25, 2.75, 3.25
    
        # Tính số trung bình
        tong_nc = n1 * c1 + n2 * c2 + n3 * c3 + n4 * c4 + n5 * c5
        x_tb = tong_nc / n
        x_tb_str = str(round(x_tb, 4)).replace('.', ',')
    
        # Tính phương sai và độ lệch chuẩn
        tong_nc2 = n1 * (c1 ** 2) + n2 * (c2 ** 2) + n3 * (c3 ** 2) + n4 * (c4 ** 2) + n5 * (c5 ** 2)
        phuong_sai = (tong_nc2 / n) - (x_tb ** 2)
        do_lech_chuan = math.sqrt(phuong_sai)
    
        # Làm tròn đến hàng phần trăm
        number_ps = Decimal(str(phuong_sai))
        ps_lam_tron = number_ps.quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP)
        ps_str = str(ps_lam_tron).replace('.', ',')
    
        number = Decimal(str(do_lech_chuan))
        kq = number.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Khối lượng của $%s$ con cá song (cá mú) nuôi lồng bè trên vịnh Bái Tử Long khi thu hoạch được thống kê trong bảng sau: \\\\
    \\begin{center}
    \\begin{tabular}{|l|c|c|c|c|c|}
    \\hline
    \\textbf{Khối lượng (kg)} & $[1,0; 1,5)$ & $[1,5; 2,0)$ & $[2,0; 2,5)$ & $[2,5; 3,0)$ & $[3,0; 3,5)$ \\\\
    \\hline
    \\textbf{Số con} & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    Độ lệch chuẩn của mẫu số liệu ghép nhóm trên bằng bao nhiêu? (kết quả làm tròn đến hàng phần trăm).'''
                         % (str(n), str(n1), str(n2), str(n3), str(n4), str(n5)))
    
        # Nội dung lời giải
        loigiai = ('''Ta có bảng giá trị đại diện của các nhóm như sau: \\\\
    \\begin{center}
    \\begin{tabular}{|l|c|c|c|c|c|}
    \\hline
    \\textbf{Khối lượng (kg)} & $[1,0; 1,5)$ & $[1,5; 2,0)$ & $[2,0; 2,5)$ & $[2,5; 3,0)$ & $[3,0; 3,5)$ \\\\
    \\hline
    \\textbf{Giá trị đại diện ($c_i$)} & $1,25$ & $1,75$ & $2,25$ & $2,75$ & $3,25$ \\\\
    \\hline
    \\textbf{Số con ($n_i$)} & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    Cỡ mẫu là $n = %s + %s + %s + %s + %s = %s$. \\\\
    Số trung bình của mẫu số liệu ghép nhóm là: \\\\
    $\\overline{x} = \\dfrac{%s \\cdot 1,25 + %s \\cdot 1,75 + %s \\cdot 2,25 + %s \\cdot 2,75 + %s \\cdot 3,25}{%s} = %s$ (kg). \\\\
    Phương sai của mẫu số liệu ghép nhóm là: \\\\
    $s^2 = \\dfrac{1}{%s}\\left(%s \\cdot 1,25^2 + %s \\cdot 1,75^2 + %s \\cdot 2,25^2 + %s \\cdot 2,75^2 + %s \\cdot 3,25^2\\right) - \\overline{x}^2 \\approx %s$. \\\\
    Độ lệch chuẩn của mẫu số liệu ghép nhóm là: \\\\
    $s = \\sqrt{s^2} \\approx %s$ (kg).'''
                   % (str(n1), str(n2), str(n3), str(n4), str(n5),
                      str(n1), str(n2), str(n3), str(n4), str(n5), str(n),
                      str(n1), str(n2), str(n3), str(n4), str(n5), str(n), x_tb_str,
                      str(n), str(n1), str(n2), str(n3), str(n4), str(n5), ps_str,
                      kq_str))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) + '\\loigiai{ \n' + str(loigiai) + '}\n' '\\end{ex}\n \\end{minipage} \n\n')
    
    return content
