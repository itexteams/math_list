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
def bt_dang40_p1_b1_c1_hh12(self):
    # Khai báo biến
    
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Các bộ câu hỏi tương đương trên hình lăng trụ tam giác ABC.A'B'C'
        # Mỗi phần tử gồm: (vt1, vt2, vt2_thay_the, vt_dung, mat_ben, ds_sai)
        ds_cau = [
            ('AB', "B'C'", 'BC', 'AC', "BCC'B'", ["AC'", "A'C", 'CA', 'BA', "A'B'"]),
            ('AC', "C'B'", 'CB', 'AB', "BCC'B'", ["AB'", "A'B", 'BA', 'CA', "A'C'"]),
            ('BA', "A'C'", 'AC', 'BC', "ACC'A'", ["BC'", "B'C", 'CB', 'AB', "B'A'"]),
            ('BC', "C'A'", 'CA', 'BA', "ACC'A'", ["BA'", "B'A", 'AB', 'CB', "B'C'"]),
            ('CA', "A'B'", 'AB', 'CB', "ABB'A'", ["CB'", "C'B", 'BC', 'AC', "C'A'"]),
            ('CB', "B'A'", 'BA', 'CA', "ABB'A'", ["CA'", "C'A", 'AC', 'BC', "C'B'"]),
            ("A'B'", 'BC', "B'C'", "A'C'", "BCC'B'", ["A'C", "AC'", "C'A'", 'AC', 'AB']),
            ("B'C'", 'CA', "C'A'", "B'A'", "ACC'A'", ["B'A", "BA'", "A'B'", 'BA', 'BC']),
            ("C'A'", 'AB', "A'B'", "C'B'", "ABB'A'", ["C'B", "CB'", "B'C'", 'CB', 'CA']),
        ]
    
        vt1, vt2, vt2_tt, vt_dung, mat_ben, ds_sai = random.choice(ds_cau)
    
        # Các đáp án trắc nghiệm (không thêm dấu chấm ở cuối)
        du = ['$\\overrightarrow{%s}$' % (vt_dung)]
        da = random.choice(du)
        s = ['$\\overrightarrow{%s}$' % (v) for v in ds_sai]
    
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
    
        # Câu hỏi
        noidungcauhoi = ('''Cho hình lăng trụ tam giác $ABC.A'B'C'$. Vectơ $\\overrightarrow{%s} + \\overrightarrow{%s}$ bằng'''
                         % (vt1, vt2))
    
        # Các đáp án
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
    
        # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
    
        # Nội dung lời giải (kèm hình vẽ TikZ lăng trụ tam giác ABC.A'B'C')
        loigiai = ('''\\begin{center}
    \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (0,0);
    \\coordinate (C) at (4,0);
    \\coordinate (B) at (1.5,-1.2);
    \\coordinate (A') at (0.6,3.2);
    \\coordinate (C') at ($(C)+(A')-(A)$);
    \\coordinate (B') at ($(B)+(A')-(A)$);
    \\draw[line width=1pt] (A)--(B)--(C) (A')--(B')--(C')--(A') (A)--(A') (B)--(B') (C)--(C');
    \\draw[line width=1pt, dashed] (A)--(C);
    \\fill (A) circle (1pt) node[left] {$A$};
    \\fill (B) circle (1pt) node[below] {$B$};
    \\fill (C) circle (1pt) node[right] {$C$};
    \\fill (A') circle (1pt) node[above left] {$A'$};
    \\fill (B') circle (1pt) node[above] {$B'$};
    \\fill (C') circle (1pt) node[above right] {$C'$};
    \\end{tikzpicture}
    \\end{center}
    Vì $ABC.A'B'C'$ là hình lăng trụ tam giác nên các mặt bên là hình bình hành. \\\\
    Xét mặt bên $%s$ là hình bình hành, ta có $\\overrightarrow{%s} = \\overrightarrow{%s}$. \\\\
    Áp dụng quy tắc ba điểm, ta có
    \\begin{align*}
    \\overrightarrow{%s} + \\overrightarrow{%s} = \\overrightarrow{%s} + \\overrightarrow{%s} = \\overrightarrow{%s}.
    \\end{align*}
    Vậy $\\overrightarrow{%s} + \\overrightarrow{%s} = \\overrightarrow{%s}$.'''
                   % (mat_ben, vt2, vt2_tt,
                      vt1, vt2, vt1, vt2_tt, vt_dung,
                      vt1, vt2, vt_dung))
    
    # Xuất câu trắc nghiệm
    
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n' + str(noidungcauhoi) + '\\choice \n' '{' + str(list_1[1]) + '}\n' '{' + str(list_1[2]) + '}\n' '{' + str(list_1[3]) + '}\n' '{' + str(list_1[0]) + '}\n' '\\loigiai{' + str(loigiai) + '}\n' '\\end{ex}\n \\end{minipage} \n\n')
    
    return content
