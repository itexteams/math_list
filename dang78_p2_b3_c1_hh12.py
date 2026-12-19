import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
def bt_dang78_p2_b3_c1_hh12(self):
    # Hàm định dạng số thập phân sang dấu phẩy chuẩn Việt Nam (loại bỏ .0 nếu là số nguyên)
    def fmt_num(val):
        if isinstance(val, int):
            return str(val)
        d = Decimal(str(val)).normalize()
        s = format(d, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    
    def round_num(val, digits=2):
        q = '0.' + '0' * digits if digits > 0 else '0'
        d = Decimal(str(val)).quantize(Decimal(q), rounding=ROUND_HALF_UP)
        return fmt_num(d)
    
    # Random kích thước phòng học
    AB = random.choice([6, 8, 10, 12])
    AD = random.choice([4, 6, 8])
    while AD >= AB:
        AD = random.choice([4, 6, 8])
    
    # Chiều cao AA' và chiều dài dây treo d (đảm bảo số đẹp, chia hết cho 0,1)
    AA_int = random.choice([32, 34, 36, 38, 40, 42])
    AA = Decimal(AA_int) / Decimal(10)
    
    d_int = random.choice([4, 5, 6, 7, 8])
    d = Decimal(d_int) / Decimal(10)
    
    # Tọa độ các điểm
    # O trùng A(0; 0; 0)
    # B(AB; 0; 0), D(0; AD; 0), A'(0; 0; AA)
    # C(AB; AD; 0), C'(AB; AD; AA)
    # H là tâm trần nhà A'B'C'D' => H(AB/2; AD/2; AA)
    # I là bóng đèn => I(AB/2; AD/2; AA - d)
    xH = Decimal(AB) / Decimal(2)
    yH = Decimal(AD) / Decimal(2)
    zH = AA
    zI = AA - d
    
    # Tính khoảng cách IB
    # IB = sqrt((xI - xB)^2 + (yI - yB)^2 + (zI - zB)^2)
    dx = xH - Decimal(AB)
    dy = yH
    dz = zI
    IB_sq = dx * dx + dy * dy + dz * dz
    IB = float(IB_sq.sqrt())
    
    # Ngưỡng so sánh ở ý d) (chọn số nguyên gần nhất)
    IB_threshold = math.floor(IB)
    if IB_threshold == IB:
        IB_threshold = IB_threshold - 1
    
    # Chuỗi hiển thị các số
    s_AB = fmt_num(AB)
    s_AD = fmt_num(AD)
    s_AA = fmt_num(AA)
    s_d = fmt_num(d)
    s_xH = fmt_num(xH)
    s_yH = fmt_num(yH)
    s_zI = fmt_num(zI)
    s_IB_sq = fmt_num(IB_sq)
    s_IB = round_num(IB, 2)
    s_IB_thresh = fmt_num(IB_threshold)
    
    # Hình vẽ TikZ 100% giống ảnh cung cấp, màu black, nét 1pt, điểm 1pt
    hinhve = (
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (-1.5,-1.5);\n'
        '\\coordinate (D) at (3,0);\n'
        '\\coordinate (C) at (1.5,-1.5);\n'
        '\\coordinate (A1) at (0,2);\n'
        '\\coordinate (B1) at (-1.5,0.5);\n'
        '\\coordinate (D1) at (3,2);\n'
        '\\coordinate (C1) at (1.5,0.5);\n'
        '\\coordinate (H) at ($(A1)!0.5!(C1)$);\n'
        '\\coordinate (I) at ($(H)+(0,-0.45)$);\n'
        '\\coordinate (x_end) at (-2.1,-2.1);\n'
        '\\coordinate (y_end) at (4.1,0);\n'
        '\\coordinate (z_end) at (0,3.1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\draw[line width=1pt] (B)--(C)--(D) (A1)--(B1)--(C1)--(D1)--cycle (B)--(B1) (C)--(C1) (D)--(D1);\n'
        '\\draw[line width=1pt] (A1)--(C1) (B1)--(D1);\n'
        '\\draw[line width=1pt, ->] (B)--(x_end) node[left] {$x$};\n'
        '\\draw[line width=1pt, ->] (D)--(y_end) node[below] {$y$};\n'
        '\\draw[line width=1pt, ->] (A1)--(z_end) node[left] {$z$};\n'
        '\\draw[line width=1pt] (H)--(I);\n'
        '\\draw[line width=1pt, fill=white] (I) circle (3pt);\n'
        '\\fill (A) circle (1pt) node[left] {$O \\equiv A$};\n'
        '\\fill (B) circle (1pt) node[left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (A1) circle (1pt) node[left] {$A\'$};\n'
        '\\fill (B1) circle (1pt) node[left] {$B\'$};\n'
        '\\fill (C1) circle (1pt) node[right] {$C\'$};\n'
        '\\fill (D1) circle (1pt) node[above right] {$D\'$};\n'
        '\\fill (H) circle (1pt) node[above right] {$H$};\n'
        '\\fill (I) circle (1pt) node[left] {$I$};'
        '\\end{tikzpicture}\n'
    )
    
    # Nội dung câu hỏi
    noidungcauhoi = (
        '''\\immini{Một phòng học có dạng hình hộp chữ nhật $ABCD.A'B'C'D'$ với chiều dài $AB = %s$ m, chiều rộng $AD = %s$ m và chiều cao $AA' = %s$ m. Chọn hệ trục tọa độ $Oxyz$ như hình bên: gốc $O$ trùng với $A$, các điểm $B$, $D$, $A'$ lần lượt thuộc các tia $Ox$, $Oy$, $Oz$ (đơn vị trên mỗi trục là mét). Một bóng đèn được treo bằng một sợi dây thẳng đứng dài $%s$ m, đầu trên của dây gắn tại tâm $H$ của hình chữ nhật $A'B'C'D'$ (trần nhà). Coi bóng đèn là điểm $I$ ở đầu dưới của sợi dây.}{%s}'''
        % (s_AB, s_AD, s_AA, s_d, hinhve)
    )
    
    ######################################################################## Nhận biết ############################################
    # Ý a: Điểm C' có tọa độ là (AB; AD; AA)
    nb_da_1_d = '\\True Điểm $C\'$ có tọa độ là $(%s; %s; %s)$' % (s_AB, s_AD, s_AA)
    nb_da_1_s = 'Điểm $C\'$ có tọa độ là $(%s; %s; %s)$' % (s_AD, s_AB, s_AA)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    nb_da_1 = random.choice(list_nb_da_1)
    
    list_nb_1 = [nb_da_1]
    
    loigiai_nb_1 = (
        '''Vì gốc $O \\equiv A(0; 0; 0)$ và các điểm $B$, $D$, $A'$ lần lượt thuộc các tia $Ox$, $Oy$, $Oz$ nên $B(%s; 0; 0)$, $D(0; %s; 0)$, $A'(0; 0; %s)$. \\\\ Do $ABCD.A'B'C'D'$ là hình hộp chữ nhật nên tọa độ điểm $C'$ là $C'(%s; %s; %s)$.'''
        % (s_AB, s_AD, s_AA, s_AB, s_AD, s_AA)
    )
    list_nb_2 = [loigiai_nb_1]
    
    combined_nb = list(zip(list_nb_1, list_nb_2))
    random.shuffle(combined_nb)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    
    ######################################################################## Thông hiểu ############################################
    # Ý b: Điểm C có tọa độ là (AB; AD; 0)
    th_da_1_d = '\\True Điểm $C$ có tọa độ là $(%s; %s; 0)$' % (s_AB, s_AD)
    th_da_1_s = 'Điểm $C$ có tọa độ là $(%s; %s; 0)$' % (s_AD, s_AB)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    th_da_1 = random.choice(list_th_da_1)
    
    list_th_1 = [th_da_1]
    
    loigiai_th_1 = (
        '''Điểm $C$ nằm trong mặt phẳng $(Oxy)$ nên có cao độ bằng $0$. \\\\ Hình chiếu vuông góc của $C$ lên trục $Ox$ là $B(%s; 0; 0)$ và lên trục $Oy$ là $D(0; %s; 0)$ nên $C(%s; %s; 0)$.'''
        % (s_AB, s_AD, s_AB, s_AD)
    )
    list_th_2 = [loigiai_th_1]
    
    combined_th = list(zip(list_th_1, list_th_2))
    random.shuffle(combined_th)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    
    ######################################################################## Vận dụng ############################################
    # Ý c: Bóng đèn ở vị trí điểm I có tọa độ (AB/2; AD/2; AA - d)
    vd_da_1_d = '\\True Bóng đèn ở vị trí điểm có tọa độ $(%s; %s; %s)$' % (s_xH, s_yH, s_zI)
    vd_da_1_s = 'Bóng đèn ở vị trí điểm có tọa độ $(%s; %s; %s)$' % (s_xH, s_yH, s_AA)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    vd_da_1 = random.choice(list_vd_da_1)
    
    list_vd_1 = [vd_da_1]
    
    loigiai_vd_1 = (
        '''Tâm $H$ của hình chữ nhật $A'B'C'D'$ là trung điểm của $A'C'$. \\\\ Ta có $A'(0; 0; %s)$ và $C'(%s; %s; %s)$ nên $H\\left(\\dfrac{0+%s}{2}; \\dfrac{0+%s}{2}; \\dfrac{%s+%s}{2}\\right)$ hay $H(%s; %s; %s)$. \\\\ Sợi dây thẳng đứng dài $%s$ m gắn từ $H$ hướng xuống dưới nên điểm $I$ có cùng hoành độ, tung độ với $H$ và có cao độ $z_I = %s - %s = %s$. \\\\ Vậy bóng đèn ở vị trí điểm $I(%s; %s; %s)$.'''
        % (s_AA, s_AB, s_AD, s_AA, s_AB, s_AD, s_AA, s_AA, s_xH, s_yH, s_AA, s_d, s_AA, s_d, s_zI, s_xH, s_yH, s_zI)
    )
    list_vd_2 = [loigiai_vd_1]
    
    combined_vd = list(zip(list_vd_1, list_vd_2))
    random.shuffle(combined_vd)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    
    ######################################################################## Vận dụng cao ############################################
    # Ý d: Khoảng cách từ bóng đèn đến điểm B lớn hơn IB_threshold m
    vdc_da_1_d = '\\True Khoảng cách từ bóng đèn đến điểm $B$ lớn hơn $%s$ m' % (s_IB_thresh)
    vdc_da_1_s = 'Khoảng cách từ bóng đèn đến điểm $B$ nhỏ hơn $%s$ m' % (s_IB_thresh)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    vdc_da_1 = random.choice(list_vdc_da_1)
    
    list_vdc_1 = [vdc_da_1]
    
    loigiai_vdc_1 = (
        '''Ta có $I(%s; %s; %s)$ và $B(%s; 0; 0)$. \\\\ Khoảng cách từ bóng đèn $I$ đến điểm $B$ là: \\\\ $IB = \\sqrt{(%s - %s)^2 + (%s - 0)^2 + (%s - 0)^2} = \\sqrt{%s} \\approx %s$ (m). \\\\ Vì $%s > %s$ nên khoảng cách từ bóng đèn đến điểm $B$ lớn hơn $%s$ m.'''
        % (s_xH, s_yH, s_zI, s_AB, s_xH, s_AB, s_yH, s_zI, s_IB_sq, s_IB, s_IB, s_IB_thresh, s_IB_thresh)
    )
    list_vdc_2 = [loigiai_vdc_1]
    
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
