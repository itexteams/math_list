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
def bt_dang41_p1_b1_c1_hh12(self):
    # Khai báo biến
    
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Random độ dài cạnh hình lập phương
        a = random.randint(2, 9)
        kq = a**2
    
        # Các đáp án trắc nghiệm (không thêm dấu chấm ở cuối)
        du = ['$%s$' % (latex(kq))]
        da = random.choice(du)
        s = [
            '$%s$' % (latex(2 * a**2)),
            '$%s$' % (latex(a**2 * sqrt(2))),
            '$%s$' % (latex(0)),
            '$%s$' % (latex(a**2 * sqrt(3))),
            '$%s$' % (latex(2 * a)),
            '$%s$' % (latex(-a**2)),
        ]
    
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
    
        # Câu hỏi
        noidungcauhoi = ('''Cho hình lập phương $ABCD.A'B'C'D'$ có cạnh bằng $%s$. Tích vô hướng $\\overrightarrow{AB'} \\cdot \\overrightarrow{AD'}$ bằng'''
                         % (latex(a)))
    
        # Các đáp án
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
    
        # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
    
        # Nội dung lời giải (kèm hình vẽ TikZ hình lập phương ABCD.A'B'C'D')
        loigiai = ('''\\begin{center}
    \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (0,0);
    \\coordinate (B) at (1.2,-1);
    \\coordinate (D) at (3.2,0);
    \\coordinate (C) at ($(B)+(D)-(A)$);
    \\coordinate (A') at (0,3);
    \\coordinate (B') at ($(B)+(A')-(A)$);
    \\coordinate (C') at ($(C)+(A')-(A)$);
    \\coordinate (D') at ($(D)+(A')-(A)$);
    \\draw[line width=1pt] (A)--(B)--(C)--(C')--(D')--(A')--(A) (A')--(B')--(C') (B)--(B') (B')--(D') (A)--(B');
    \\draw[line width=1pt, dashed] (A)--(D)--(C) (D)--(D')  (A)--(D');
    \\fill (A) circle (1pt) node[left] {$A$};
    \\fill (B) circle (1pt) node[below] {$B$};
    \\fill (C) circle (1pt) node[right] {$C$};
    \\fill (D) circle (1pt) node[right] {$D$};
    \\fill (A') circle (1pt) node[above left] {$A'$};
    \\fill (B') circle (1pt) node[below left] {$B'$};
    \\fill (C') circle (1pt) node[above right] {$C'$};
    \\fill (D') circle (1pt) node[above right] {$D'$};
    \\end{tikzpicture}
    \\end{center}
    Vì $ABCD.A'B'C'D'$ là hình lập phương có cạnh bằng $%s$ nên các mặt bên đều là hình vuông cạnh $%s$. \\\\
    Do đó, độ dài các đường chéo của các mặt bên là
    \\begin{align*}
    AB' = AD' = B'D' = %s\\sqrt{2}.
    \\end{align*}
    Suy ra tam giác $AB'D'$ là tam giác đều, nên góc $\\widehat{B'AD'} = 60^\\circ$. \\\\
    Áp dụng công thức tính tích vô hướng của hai vectơ, ta có
    \\begin{align*}
    \\overrightarrow{AB'} \\cdot \\overrightarrow{AD'} &= AB' \\cdot AD' \\cdot \\cos \\widehat{B'AD'} \\\\
    &= %s\\sqrt{2} \\cdot %s\\sqrt{2} \\cdot \\cos 60^\\circ \\\\
    &= %s \\cdot \\frac{1}{2} = %s.
    \\end{align*}
    Vậy $\\overrightarrow{AB'} \\cdot \\overrightarrow{AD'} = %s$.'''
                   % (latex(a), latex(a),
                      latex(a),
                      latex(a), latex(a),
                      latex(2 * a**2), latex(kq),
                      latex(kq)))
    
    # Xuất câu trắc nghiệm
    
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n' + str(noidungcauhoi) + '\\choice \n' '{' + str(list_1[1]) + '}\n' '{' + str(list_1[2]) + '}\n' '{' + str(list_1[3]) + '}\n' '{' + str(list_1[0]) + '}\n' '\\loigiai{' + str(loigiai) + '}\n' '\\end{ex}\n \\end{minipage} \n\n')
    
    return content
