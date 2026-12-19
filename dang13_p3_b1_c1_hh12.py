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
def bt_dang13_p3_b1_c1_hh12(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            a = randint(3, 6) * 10
            b = randint(a // 10 + 1, 7) * 10
            c = randint(b // 10 + 1, 8) * 10
            if a**2 + b**2 > c**2 and b**2 + c**2 > a**2 and c**2 + a**2 > b**2:
                s_min_val = math.sqrt(2 * (a**2 + b**2 + c**2))
                if 0 < s_min_val < 9999:
                    break
    
        x2 = (a**2 + c**2 - b**2) // 2
        y2 = (a**2 + b**2 - c**2) // 2
        z2 = (b**2 + c**2 - a**2) // 2
        sum_sq = a**2 + b**2 + c**2
        twice_sum_sq = 2 * sum_sq
    
        number = Decimal(str(s_min_val))
        kq = number.quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''\\immini{Một khung kim loại có dạng tứ diện $ABCD$ với $AB = CD = %s$ cm, $AC = BD = %s$ cm và $AD = BC = %s$ cm. Người ta chọn một điểm $M$ nằm bên trong khối tứ diện rồi hàn bốn thanh kim loại thẳng $MA, MB, MC, MD$ để gia cố khung (hình bên). Tổng độ dài nhỏ nhất của bốn thanh kim loại đó là bao nhiêu xentimét? (kết quả làm tròn đến hàng đơn vị).}
           {\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
            \\coordinate (A) at (1.5,3.2);
            \\coordinate (C) at (0,0);
            \\coordinate (D) at (2.8,-1.2);
            \\coordinate (B) at (3.6,1.6);
            \\coordinate (M) at (1.9,0.6);
            \\draw[line width=1pt] (A)--(C)--(D)--(B)--(A) (A)--(D);
            \\draw[line width=1pt, dashed] (B)--(C) (M)--(A) (M)--(B) (M)--(C) (M)--(D);
            \\fill (A) circle (1pt) node[above] {$A$};
            \\fill (B) circle (1pt) node[right] {$B$};
            \\fill (C) circle (1pt) node[left] {$C$};
            \\fill (D) circle (1pt) node[below] {$D$};
            \\fill (M) circle (1pt) node[below left] {$M$};
           \\end{tikzpicture}}''' % (str(a), str(b), str(c)))
    
        # Nội dung lời giải
        loigiai = ('''Vì tứ diện $ABCD$ có các cặp cạnh đối bằng nhau ($AB = CD = %s$ cm, $AC = BD = %s$ cm, $AD = BC = %s$ cm) nên $ABCD$ là tứ diện gần đều. \\\\
    Do đó, ta luôn dựng được một hình hộp chữ nhật ngoại tiếp tứ diện $ABCD$ sao cho các cạnh của tứ diện là các đường chéo của các mặt hình hộp chữ nhật đó. \\\\
    Gọi độ dài ba cạnh xuất phát từ một đỉnh của hình hộp chữ nhật lần lượt là $u, v, w$ ($u, v, w > 0$). Ta có hệ phương trình: \\\\
    $\\begin{cases} u^2 + v^2 = %s^2 \\\\ v^2 + w^2 = %s^2 \\\\ w^2 + u^2 = %s^2 \\end{cases}$ \\\\
    Cộng vế theo vế ba phương trình trên, ta được: \\\\
    $2(u^2 + v^2 + w^2) = %s^2 + %s^2 + %s^2 = %s \\Rightarrow u^2 + v^2 + w^2 = \\dfrac{%s}{2}$. \\\\
    Suy ra bán kính mặt cầu ngoại tiếp tứ diện $ABCD$ là: \\\\
    $R = \\dfrac{\\sqrt{u^2 + v^2 + w^2}}{2} = \\dfrac{\\sqrt{%s}}{4}$. \\\\
    Gọi $O$ là tâm của hình hộp chữ nhật (cũng chính là tâm mặt cầu ngoại tiếp và là trọng tâm của tứ diện $ABCD$). Khi đó $OA = OB = OC = OD = R$ và $\\vec{OA} + \\vec{OB} + \\vec{OC} + \\vec{OD} = \\vec{0}$. \\\\
    Xét hàm số $f(M) = MA + MB + MC + MD$ với $M$ là điểm nằm trong khối tứ diện. Vì bốn điểm $A, B, C, D$ không thẳng hàng nên hàm số $f(M)$ là hàm lồi chặt. \\\\
    Tại điểm $M \\equiv O$, ta có: \\\\
    $\\dfrac{\\vec{OA}}{OA} + \\dfrac{\\vec{OB}}{OB} + \\dfrac{\\vec{OC}}{OC} + \\dfrac{\\vec{OD}}{OD} = \\dfrac{1}{R}\\left(\\vec{OA} + \\vec{OB} + \\vec{OC} + \\vec{OD}\\right) = \\vec{0}$. \\\\
    Do đó, $f(M)$ đạt giá trị nhỏ nhất duy nhất khi $M \\equiv O$. \\\\
    Vậy tổng độ dài nhỏ nhất của bốn thanh kim loại là: \\\\
    $MA + MB + MC + MD \\ge OA + OB + OC + OD = 4R = \\sqrt{%s} \\approx %s$ (cm).'''
                   % (str(a), str(b), str(c),
                      str(a), str(b), str(c),
                      str(a), str(b), str(c), str(sum_sq), str(sum_sq),
                      str(twice_sum_sq),
                      str(twice_sum_sq), str(kq_str)))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) + '\\loigiai{ \n' + str(loigiai) + '}\n' '\\end{ex}\n \\end{minipage} \n\n')
    
    return content  
