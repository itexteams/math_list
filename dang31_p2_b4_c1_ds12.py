import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, Subs, latex, Rational, diff, solve, Abs
import random
import math
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP
def bt_dang31_p2_b4_c1_ds12(self):
    # Khai báo biến
    x = symbols('x')
    
    # Random hệ số cho hàm phân thức y = f(x) = x + c + r^2 / (x - x0)
    # Với mẫu gốc: x0 = 2, r = 1, c = 1 => y = x + 1 + 1/(x - 2) = (x^2 - x - 1)/(x - 2)
    x0 = random.choice([-3, -2, -1, 1, 2, 3, 4])
    c = random.choice([-2, -1, 1, 2, 3])
    r = random.choice([1, 2, 3])
    # Đảm bảo x0 + c != 0 để tam giác tạo bởi tiệm cận đứng, tiệm cận xiên và trục hoành không suy biến
    while x0 + c == 0:
        c = random.choice([-2, -1, 1, 2, 3])
    
    # Khai triển tử số và mẫu số
    # y = x + c + r^2/(x - x0) = ((x+c)(x-x0) + r^2) / (x - x0)
    num = expand((x + c) * (x - x0) + r**2)
    den = x - x0
    f_func = num / den
    f_prime = diff(f_func, x)
    
    # Tiệm cận xiên: y = x + c
    tcx = x + c
    # Hai điểm cực trị: x1 = x0 - r (cực đại), x2 = x0 + r (cực tiểu)
    x_cd = x0 - r
    x_ct = x0 + r
    y_cd = f_func.subs(x, x_cd)
    y_ct = f_func.subs(x, x_ct)
    
    # Đoạn xét GTNN: [x0 + r/2; x0 + 2r] (tương ứng [5/2; 4] trong bài gốc)
    left_int = x0 + Rational(r, 2)
    right_int = x0 + 2 * r
    y_left = f_func.subs(x, left_int)
    y_right = f_func.subs(x, right_int)
    # GTNN trên đoạn này là tại x_ct = x0 + r
    y_min = y_ct
    
    # Diện tích tam giác tạo bởi TCĐ (x = x0), TCX (y = x + c) và Ox (y = 0)
    # Giao điểm: A(x0; 0), B(-c; 0), I(x0; x0 + c)
    x_B = -c
    y_I = x0 + c
    area = Rational(abs(x0 + c)**2, 2)
    area_wrong = abs(x0 + c)**2
    
    # Tạo mã TikZ bảng biến thiên có đóng khung
    bbt_tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line cap=butt, >=stealth]\n'
        '\\tkzTabInit[nocadre=false,lgt=1.2,espcl=2,deltacl=0.6]\n'
        '{$x$ /0.6, $y\'$ /0.6, $y$ /2}\n'
        '{$-\\infty$, $%s$, $%s$, $%s$, $+\\infty$}\n'
        '\\tkzTabLine{,+,0,-,d,-,0,+,}\n'
        '\\tkzTabVar{-/$-\\infty$, +/$%s$, -D+/$ -\\infty $/$ +\\infty $, -/$%s$, +/$+\\infty$}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (latex(x_cd), latex(x0), latex(x_ct), latex(y_cd), latex(y_ct))
    )
    
    # Nội dung câu hỏi
    noidungcauhoi = ('''Cho hàm số $y = f(x) = \\dfrac{%s}{%s}$.''' % (latex(num), latex(den)))
    
    ######################################################################## Nhận biết ############################################
    # Các đáp án
    nb_da_1_d = '\\True Hàm số đã cho đồng biến trên khoảng $(%s; +\\infty)$' % (latex(x_ct))
    nb_da_1_s = 'Hàm số đã cho nghịch biến trên khoảng $(%s; +\\infty)$' % (latex(x_ct))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    nb_da_1 = random.choice(list_nb_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_nb_1 = [nb_da_1]
    
    # Nội dung lời giải (có bảng biến thiên TikZ đóng khung)
    loigiai_nb_1 = ('''Tập xác định: $D = \\mathbb{R} \\setminus \\{%s\\}$. \\\\ Ta có $y' = \\dfrac{%s}{%s}$. \\\\ Cho $y' = 0 \\Leftrightarrow (%s)^2 - %s = 0 \\Leftrightarrow \\left[ \\begin{array}{l} x = %s \\\\ x = %s \\end{array} \\right.$. \\\\ Bảng biến thiên: \\\\ %s Từ bảng biến thiên, ta thấy $y' > 0$ với mọi $x \\in (-\\infty; %s) \\cup (%s; +\\infty)$ nên hàm số đồng biến trên khoảng $(%s; +\\infty)$.''' % (latex(x0), latex(expand((x - x0)**2 - r**2)), latex((x - x0)**2), latex(x - x0), latex(r**2), latex(x_cd), latex(x_ct), bbt_tikz, latex(x_cd), latex(x_ct), latex(x_ct)))
    
    # Đưa các lời giải vào danh sách lời giải
    list_nb_2 = [loigiai_nb_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_nb = list(zip(list_nb_1, list_nb_2))
    random.shuffle(combined_nb)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    
    ######################################################################## Thông hiểu ############################################
    # Các đáp án
    th_da_1_d = '\\True Hàm số đã cho đạt cực tiểu tại $x = %s$' % (latex(x_ct))
    th_da_1_s = 'Hàm số đã cho đạt cực đại tại $x = %s$' % (latex(x_ct))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    th_da_1 = random.choice(list_th_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_th_1 = [th_da_1]
    
    # Nội dung lời giải
    loigiai_th_1 = ('''Ta có $y' = 0 \\Leftrightarrow \\left[ \\begin{array}{l} x = %s \\\\ x = %s \\end{array} \\right.$. \\\\ Đạo hàm $y'$ đổi dấu từ âm sang dương khi đi qua $x = %s$ nên hàm số đạt cực tiểu tại $x = %s$.''' % (latex(x_cd), latex(x_ct), latex(x_ct), latex(x_ct)))
    
    # Đưa các lời giải vào danh sách lời giải
    list_th_2 = [loigiai_th_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_th = list(zip(list_th_1, list_th_2))
    random.shuffle(combined_th)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    
    ######################################################################## Vận dụng ############################################
    # Các đáp án
    vd_da_1_d = '\\True Giá trị nhỏ nhất của hàm số đã cho trên đoạn $\\left[%s; %s\\right]$ bằng $%s$' % (latex(left_int), latex(right_int), latex(y_min))
    vd_da_1_s = 'Giá trị nhỏ nhất của hàm số đã cho trên đoạn $\\left[%s; %s\\right]$ bằng $%s$' % (latex(left_int), latex(right_int), latex(y_left))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    vd_da_1 = random.choice(list_vd_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_vd_1 = [vd_da_1]
    
    # Nội dung lời giải
    loigiai_vd_1 = ('''Xét trên đoạn $\\left[%s; %s\\right]$, hàm số liên tục và có $y' = 0 \\Leftrightarrow x = %s \\in \\left[%s; %s\\right]$. \\\\ Ta có $f\\left(%s\\right) = %s$; $f(%s) = %s$; $f(%s) = %s$. \\\\ Vậy $\\min\\limits_{\\left[%s; %s\\right]} f(x) = %s$ (đạt được tại $x = %s$).''' % (latex(left_int), latex(right_int), latex(x_ct), latex(left_int), latex(right_int), latex(left_int), latex(y_left), latex(x_ct), latex(y_min), latex(right_int), latex(y_right), latex(left_int), latex(right_int), latex(y_min), latex(x_ct)))
    
    # Đưa các lời giải vào danh sách lời giải
    list_vd_2 = [loigiai_vd_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_vd = list(zip(list_vd_1, list_vd_2))
    random.shuffle(combined_vd)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    
    ######################################################################## Vận dụng cao ############################################
    # Các đáp án
    vdc_da_1_d = '\\True Hai đường tiệm cận của đồ thị hàm số đã cho cùng với trục hoành tạo thành một tam giác có diện tích bằng $%s$' % (latex(area))
    vdc_da_1_s = 'Hai đường tiệm cận của đồ thị hàm số đã cho cùng với trục hoành tạo thành một tam giác có diện tích bằng $%s$' % (latex(area_wrong))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    vdc_da_1 = random.choice(list_vdc_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_vdc_1 = [vdc_da_1]
    
    # Nội dung lời giải
    loigiai_vdc_1 = ('''Ta có $f(x) = \\dfrac{%s}{%s} = %s + \\dfrac{%s}{%s}$. \\\\ Đồ thị hàm số có đường tiệm cận đứng là $d_1: x = %s$ và đường tiệm cận xiên là $d_2: y = %s$. \\\\ Gọi $A = d_1 \\cap Ox \\Rightarrow A(%s; 0)$, $B = d_2 \\cap Ox \\Rightarrow B(%s; 0)$, $I = d_1 \\cap d_2 \\Rightarrow I(%s; %s)$. \\\\ Ta có $AB = |%s - (%s)| = %s$ và $d(I, Ox) = |%s| = %s$. \\\\ Diện tích tam giác $IAB$ là $S = \\dfrac{1}{2} \\cdot AB \\cdot d(I, Ox) = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s$.''' % (latex(num), latex(den), latex(tcx), latex(r**2), latex(den), latex(x0), latex(tcx), latex(x0), latex(x_B), latex(x0), latex(y_I), latex(x0), latex(x_B), latex(abs(x0 + c)), latex(y_I), latex(abs(y_I)), latex(abs(x0 + c)), latex(abs(y_I)), latex(area)))
    
    # Đưa các lời giải vào danh sách lời giải
    list_vdc_2 = [loigiai_vdc_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))
    random.shuffle(combined_vdc)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)
    
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)
    
    # Lặp đến khi đáp án có từ 1 đến 3 đúng
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
    
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)
    
        if 1 <= true_count <= 3:
            break
    
    # Gán lại vào list
    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]
    
    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))
    
    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)
    
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers_nb[0]) + '}\n'
        '{' + str(shuffled_answers_th[0]) + '}\n'
        '{' + str(shuffled_answers_vd[0]) + '}\n'
        '{' + str(shuffled_answers_vdc[0]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
        '\\item ' + str(shuffled_solutions_th[0]) + '\n'
        '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
        '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n'    )
    return content
