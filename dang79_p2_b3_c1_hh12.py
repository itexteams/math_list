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
def bt_dang79_p2_b3_c1_hh12(self):
    def format_vn(val):
        return str(val).replace('.', ',')
    
    def fmt_coord(p):
        return '(%s; %s; %s)' % (p[0], p[1], p[2])
    
    def fmt_frac_vn(val):
        if isinstance(val, Rational):
            return latex(val)
        return str(val)
    
    # Random tọa độ ba điểm A, B, C sao cho không thẳng hàng và trọng tâm G có tọa độ nguyên
    while True:
        xA = random.randint(-4, 4)
        yA = random.randint(-4, 4)
        zA = random.randint(-4, 4)
        
        xB = random.randint(-4, 4)
        yB = random.randint(-4, 4)
        zB = random.randint(-4, 4)
        
        # Chọn C sao cho xA+xB+xC, yA+yB+yC, zA+zB+zC chia hết cho 3 để tọa độ G nguyên đẹp
        xG = random.randint(-3, 3)
        yG = random.randint(-3, 3)
        zG = random.randint(-3, 3)
        
        xC = 3 * xG - xA - xB
        yC = 3 * yG - yA - yB
        zC = 3 * zG - zA - zB
        
        # Kiểm tra tọa độ C trong phạm vi hợp lý và khác A, B
        if not (-6 <= xC <= 6 and -6 <= yC <= 6 and -6 <= zC <= 6):
            continue
        if (xA, yA, zA) == (xB, yB, zB) or (xB, yB, zB) == (xC, yC, zC) or (xA, yA, zA) == (xC, yC, zC):
            continue
            
        # Kiểm tra A, B, C không thẳng hàng bằng tích có hướng AB x AC != 0
        AB = (xB - xA, yB - yA, zB - zA)
        AC = (xC - xA, yC - yA, zC - zA)
        cross = (
            AB[1]*AC[2] - AB[2]*AC[1],
            AB[2]*AC[0] - AB[0]*AC[2],
            AB[0]*AC[1] - AB[1]*AC[0]
        )
        if cross == (0, 0, 0):
            continue
            
        # Đảm bảo trung điểm BC có ít nhất một tọa độ lẻ hoặc đẹp (tùy chọn)
        if zG != 0:
            break
    
    A = (xA, yA, zA)
    B = (xB, yB, zB)
    C = (xC, yC, zC)
    G = (xG, yG, zG)
    
    # Tính toán câu a: vectơ AB
    vAB = (xB - xA, yB - yA, zB - zA)
    vAB_sai = (vAB[0], vAB[1], vAB[2] + random.choice([-2, -1, 1, 2]))
    
    # Tính toán câu b: trung điểm I của BC
    xI = Rational(xB + xC, 2)
    yI = Rational(yB + yC, 2)
    zI = Rational(zB + zC, 2)
    I_str = '(%s; %s; %s)' % (latex(xI), latex(yI), latex(zI))
    
    # Tạo đáp án sai cho câu b
    xI_s = xI + random.choice([0, 1])
    yI_s = yI + random.choice([0, -1])
    zI_s = zI + random.choice([-1, 1]) if (xI_s == xI and yI_s == yI) else zI
    I_sai_str = '(%s; %s; %s)' % (latex(xI_s), latex(yI_s), latex(zI_s))
    
    # Tính toán câu c: điểm D để ABCD là hình bình hành => AD = BC => D = A + C - B
    xD = xA + xC - xB
    yD = yA + yC - yB
    zD = zA + zC - zB
    D = (xD, yD, zD)
    D_sai = (xD + random.choice([-2, -1, 1, 2]), yD, zD)
    
    # Tính toán câu d: Giá trị nhỏ nhất của T = MA^2 + MB^2 + MC^2 với M in (Oxy)
    # T = 3MG^2 + GA^2 + GB^2 + GC^2
    # M in (Oxy) => MG min = |zG| (khi M là hình chiếu của G lên (Oxy))
    GA2 = (xA - xG)**2 + (yA - yG)**2 + (zA - zG)**2
    GB2 = (xB - xG)**2 + (yB - yG)**2 + (zB - zG)**2
    GC2 = (xC - xG)**2 + (yC - yG)**2 + (zC - zG)**2
    sum_G2 = GA2 + GB2 + GC2
    T_min = 3 * (zG**2) + sum_G2
    T_min_sai = T_min + random.choice([-6, -4, -2, 2, 4, 6])
    
    # Nội dung câu hỏi
    noidungcauhoi = ('''Trong không gian $Oxyz$, cho ba điểm $A%s$, $B%s$ và $C%s$.''' % (fmt_coord(A), fmt_coord(B), fmt_coord(C)))
    
    ######################################################################## Nhận biết ############################################
    # Các đáp án
    nb_da_1_d = '\\True $\\overrightarrow{AB} = %s$' % (fmt_coord(vAB))
    nb_da_1_s = '$\\overrightarrow{AB} = %s$' % (fmt_coord(vAB_sai))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    nb_da_1 = random.choice(list_nb_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_nb_1 = [nb_da_1]
    
    # Nội dung lời giải
    loigiai_nb_1 = ('''Ta có $\\overrightarrow{AB} = (%s - (%s); %s - (%s); %s - (%s)) = %s$.''' % (xB, xA, yB, yA, zB, zA, fmt_coord(vAB)))
    
    # Đưa các lời giải vào danh sách lời giải
    list_nb_2 = [loigiai_nb_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_nb = list(zip(list_nb_1, list_nb_2))
    random.shuffle(combined_nb)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    
    ######################################################################## Thông hiểu ############################################
    # Các đáp án
    th_da_1_d = '\\True Trung điểm của đoạn thẳng $BC$ có tọa độ là $%s$' % (I_str)
    th_da_1_s = 'Trung điểm của đoạn thẳng $BC$ có tọa độ là $%s$' % (I_sai_str)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    th_da_1 = random.choice(list_th_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_th_1 = [th_da_1]
    
    # Nội dung lời giải
    loigiai_th_1 = ('''Gọi $I$ là trung điểm của đoạn thẳng $BC$. Khi đó tọa độ điểm $I$ là:\\\\ $x_I = \\dfrac{%s + (%s)}{2} = %s$, $y_I = \\dfrac{%s + (%s)}{2} = %s$, $z_I = \\dfrac{%s + (%s)}{2} = %s$.\\\\ Vậy $I%s$.''' % (xB, xC, latex(xI), yB, yC, latex(yI), zB, zC, latex(zI), I_str))
    
    # Đưa các lời giải vào danh sách lời giải
    list_th_2 = [loigiai_th_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_th = list(zip(list_th_1, list_th_2))
    random.shuffle(combined_th)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    
    ######################################################################## Vận dụng ############################################
    # Các đáp án
    vd_da_1_d = '\\True Nếu $ABCD$ là hình bình hành thì điểm $D$ có tọa độ là $%s$' % (fmt_coord(D))
    vd_da_1_s = 'Nếu $ABCD$ là hình bình hành thì điểm $D$ có tọa độ là $%s$' % (fmt_coord(D_sai))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    vd_da_1 = random.choice(list_vd_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_vd_1 = [vd_da_1]
    
    # Nội dung lời giải
    loigiai_vd_1 = ('''Gọi $D(x_D; y_D; z_D)$. Ta có $\\overrightarrow{BC} = (%s; %s; %s)$ và $\\overrightarrow{AD} = (x_D - (%s); y_D - (%s); z_D - (%s))$.\\\\ Để tứ giác $ABCD$ là hình bình hành thì $\\overrightarrow{AD} = \\overrightarrow{BC} \\Leftrightarrow \\begin{cases} x_D - (%s) = %s \\\\ y_D - (%s) = %s \\\\ z_D - (%s) = %s \\end{cases} \\Leftrightarrow \\begin{cases} x_D = %s \\\\ y_D = %s \\\\ z_D = %s \\end{cases}$.\\\\ Vậy $D%s$.''' % (xC - xB, yC - yB, zC - zB, xA, yA, zA, xA, xC - xB, yA, yC - yB, zA, zC - zB, xD, yD, zD, fmt_coord(D)))
    
    # Đưa các lời giải vào danh sách lời giải
    list_vd_2 = [loigiai_vd_1]
    
    # Kết hợp các đáp án và lời giải vào cùng một danh sách
    combined_vd = list(zip(list_vd_1, list_vd_2))
    random.shuffle(combined_vd)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    
    ######################################################################## Vận dụng cao ############################################
    # Các đáp án
    vdc_da_1_d = '\\True Khi điểm $M$ thay đổi trên mặt phẳng $(Oxy)$, giá trị nhỏ nhất của $MA^2 + MB^2 + MC^2$ bằng $%s$' % (T_min)
    vdc_da_1_s = 'Khi điểm $M$ thay đổi trên mặt phẳng $(Oxy)$, giá trị nhỏ nhất của $MA^2 + MB^2 + MC^2$ bằng $%s$' % (T_min_sai)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    vdc_da_1 = random.choice(list_vdc_da_1)
    
    # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
    list_vdc_1 = [vdc_da_1]
    
    # Nội dung lời giải
    loigiai_vdc_1 = ('''Gọi $G$ là trọng tâm của tam giác $ABC$. Khi đó tọa độ điểm $G$ là $G%s$ và $\\overrightarrow{GA} + \\overrightarrow{GB} + \\overrightarrow{GC} = \\overrightarrow{0}$.\\\\ Ta có: $T = MA^2 + MB^2 + MC^2 = \\overrightarrow{MA}^2 + \\overrightarrow{MB}^2 + \\overrightarrow{MC}^2$\\\\ $= (\\overrightarrow{MG} + \\overrightarrow{GA})^2 + (\\overrightarrow{MG} + \\overrightarrow{GB})^2 + (\\overrightarrow{MG} + \\overrightarrow{GC})^2$\\\\ $= 3MG^2 + 2\\overrightarrow{MG}(\\overrightarrow{GA} + \\overrightarrow{GB} + \\overrightarrow{GC}) + GA^2 + GB^2 + GC^2$\\\\ $= 3MG^2 + GA^2 + GB^2 + GC^2$.\\\\ Ta tính được $GA^2 = %s$, $GB^2 = %s$, $GC^2 = %s$, suy ra $GA^2 + GB^2 + GC^2 = %s$.\\\\ Do $M$ thay đổi trên mặt phẳng $(Oxy)$ nên $MG$ đạt giá trị nhỏ nhất khi $M$ là hình chiếu vuông góc của $G$ trên $(Oxy)$. Khi đó $M(%s; %s; 0)$ và $MG_{\\min} = |z_G| = %s$.\\\\ Vậy giá trị nhỏ nhất của $T$ là $T_{\\min} = 3 \\cdot %s^2 + %s = %s$.''' % (fmt_coord(G), GA2, GB2, GC2, sum_G2, xG, yG, abs(zG), abs(zG), sum_G2, T_min))
    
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
