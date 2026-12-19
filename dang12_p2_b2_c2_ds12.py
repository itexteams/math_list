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
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
def bt_dang12_p2_b2_c2_ds12(self):
    def fmt_num(val, max_dec=2):
        d = Decimal(str(val))
        q = Decimal('10') ** (-max_dec)
        d = d.quantize(q, rounding=ROUND_HALF_UP)
        s = format(d, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    
    # Random dữ liệu bài toán
    while True:
        a0 = random.choice([80, 100, 120, 150])
        d = random.choice([40, 50])
        f1 = random.randint(3, 6)
        f2 = random.randint(8, 12)
        f3 = random.randint(12, 16)
        f4 = random.randint(6, 10)
        f5 = random.randint(3, 6)
        n = f1 + f2 + f3 + f4 + f5
        if n in [40, 50] and f1 < n / 4 < f1 + f2 and f1 + f2 + f3 < 3 * n / 4 < f1 + f2 + f3 + f4:
            # Đảm bảo số liệu đẹp
            c1, c2, c3, c4, c5 = a0 + d/2, a0 + 3*d/2, a0 + 5*d/2, a0 + 7*d/2, a0 + 9*d/2
            x_bar = (f1*c1 + f2*c2 + f3*c3 + f4*c4 + f5*c5) / n
            if (x_bar * 2) == int(x_bar * 2):
                break
    
    freqs = [f1, f2, f3, f4, f5]
    cs = [c1, c2, c3, c4, c5]
    bounds = [a0 + i * d for i in range(6)]
    a_max = bounds[5]
    
    # a) Khoảng biến thiên
    R = a_max - a0
    R_sai = R + d
    
    # b) Tứ phân vị và khoảng tứ phân vị
    pos_q1 = n / 4
    Q1 = bounds[1] + ((pos_q1 - f1) / f2) * d
    
    pos_q3 = 3 * n / 4
    cf3 = f1 + f2 + f3
    Q3 = bounds[3] + ((pos_q3 - cf3) / f4) * d
    
    delta_Q = Q3 - Q1
    delta_Q_sai = delta_Q + 10
    
    # c) Số trung bình và phương sai
    sum_fx = sum(f * c for f, c in zip(freqs, cs))
    x_bar = sum_fx / n
    
    sum_sq_diff = sum(f * ((c - x_bar) ** 2) for f, c in zip(freqs, cs))
    s2 = sum_sq_diff / n
    s2_sai = s2 + random.choice([50, 100, 125])
    
    # d) Giảm p%
    p = random.choice([10, 20, 25, 30])
    k = Decimal(str(100 - p)) / Decimal('100')
    k2 = k * k
    giam_pct = (Decimal('1') - k2) * Decimal('100')
    
    # Nội dung câu hỏi
    noidungcauhoi = ('''Lượng điện tiêu thụ trong một tháng của $%s$ hộ gia đình tại một khu dân cư được thống kê trong bảng sau:
    \\begin{center}
    \\begin{tabular}{|l|c|c|c|c|c|}
    \\hline
    \\textbf{Lượng điện (kWh)} & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ \\\\
    \\hline
    \\textbf{Số hộ} & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}''' % (
        n,
        bounds[0], bounds[1],
        bounds[1], bounds[2],
        bounds[2], bounds[3],
        bounds[3], bounds[4],
        bounds[4], bounds[5],
        f1, f2, f3, f4, f5
    ))
    
    ######################################################################## Nhận biết ############################################
    # Các đáp án
    nb_da_1_d = '\\True Khoảng biến thiên của mẫu số liệu ghép nhóm trên bằng $%s$ kWh' % (fmt_num(R))
    nb_da_1_s = 'Khoảng biến thiên của mẫu số liệu ghép nhóm trên bằng $%s$ kWh' % (fmt_num(R_sai))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    nb_da_1 = random.choice(list_nb_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_nb_1 = [nb_da_1]
    
    # Nội dung lời giải
    loigiai_nb_1 = ('''Khoảng biến thiên của mẫu số liệu ghép nhóm là hiệu giữa đầu mút phải của nhóm cuối cùng và đầu mút trái của nhóm đầu tiên: \\\\ $R = %s - %s = %s$ (kWh).''' % (bounds[5], bounds[0], fmt_num(R)))
    
    # Đưa các lời giải vào danh sách lời giải
    list_nb_2 = [loigiai_nb_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_nb = list(zip(list_nb_1, list_nb_2))
    random.shuffle(combined_nb)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    
    ######################################################################## Thông hiểu ############################################
    # Các đáp án
    th_da_1_d = '\\True Khoảng tứ phân vị của mẫu số liệu ghép nhóm trên bằng $%s$ kWh' % (fmt_num(delta_Q))
    th_da_1_s = 'Khoảng tứ phân vị của mẫu số liệu ghép nhóm trên bằng $%s$ kWh' % (fmt_num(delta_Q_sai))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    th_da_1 = random.choice(list_th_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_th_1 = [th_da_1]
    
    # Nội dung lời giải
    loigiai_th_1 = ('''Ta có cỡ mẫu là $n = %s$. \\\\ Tứ phân vị thứ nhất $Q_1$ nằm ở nhóm thứ hai $[%s; %s)$ (vì $\\dfrac{n}{4} = %s$ và $%s < %s < %s$): \\\\ $Q_1 = %s + \\dfrac{%s - %s}{%s} \\cdot %s = %s$ (kWh). \\\\ Tứ phân vị thứ ba $Q_3$ nằm ở nhóm thứ tư $[%s; %s)$ (vì $\\dfrac{3n}{4} = %s$ và $%s < %s < %s$): \\\\ $Q_3 = %s + \\dfrac{%s - %s}{%s} \\cdot %s = %s$ (kWh). \\\\ Khoảng tứ phân vị của mẫu số liệu ghép nhóm là: \\\\ $\\Delta_Q = Q_3 - Q_1 = %s - %s = %s$ (kWh).''' % (
        n,
        bounds[1], bounds[2], fmt_num(pos_q1), f1, fmt_num(pos_q1), f1 + f2,
        bounds[1], fmt_num(pos_q1), f1, f2, d, fmt_num(Q1),
        bounds[3], bounds[4], fmt_num(pos_q3), cf3, fmt_num(pos_q3), cf3 + f4,
        bounds[3], fmt_num(pos_q3), cf3, f4, d, fmt_num(Q3),
        fmt_num(Q3), fmt_num(Q1), fmt_num(delta_Q)
    ))
    
    # Đưa các lời giải vào danh sách lời giải
    list_th_2 = [loigiai_th_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_th = list(zip(list_th_1, list_th_2))
    random.shuffle(combined_th)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    
    ######################################################################## Vận dụng ############################################
    # Các đáp án
    vd_da_1_d = '\\True Phương sai của mẫu số liệu ghép nhóm trên bằng $%s$' % (fmt_num(s2))
    vd_da_1_s = 'Phương sai của mẫu số liệu ghép nhóm trên bằng $%s$' % (fmt_num(s2_sai))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    vd_da_1 = random.choice(list_vd_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_vd_1 = [vd_da_1]
    
    # Nội dung lời giải
    loigiai_vd_1 = ('''Giá trị đại diện của các nhóm lần lượt là $%s$; $%s$; $%s$; $%s$; $%s$. \\\\ Số trung bình của mẫu số liệu ghép nhóm là: \\\\ $\\overline{x} = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = \\dfrac{%s}{%s} = %s$. \\\\ Phương sai của mẫu số liệu ghép nhóm là: \\\\ $s^2 = \\dfrac{1}{%s}\\left[%s(%s - %s)^2 + %s(%s - %s)^2 + %s(%s - %s)^2 + %s(%s - %s)^2 + %s(%s - %s)^2\\right] = \\dfrac{%s}{%s} = %s$.''' % (
        fmt_num(c1), fmt_num(c2), fmt_num(c3), fmt_num(c4), fmt_num(c5),
        f1, fmt_num(c1), f2, fmt_num(c2), f3, fmt_num(c3), f4, fmt_num(c4), f5, fmt_num(c5), n, fmt_num(sum_fx), n, fmt_num(x_bar),
        n,
        f1, fmt_num(c1), fmt_num(x_bar),
        f2, fmt_num(c2), fmt_num(x_bar),
        f3, fmt_num(c3), fmt_num(x_bar),
        f4, fmt_num(c4), fmt_num(x_bar),
        f5, fmt_num(c5), fmt_num(x_bar),
        fmt_num(sum_sq_diff), n, fmt_num(s2)
    ))
    
    # Đưa các lời giải vào danh sách lời giải
    list_vd_2 = [loigiai_vd_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_vd = list(zip(list_vd_1, list_vd_2))
    random.shuffle(combined_vd)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    
    ######################################################################## Vận dụng cao ############################################
    # Các đáp án
    vdc_da_1_d = '\\True Sau khi lắp hệ thống điện mặt trời áp mái, lượng điện lấy từ lưới điện của mỗi hộ đều giảm $%s\\%%$ so với trước (đầu mút các nhóm cũng giảm $%s\\%%$ tương ứng, tần số giữ nguyên). Khi đó phương sai của mẫu số liệu ghép nhóm mới giảm $%s\\%%$ so với phương sai của mẫu số liệu ban đầu' % (p, p, fmt_num(giam_pct))
    vdc_da_1_s = 'Sau khi lắp hệ thống điện mặt trời áp mái, lượng điện lấy từ lưới điện của mỗi hộ đều giảm $%s\\%%$ so với trước (đầu mút các nhóm cũng giảm $%s\\%%$ tương ứng, tần số giữ nguyên). Khi đó phương sai của mẫu số liệu ghép nhóm mới giảm $%s\\%%$ so với phương sai của mẫu số liệu ban đầu' % (p, p, p)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    vdc_da_1 = random.choice(list_vdc_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_vdc_1 = [vdc_da_1]
    
    # Nội dung lời giải
    loigiai_vdc_1 = ('''Khi lượng điện tiêu thụ của mỗi hộ giảm $%s\\%%$ thì mỗi giá trị đại diện $c_i$ được thay bằng $c_i' = %s c_i$ (với tần số $n_i$ giữ nguyên). \\\\ Khi đó số trung bình mới là $\\overline{x}' = %s \\overline{x}$. \\\\ Phương sai của mẫu số liệu ghép nhóm mới là: \\\\ $(s')^2 = \\dfrac{1}{n} \\sum n_i (c_i' - \\overline{x}')^2 = \\dfrac{1}{n} \\sum n_i (%s c_i - %s \\overline{x})^2 = (%s)^2 \\cdot s^2 = %s s^2$. \\\\ Vậy phương sai của mẫu số liệu ghép nhóm mới giảm $100\\%% - %s\\%% = %s\\%%$ so với phương sai của mẫu số liệu ban đầu.''' % (
        p, fmt_num(k), fmt_num(k), fmt_num(k), fmt_num(k), fmt_num(k), fmt_num(k2), fmt_num(k2 * 100), fmt_num(giam_pct)
    ))
    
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
        '\\end{ex}\n \\end{minipage}\n\n'     )
    return content
