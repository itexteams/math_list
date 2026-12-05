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


def bt_dang74_p4_b2_c4_ds10(self):
    def dinh_dang_so(val):
        if isinstance(val, Rational) or isinstance(val, frac):
            if val.q == 1:
                return str(val.p)
            return "\\dfrac{%s}{%s}" % (val.p, val.q)
        res = latex(val).replace('\\frac', '\\dfrac')
        return res.replace('.', ',')
    
    
    def dinh_dang_da_thuc(a, b, c):
        terms = []
        if a == 1:
            terms.append("x^2")
        elif a == -1:
            terms.append("-x^2")
        else:
            terms.append("%sx^2" % a)
    
        if b != 0:
            if b == 1:
                terms.append("+ x")
            elif b == -1:
                terms.append("- x")
            elif b > 0:
                terms.append("+ %sx" % b)
            else:
                terms.append("- %sx" % abs(b))
    
        if c != 0:
            if c > 0:
                terms.append("+ %s" % c)
            else:
                terms.append("- %s" % abs(c))
        return " ".join(terms)
    
    
    # Khai báo biến
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Trường hợp a > 0, chọn 2 nghiệm nguyên x1, x2 cùng tính chẵn lẻ để đỉnh nguyên
        while True:
            a = random.choice([1, 2])
            x1 = randint(-4, 2)
            d = random.choice([1, 2, 3])
            x2 = x1 + 2 * d
            b = -a * (x1 + x2)
            c = a * x1 * x2
            h = (x1 + x2) // 2
            k = a * (h - x1) * (h - x2)
            # Đảm bảo c != 0 (tránh trùng gốc O), số gọn đẹp để vẽ đồ thị
            if c != 0 and abs(c) <= 8 and abs(k) <= 6 and x1 != 0 and x2 != 0:
                break
    
        ham_so_str = dinh_dang_da_thuc(a, b, c)
        x1_str = str(x1)
        x2_str = str(x2)
        giao_ox_str = "Đồ thị cắt trục $Ox$ tại hai điểm phân biệt là $(%s; 0)$ và $(%s; 0)$." % (x1_str, x2_str)
    
        # Điểm đối xứng với (0, c) qua x = h là (2h, c)
        x_dx = 2 * h
    
        # Xác định giới hạn trục tọa độ TikZ
        xs = [0, h, x_dx, x1, x2]
        ys = [0, k, c]
        xmin = min(xs) - 1
        xmax = max(xs) + 1
        ymin = min(ys) - 1
        ymax = max(ys) + 1
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Khảo sát sự biến thiên và vẽ đồ thị hàm số $y = %s$.''' % (ham_so_str))
    
        # Nội dung lời giải
        loigiai = ('''\\begin{itemize}
    \\item Tập xác định: $D = \\mathbb{R}$.
    \\item Sự biến thiên: \\\\
    Ta có $a = %s > 0$, $b = %s$, $c = %s$. \\\\
    Tọa độ đỉnh $I\\left(-\\dfrac{b}{2a}; -\\dfrac{\\Delta}{4a}\\right)$ với $x_I = -\\dfrac{%s}{2 \\cdot %s} = %s$ và $y_I = %s$. Suy ra $I(%s; %s)$. \\\\
    Hàm số nghịch biến trên khoảng $(-\\infty; %s)$ và đồng biến trên khoảng $(%s; +\\infty)$. \\\\
    Bảng biến thiên:
    \\begin{center}
    \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\draw[line width=1pt] (0,0) rectangle (8,-3.5);
    \\draw[line width=1pt] (0,-0.8) -- (8,-0.8);
    \\draw[line width=1pt] (1.5,0) -- (1.5,-3.5);
    \\node at (0.75,-0.4) {$x$};
    \\node at (2.1,-0.4) {$-\\infty$};
    \\node at (4.75,-0.4) {$%s$};
    \\node at (7.4,-0.4) {$+\\infty$};
    \\node at (0.75,-2.15) {$y$};
    \\node (A) at (2.1,-1.2) {$+\\infty$};
    \\node (B) at (4.75,-3.1) {$%s$};
    \\node (C) at (7.4,-1.2) {$+\\infty$};
    \\draw[->, line width=1pt] (A) -- (B);
    \\draw[->, line width=1pt] (B) -- (C);
    \\end{tikzpicture}
    \\end{center}
    \\item Đồ thị: \\\\
    Trục đối xứng là đường thẳng $x = %s$. \\\\
    Tọa độ đỉnh $I(%s; %s)$. \\\\
    Giao điểm với trục $Oy$: cho $x = 0 \\Rightarrow y = %s$, đồ thị cắt trục $Oy$ tại điểm $(0; %s)$ và có điểm đối xứng qua trục đối xứng là $(%s; %s)$. \\\\
    Giao điểm với trục $Ox$: giải phương trình $%s = 0 \\Leftrightarrow \\left[\\begin{array}{l} x = %s \\\\ x = %s \\end{array}\\right.$. %s \\\\
    Vẽ đồ thị parabol $(P)$:
    \\begin{center}
    \\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\draw[->, line width=1pt] (%s,0) -- (%s,0) node[below] {$x$};
    \\draw[->, line width=1pt] (0,%s) -- (0,%s) node[left] {$y$};
    \\fill (0,0) circle (1pt) node[below left] {$O$};
    \\draw[line width=1pt, dashed] (%s,%s) -- (%s,%s);
    \\draw[line width=1pt, dashed] (%s,0) -- (%s,%s) -- (0,%s);
    \\draw[line width=1pt, dashed] (%s,0) -- (%s,%s) -- (0,%s);
    \\draw[line width=1pt, samples=100, domain=%s:%s] plot (\\x, {%s*(\\x)^2 + (%s)*(\\x) + (%s)});
    \\fill (%s,%s) circle (1pt) node[below] {$I$};
    \\fill (0,%s) circle (1pt);
    \\fill (%s,%s) circle (1pt);
    \\fill (%s,0) circle (1pt);
    \\fill (%s,0) circle (1pt);
    \\node[below] at (%s,0) {$%s$};
    \\node[left] at (0,%s) {$%s$};
    \\node[left] at (0,%s) {$%s$};
    \\node[below] at (%s,0) {$%s$};
    \\node[below] at (%s,0) {$%s$};
    \\end{tikzpicture}
    \\end{center}
    \\end{itemize}''' % (
            a, b, c,
            b, a, h, k, h, k,
            h, h,
            h, k,
            h,
            h, k,
            c, c, x_dx, c,
            ham_so_str, x1_str, x2_str, giao_ox_str,
            xmin, xmax,
            ymin, ymax,
            h, ymin, h, ymax,
            h, h, k, k,
            x_dx, x_dx, c, c,
            round(h - math.sqrt((ymax - 0.3 - k) / a), 2), round(h + math.sqrt((ymax - 0.3 - k) / a), 2), a, b, c,
            h, k,
            c,
            x_dx, c,
            x1, x2,
            h, h,
            k, k,
            c, c,
            x1, x1_str,
            x2, x2_str
        ))
    
    elif dang == '2':
        # Trường hợp a < 0, chọn 2 nghiệm nguyên x1, x2 cùng tính chẵn lẻ để đỉnh nguyên
        while True:
            a = random.choice([-1, -2])
            x1 = randint(-4, 2)
            d = random.choice([1, 2, 3])
            x2 = x1 + 2 * d
            b = -a * (x1 + x2)
            c = a * x1 * x2
            h = (x1 + x2) // 2
            k = a * (h - x1) * (h - x2)
            if c != 0 and abs(c) <= 8 and abs(k) <= 6 and x1 != 0 and x2 != 0:
                break
    
        ham_so_str = dinh_dang_da_thuc(a, b, c)
        x1_str = str(x1)
        x2_str = str(x2)
        giao_ox_str = "Đồ thị cắt trục $Ox$ tại hai điểm phân biệt là $(%s; 0)$ và $(%s; 0)$." % (x1_str, x2_str)
    
        # Điểm đối xứng với (0, c) qua x = h là (2h, c)
        x_dx = 2 * h
    
        # Xác định giới hạn trục tọa độ TikZ
        xs = [0, h, x_dx, x1, x2]
        ys = [0, k, c]
        xmin = min(xs) - 1
        xmax = max(xs) + 1
        ymin = min(ys) - 1
        ymax = max(ys) + 1
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Khảo sát sự biến thiên và vẽ đồ thị hàm số $y = %s$.''' % (ham_so_str))
    
        # Nội dung lời giải
        loigiai = ('''\\begin{itemize}
    \\item Tập xác định: $D = \\mathbb{R}$.
    \\item Sự biến thiên: \\\\
    Ta có $a = %s < 0$, $b = %s$, $c = %s$. \\\\
    Tọa độ đỉnh $I\\left(-\\dfrac{b}{2a}; -\\dfrac{\\Delta}{4a}\\right)$ với $x_I = -\\dfrac{%s}{2 \\cdot (%s)} = %s$ và $y_I = %s$. Suy ra $I(%s; %s)$. \\\\
    Hàm số đồng biến trên khoảng $(-\\infty; %s)$ và nghịch biến trên khoảng $(%s; +\\infty)$. \\\\
    Bảng biến thiên:
    \\begin{center}
    \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\draw[line width=1pt] (0,0) rectangle (8,-3.5);
    \\draw[line width=1pt] (0,-0.8) -- (8,-0.8);
    \\draw[line width=1pt] (1.5,0) -- (1.5,-3.5);
    \\node at (0.75,-0.4) {$x$};
    \\node at (2.1,-0.4) {$-\\infty$};
    \\node at (4.75,-0.4) {$%s$};
    \\node at (7.4,-0.4) {$+\\infty$};
    \\node at (0.75,-2.15) {$y$};
    \\node (A) at (2.1,-3.1) {$-\\infty$};
    \\node (B) at (4.75,-1.2) {$%s$};
    \\node (C) at (7.4,-3.1) {$-\\infty$};
    \\draw[->, line width=1pt] (A) -- (B);
    \\draw[->, line width=1pt] (B) -- (C);
    \\end{tikzpicture}
    \\end{center}
    \\item Đồ thị: \\\\
    Trục đối xứng là đường thẳng $x = %s$. \\\\
    Tọa độ đỉnh $I(%s; %s)$. \\\\
    Giao điểm với trục $Oy$: cho $x = 0 \\Rightarrow y = %s$, đồ thị cắt trục $Oy$ tại điểm $(0; %s)$ và có điểm đối xứng qua trục đối xứng là $(%s; %s)$. \\\\
    Giao điểm với trục $Ox$: giải phương trình $%s = 0 \\Leftrightarrow \\left[\\begin{array}{l} x = %s \\\\ x = %s \\end{array}\\right.$. %s \\\\
    Vẽ đồ thị parabol $(P)$:
    \\begin{center}
    \\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\draw[->, line width=1pt] (%s,0) -- (%s,0) node[below] {$x$};
    \\draw[->, line width=1pt] (0,%s) -- (0,%s) node[left] {$y$};
    \\fill (0,0) circle (1pt) node[below left] {$O$};
    \\draw[line width=1pt, dashed] (%s,%s) -- (%s,%s);
    \\draw[line width=1pt, dashed] (%s,0) -- (%s,%s) -- (0,%s);
    \\draw[line width=1pt, dashed] (%s,0) -- (%s,%s) -- (0,%s);
    \\draw[line width=1pt, samples=100, domain=%s:%s] plot (\\x, {%s*(\\x)^2 + (%s)*(\\x) + (%s)});
    \\fill (%s,%s) circle (1pt) node[above right] {$I$};
    \\fill (0,%s) circle (1pt);
    \\fill (%s,%s) circle (1pt);
    \\fill (%s,0) circle (1pt);
    \\fill (%s,0) circle (1pt);
    \\node[below] at (%s,0) {$%s$};
    \\node[left] at (0,%s) {$%s$};
    \\node[left] at (0,%s) {$%s$};
    \\node[above] at (%s,0) {$%s$};
    \\node[above] at (%s,0) {$%s$};
    \\end{tikzpicture}
    \\end{center}
    \\end{itemize}''' % (
            a, b, c,
            b, a, h, k, h, k,
            h, h,
            h, k,
            h,
            h, k,
            c, c, x_dx, c,
            ham_so_str, x1_str, x2_str, giao_ox_str,
            xmin, xmax,
            ymin, ymax,
            h, ymin, h, ymax,
            h, h, k, k,
            x_dx, x_dx, c, c,
            round(h - math.sqrt((ymin + 0.3 - k) / a), 2), round(h + math.sqrt((ymin + 0.3 - k) / a), 2), a, b, c,
            h, k,
            c,
            x_dx, c,
            x1, x2,
            h, h,
            k, k,
            c, c,
            x1, x1_str,
            x2, x2_str
        ))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n' + str(noidungcauhoi) + '\\loigiai{ \n' + str(loigiai) + '}\n' '\\end{ex}\n \\end{minipage} \n\n')

    return content


