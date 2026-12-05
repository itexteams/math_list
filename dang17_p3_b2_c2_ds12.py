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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def bt_dang17_p3_b2_c2_ds12(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            h = random.choice([5, 10])
            a0 = random.choice([0, 5, 10])
            a1 = a0 + h
            a2 = a1 + h
            a3 = a2 + h
            a4 = a3 + h
            a5 = a4 + h
    
            n2 = randint(8, 25) * 10
            n3 = randint(10, 30) * 10
            n4 = randint(1, 5) * 10
    
            # Chọn x trong khoảng từ 10 đến 150 sao cho N chia hết cho 4 và Q1 nằm trong nhóm [a1; a2)
            x_val = randint(15, 95)
            # Tìm tổng N chia hết cho 4 sao cho x_val < N/4 < x_val + n2
            min_N = max(x_val * 4 + 4, x_val + n2 + n3 + n4 + 10)
            max_N = (x_val + n2) * 4 - 4
            if min_N > max_N:
                continue
            # Chọn N là bội của 4
            possible_N = [n for n in range(min_N, max_N + 1) if n % 4 == 0]
            if not possible_N:
                continue
            N = random.choice(possible_N)
            y_val = N - (x_val + n2 + n3 + n4)
            if y_val < 10:
                continue
    
            # Tính tứ phân vị thứ nhất Q1
            Q1 = Rational(a1) + Rational(Rational(N, 4) - x_val, n2) * h
            # Rút gọn phân số Q1 đẹp (mẫu số <= 20)
            if Q1.q <= 20:
                break
    
        # Các giá trị đại diện của các nhóm
        c1 = Rational(a0 + a1, 2)
        c2 = Rational(a1 + a2, 2)
        c3 = Rational(a2 + a3, 2)
        c4 = Rational(a3 + a4, 2)
        c5 = Rational(a4 + a5, 2)
    
        # Số trung bình
        mean_val = Rational(x_val * c1 + n2 * c2 + n3 * c3 + n4 * c4 + y_val * c5, N)
    
        # Phương sai
        var_val = Rational(
            x_val * (c1 - mean_val)**2
            + n2 * (c2 - mean_val)**2
            + n3 * (c3 - mean_val)**2
            + n4 * (c4 - mean_val)**2
            + y_val * (c5 - mean_val)**2,
            N
        )
    
        # Độ lệch chuẩn
        std_val = math.sqrt(float(var_val))
        number = Decimal(str(std_val))
        kq = number.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')
    
        N_div_4 = int(N // 4)
        sum_known = n2 + n3 + n4
        sum_xy = N - sum_known
    
        # Định dạng số trung bình dạng phân số hoặc thập phân cho đẹp
        mean_latex = latex(mean_val)
        c1_latex = latex(c1)
        c2_latex = latex(c2)
        c3_latex = latex(c3)
        c4_latex = latex(c4)
        c5_latex = latex(c5)
    
        # Nội dung câu hỏi
        noidungcauhoi = (
            '''Khảo sát quãng đường di chuyển (đơn vị: km) trong một ca làm việc của $%s$ tài xế xe công nghệ tại Thành phố Hồ Chí Minh, ta nhận được bảng số liệu như sau:
    \\begin{center}
    \\begin{tabular}{|c|c|c|c|c|c|}
    \\hline
    Quãng đường (km) & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ \\\\
    \\hline
    Số tài xế & $x$ & $%s$ & $%s$ & $%s$ & $y$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    Biết tứ phân vị thứ nhất của mẫu số liệu ghép nhóm trên là $Q_1 = %s$. Tính độ lệch chuẩn của mẫu số liệu ghép nhóm trên (làm tròn kết quả đến hàng phần chục).'''
            % (
                N,
                a0, a1, a1, a2, a2, a3, a3, a4, a4, a5,
                n2, n3, n4,
                latex(Q1)
            )
        )
    
        # Nội dung lời giải
        loigiai = (
            '''Cỡ mẫu của mẫu số liệu là $n = %s$. \\\\
    Từ bảng số liệu, ta có phương trình: $x + %s + %s + %s + y = %s \\Leftrightarrow x + y = %s$ $(1)$. \\\\
    Gọi $x_1; x_2; \\ldots; x_{%s}$ là mẫu số liệu gốc được xếp theo thứ tự không giảm. \\\\
    Tứ phân vị thứ nhất $Q_1$ của mẫu số liệu gốc là $x_{%s}$. \\\\
    Vì $Q_1 = %s \\in [%s; %s)$ nên nhóm chứa tứ phân vị thứ nhất là $[%s; %s)$. \\\\
    Ta có công thức tính tứ phân vị thứ nhất của mẫu số liệu ghép nhóm: \\\\
    $$Q_1 = %s + \\dfrac{\\dfrac{%s}{4} - x}{%s} \\cdot %s = %s \\Leftrightarrow %s + \\dfrac{%s - x}{%s} \\cdot %s = %s \\Leftrightarrow x = %s.$$ \\\\
    Thay $x = %s$ vào $(1)$, ta được $y = %s - %s = %s$. \\\\
    Ta có bảng giá trị đại diện của các nhóm như sau:
    \\begin{center}
    \\begin{tabular}{|c|c|c|c|c|c|}
    \\hline
    Quãng đường (km) & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ \\\\
    \\hline
    Giá trị đại diện & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    Số tài xế & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    Số trung bình của mẫu số liệu ghép nhóm là: \\\\
    $$\\overline{x} = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = %s.$$ \\\\
    Phương sai của mẫu số liệu ghép nhóm là: \\\\
    $s^2 = \\dfrac{%s \\cdot \\left(%s - %s\\right)^2 + %s \\cdot \\left(%s - %s\\right)^2 + %s \\cdot \\left(%s - %s\\right)^2 + %s \\cdot \\left(%s - %s\\right)^2 + %s \\cdot \\left(%s - %s\\right)^2}{%s} \\\\= %s.$ \\\\
    Độ lệch chuẩn của mẫu số liệu ghép nhóm là: \\\\
    $$s = \\sqrt{s^2} = \\sqrt{%s} \\approx %s.$$'''
            % (
                N,
                n2, n3, n4, N, sum_xy,
                N,
                N_div_4,
                latex(Q1), a1, a2, a1, a2,
                a1, N, n2, h, latex(Q1),
                a1, N_div_4, n2, h, latex(Q1), x_val,
                x_val, sum_xy, x_val, y_val,
                a0, a1, a1, a2, a2, a3, a3, a4, a4, a5,
                c1_latex, c2_latex, c3_latex, c4_latex, c5_latex,
                x_val, n2, n3, n4, y_val,
                x_val, c1_latex, n2, c2_latex, n3, c3_latex, n4, c4_latex, y_val, c5_latex, N, mean_latex,
                x_val, c1_latex, mean_latex, n2, c2_latex, mean_latex, n3, c3_latex, mean_latex, n4, c4_latex, mean_latex, y_val, c5_latex, mean_latex, N, latex(var_val),
                latex(var_val), str(kq_str)
            )
        )
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) + '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n')
    return content

