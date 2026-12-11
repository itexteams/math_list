import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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


def bt_dang29_p3_b2_c3_ds10(self):
    def format_so(val):
        if val == int(val):
            return str(int(val))
        s = f"{val:.4f}".rstrip('0').rstrip('.')
        return s.replace('.', ',')
    
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            a1 = randint(1, 5)
            a2 = randint(a1 + 1, a1 + 4)
            # Khoảng chứa x: a2 <= x <= a4 (với a4 = a2 + d_x, d_x >= 1)
            dx = randint(2, 4)
            a4 = a2 + dx
            a5 = randint(a4 + 1, a4 + 4)
            # Khoảng chứa y: a5 <= y <= a7 (với a7 = a5 + d_y, d_y >= 1)
            dy = randint(2, 5)
            a7 = a5 + dy
            a8 = randint(a7 + 1, a7 + 4)
            
            # Chọn tổng x + y = S sao cho có ít nhất 2 cặp (x; y) nguyên thỏa mãn
            # x thuộc [a2, a4], y thuộc [a5, a7]
            min_S = a2 + a5
            max_S = a4 + a7
            if max_S - min_S < 2:
                continue
            S = randint(min_S + 1, max_S - 1)
            
            # Tìm tất cả các cặp (x, y) nguyên thỏa mãn
            pairs = []
            for xi in range(a2, a4 + 1):
                yi = S - xi
                if a5 <= yi <= a7:
                    pairs.append((xi, yi))
            
            if len(pairs) < 2:
                continue
            
            # Cặp làm cho y - x lớn nhất là cặp có x nhỏ nhất, y lớn nhất
            x_best, y_best = pairs[0]
            
            # Tính Q1, Q3, delta_Q tại cặp tốt nhất
            q1_val = (a2 + x_best) / 2
            q3_val = (y_best + a7) / 2
            dq_val = q3_val - q1_val
            
            # Ngưỡng dưới và ngưỡng trên
            lower_bound = q1_val - 1.5 * dq_val
            upper_bound = q3_val + 1.5 * dq_val
            
            # Kiểm tra a1 >= lower_bound và a8 <= upper_bound
            if a1 < lower_bound or a8 > upper_bound:
                continue
            
            # Chọn giá trị bất thường duy nhất a9 > upper_bound và chia hết cho 9 (tổng 9 số chia hết cho 9)
            sum_8 = a1 + a2 + a4 + a5 + a7 + a8 + S
            min_a9 = max(a8 + 2, int(math.floor(upper_bound)) + 1)
            # Tìm số nhỏ nhất >= min_a9 sao cho (sum_8 + a9) chia hết cho 9
            rem = (sum_8 + min_a9) % 9
            if rem != 0:
                a9 = min_a9 + (9 - rem)
            else:
                a9 = min_a9
                
            if a9 <= upper_bound:
                continue
                
            total_sum = sum_8 + a9
            mean_val = total_sum // 9
            
            # Hệ số biểu thức P = c1*x + c2*y
            c1 = randint(1, 3)
            c2 = randint(1, 3)
            P_val = c1 * x_best + c2 * y_best
            
            if -999 < P_val < 9999:
                break
    
        # Chuỗi biểu thức P
        term1 = "x" if c1 == 1 else f"{c1}x"
        term2 = "y" if c2 == 1 else f"{c2}y"
        bieuthuc_P = f"{term1} + {term2}"
        
        # Chuỗi thay số tính P
        sub1 = f"{x_best}" if c1 == 1 else f"{c1} \\cdot {x_best}"
        sub2 = f"{y_best}" if c2 == 1 else f"{c2} \\cdot {y_best}"
        tinh_P_str = f"{sub1} + {sub2} = {P_val}"
        
        # Chuỗi các cặp (x; y) thỏa mãn
        pairs_str = ", ".join([f"({px}; {py})" for px, py in pairs])
        
        # Chuỗi tử số rút gọn của Delta_Q: (y + a7) - (a2 + x) = y - x + (a7 - a2)
        diff_const = a7 - a2
        if diff_const > 0:
            num_dq = f"y - x + {diff_const}"
        elif diff_const < 0:
            num_dq = f"y - x - {abs(diff_const)}"
        else:
            num_dq = "y - x"
            
        q1_str = format_so(q1_val)
        q3_str = format_so(q3_val)
        dq_str = format_so(dq_val)
        lb_str = format_so(lower_bound)
        ub_str = format_so(upper_bound)
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Một mẫu số liệu gồm $9$ số nguyên dương được sắp xếp theo thứ tự không giảm như sau:
    $$%s;\\ %s;\\ x;\\ %s;\\ %s;\\ y;\\ %s;\\ %s;\\ %s$$
    Biết rằng số trung bình cộng của mẫu số liệu bằng $%s$ và giá trị $%s$ là giá trị bất thường duy nhất của mẫu số liệu đó. Khi khoảng tứ phân vị $\\Delta_Q$ đạt giá trị lớn nhất, hãy tính giá trị của biểu thức $P = %s$.'''
                         %(a1, a2, a4, a5, a7, a8, a9,
                           mean_val, a9, bieuthuc_P
                         ))
        
        # Nội dung lời giải
        loigiai = ('''\\begin{itemize}
    \\item \\textbf{Thiết lập điều kiện từ số trung bình cộng:} \\\\
    Mẫu số liệu có $n = 9$ và số trung bình cộng $\\overline{x} = %s$, suy ra tổng của $9$ số là $9 \\cdot %s = %s$. Ta có phương trình:
    $$%s + %s + x + %s + %s + y + %s + %s + %s = %s \\Leftrightarrow x + y = %s \\quad (1)$$
    \\item \\textbf{Xác định điều kiện của $x, y$ theo thứ tự sắp xếp:} \\\\
    Vì mẫu số liệu được sắp xếp không giảm và $x, y \\in \\mathbb{Z}^+$ nên:
    $$%s \\le x \\le %s \\quad \\text{và} \\quad %s \\le y \\le %s$$
    Kết hợp với $x + y = %s$, ta có các cặp $(x; y)$ thỏa mãn là $%s$.
    \\item \\textbf{Tính khoảng tứ phân vị theo $x, y$:} \\\\
    Với $n = 9$, tứ phân vị thứ hai là số đứng thứ $5$: $Q_2 = %s$. \\\\
    Nửa dữ liệu bên trái gồm $4$ số: $%s;\\ %s;\\ x;\\ %s$. Suy ra tứ phân vị thứ nhất là:
    $$Q_1 = \\frac{%s + x}{2}$$
    Nửa dữ liệu bên phải gồm $4$ số: $y;\\ %s;\\ %s;\\ %s$. Suy ra tứ phân vị thứ ba là:
    $$Q_3 = \\frac{y + %s}{2}$$
    Khoảng tứ phân vị của mẫu số liệu là:
    $$\\Delta_Q = Q_3 - Q_1 = \\frac{%s}{2}$$
    \\item \\textbf{Sử dụng điều kiện giá trị bất thường và tìm giá trị lớn nhất của $\\Delta_Q$:} \\\\
    Để $\\Delta_Q$ lớn nhất thì $y - x$ phải lớn nhất. Trong các cặp tìm được ở trên, cặp $(x; y) = (%s; %s)$ cho giá trị lớn nhất là:
    $$\\Delta_Q = \\frac{%s - %s + %s}{2} = %s$$
    Kiểm tra lại điều kiện giá trị bất thường với $Q_1 = %s$ và $Q_3 = %s$:
    \\begin{itemize}
    \\item Ngưỡng dưới: $Q_1 - 1,5\\Delta_Q = %s - 1,5 \\cdot %s = %s$ (không có giá trị nào nhỏ hơn $%s$).
    \\item Ngưỡng trên: $Q_3 + 1,5\\Delta_Q = %s + 1,5 \\cdot %s = %s$. \\\\
    Ta thấy chỉ có duy nhất giá trị $%s > %s$ nên thỏa mãn điều kiện bài toán.
    \\end{itemize}
    \\item \\textbf{Tính giá trị biểu thức:} \\\\
    Với $x = %s$ và $y = %s$, ta có:
    $$P = %s$$
    \\end{itemize}'''
                   %(mean_val, mean_val, total_sum,
                     a1, a2, a4, a5, a7, a8, a9, total_sum, S,
                     a2, a4, a5, a7,
                     S, pairs_str,
                     a5,
                     a1, a2, a4,
                     a2,
                     a7, a8, a9,
                     a7,
                     num_dq,
                     x_best, y_best,
                     y_best, x_best, diff_const, dq_str,
                     q1_str, q3_str,
                     q1_str, dq_str, lb_str, lb_str,
                     q3_str, dq_str, ub_str,
                     a9, ub_str,
                     x_best, y_best,
                     tinh_P_str
                   ))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(P_val))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) + '\\loigiai{ \n' + str(loigiai) + '}\n' '\\end{ex}\n \\end{minipage} \n\n')
    return content

