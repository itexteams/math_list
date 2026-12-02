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

def bt_dang17_p2_b2_c4_ds10(self):
    # Khai báo biến
    x = symbols('x')
    
    # Random các thông số thực tế cho cổng Parabol sao cho số liệu đẹp
    while True:
        half_W = random.choice([4, 5, 6])  # Nửa chiều rộng chân cổng (m)
        W = 2 * half_W  # Khoảng cách hai chân cổng (m)
        h_real = random.choice([9, 10, 12, 15, 16])  # Chiều cao đỉnh cổng (m)
        d = Rational(1, 2)  # Khoảng cách từ điểm đo đến chân cổng (0.5 m)
        x0 = half_W - d
    
        # Phương trình parabol: y = a*x^2 + h_real, qua (half_W, 0) => a = -h_real / (half_W^2)
        a_coef = Rational(-h_real, half_W**2)
        y0 = a_coef * (x0**2) + h_real
    
        # Đảm bảo y0 là số thập phân hữu hạn đẹp (tối đa 2 chữ số thập phân)
        if (y0 * 100).is_integer and y0 > 0:
            break
    
    # Kết quả bạn An tính sai lệch 1m so với thực tế
    h_an = h_real - 1 if random.choice([True, False]) else h_real + 1
    y0_float = float(y0)
    parabola_func = a_coef * x**2 + h_real
    
    # Độ cao cắt ngang cổng để tính bề rộng thông thủy (Vận dụng cao)
    h_cut = Rational(3 * h_real, 4)
    width_cut = half_W
    
    # Nội dung câu hỏi
    noidungcauhoi = ('''Một cổng chào có dạng hình parabol, khoảng cách giữa hai chân cổng trên mặt đất là $%s\\text{ m}$. Chọn hệ trục tọa độ $Oxy$ sao cho gốc $O$ là trung điểm của đoạn thẳng nối hai chân cổng, trục $Ox$ nằm trên mặt đất và trục $Oy$ hướng thẳng đứng lên trên (đơn vị trên mỗi trục là mét). Người ta đo được chiều cao của cổng tại điểm trên mặt đất cách một chân cổng $0{,}5\\text{ m}$ là $%s\\text{ m}$. Bạn An dựa vào số liệu này và tính được chiều cao của cổng (tính từ mặt đất đến đỉnh cổng) là $%s\\text{ m}$.''' % (latex(W), str(y0_float).replace('.', '{,}'), latex(h_an)))
    
    ######################################################################## Nhận biết ############################################
    # Các đáp án
    nb_da_1_d = '\\True Trong hệ trục tọa độ đã chọn, tọa độ hai chân cổng là $A(-%s; 0)$ và $B(%s; 0)$' % (latex(half_W), latex(half_W))
    nb_da_1_s = 'Trong hệ trục tọa độ đã chọn, tọa độ hai chân cổng là $A(0; 0)$ và $B(%s; 0)$' % (latex(W))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    nb_da_1 = random.choice(list_nb_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_nb_1 = [nb_da_1]
    
    # Nội dung lời giải
    loigiai_nb_1 = ('''Vì gốc tọa độ $O$ là trung điểm đoạn nối hai chân cổng và khoảng cách giữa hai chân cổng là $%s\\text{ m}$ nên hai chân cổng nằm trên trục $Ox$ và đối xứng qua $O$, có tọa độ là $A(-%s; 0)$ và $B(%s; 0)$.''' % (latex(W), latex(half_W), latex(half_W)))
    
    # Đưa các lời giải vào danh sách lời giải
    list_nb_2 = [loigiai_nb_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_nb = list(zip(list_nb_1, list_nb_2))
    
    # Xáo trộn danh sách kết hợp
    random.shuffle(combined_nb)
    
    # Tách lại danh sách đã xáo trộn thành các danh sách đáp án và lời giải
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    
    ######################################################################## Thông hiểu ############################################
    # Các đáp án
    th_da_1_d = '\\True Điểm nằm trên cổng ứng với vị trí cách chân cổng $0{,}5\\text{ m}$ có tọa độ là $M\\left(%s; %s\\right)$' % (latex(x0), str(y0_float).replace('.', '{,}'))
    th_da_1_s = 'Điểm nằm trên cổng ứng với vị trí cách chân cổng $0{,}5\\text{ m}$ có tọa độ là $M\\left(0{,}5; %s\\right)$' % (str(y0_float).replace('.', '{,}'))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    th_da_1 = random.choice(list_th_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_th_1 = [th_da_1]
    
    # Nội dung lời giải
    loigiai_th_1 = ('''Vị trí trên mặt đất cách một chân cổng $0{,}5\\text{ m}$ sẽ cách gốc tọa độ $O$ một khoảng là $%s - 0{,}5 = %s\\text{ m}$. Do đó điểm tương ứng trên parabol có tọa độ là $M\\left(%s; %s\\right)$.''' % (latex(half_W), str(float(x0)).replace('.', '{,}'), latex(x0), str(y0_float).replace('.', '{,}')))
    
    # Đưa các lời giải vào danh sách lời giải
    list_th_2 = [loigiai_th_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_th = list(zip(list_th_1, list_th_2))
    
    # Xáo trộn danh sách kết hợp
    random.shuffle(combined_th)
    
    # Tách lại danh sách đã xáo trộn thành các danh sách đáp án và lời giải
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    
    ######################################################################## Vận dụng ############################################
    # Các đáp án
    vd_da_1_s = '\\True Chiều cao thực tế của cổng parabol là $%s\\text{ m}$, do đó kết quả bạn An tính được là không chính xác' % (latex(h_real))
    vd_da_1_d = 'Chiều cao thực tế của cổng parabol đúng bằng $%s\\text{ m}$ như bạn An đã tính' % (latex(h_an))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    vd_da_1 = random.choice(list_vd_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_vd_1 = [vd_da_1]
    
    # Nội dung lời giải
    loigiai_vd_1 = ('''Parabol có trục đối xứng là $Oy$ nên có phương trình dạng $y = ax^2 + c$ ($a < 0$). \\\\ Vì parabol đi qua $B(%s; 0)$ và $M\\left(%s; %s\\right)$ nên ta có hệ phương trình: $\\begin{cases} %sa + c = 0 \\\\ \\left(%s\\right)^2 a + c = %s \\end{cases} \\Leftrightarrow \\begin{cases} a = %s \\\\ c = %s \\end{cases}$. \\\\ Vậy chiều cao của cổng là $c = %s\\text{ m}$, nên kết quả $%s\\text{ m}$ của bạn An là không chính xác.''' % (latex(half_W), latex(x0), str(y0_float).replace('.', '{,}'), latex(half_W**2), latex(x0), str(y0_float).replace('.', '{,}'), latex(a_coef), latex(h_real), latex(h_real), latex(h_an)))
    
    # Đưa các lời giải vào danh sách lời giải
    list_vd_2 = [loigiai_vd_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_vd = list(zip(list_vd_1, list_vd_2))
    
    # Xáo trộn danh sách kết hợp
    random.shuffle(combined_vd)
    
    # Tách lại danh sách đã xáo trộn thành các danh sách đáp án và lời giải
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    
    ######################################################################## Vận dụng cao ############################################
    # Các đáp án
    vdc_da_1_s = '\\True Ở độ cao $%s\\text{ m}$ so với mặt đất, bề rộng theo phương ngang của cổng là $%s\\text{ m}$' % (str(float(h_cut)).replace('.', '{,}'), latex(width_cut))
    vdc_da_1_d = 'Ở độ cao $%s\\text{ m}$ so với mặt đất, bề rộng theo phương ngang của cổng là $%s\\text{ m}$' % (str(float(h_cut)).replace('.', '{,}'), str(float(Rational(half_W, 2))).replace('.', '{,}'))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    vdc_da_1 = random.choice(list_vdc_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_vdc_1 = [vdc_da_1]
    
    # Nội dung lời giải
    loigiai_vdc_1 = ('''Phương trình của parabol là $y = %s$. \\\\ Tại độ cao $y = %s\\text{ m}$, ta có: $%s = %s \\Leftrightarrow x^2 = %s \\Leftrightarrow x = \\pm %s$. \\\\ Vậy bề rộng của cổng ở độ cao này là $2 \\cdot %s = %s\\text{ m}$.''' % (latex(parabola_func), str(float(h_cut)).replace('.', '{,}'), latex(parabola_func), latex(h_cut), latex(Rational(half_W**2, 4)), latex(Rational(half_W, 2)), latex(Rational(half_W, 2)), latex(width_cut)))
    
    # Đưa các lời giải vào danh sách lời giải
    list_vdc_2 = [loigiai_vdc_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))
    
    # Xáo trộn danh sách kết hợp
    random.shuffle(combined_vdc)
    
    # Tách lại danh sách đã xáo trộn thành các danh sách đáp án và lời giải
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
    content = ('\\begin{minipage}{\\textwidth} \n'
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
    '\\end{ex}\n \\end{minipage}\n\n')       
    return content