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

def bt_dang39_p1_b1_c1_hh12(self):
    # Khai báo biến
    
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Danh sách loại hình đáy (các hình có cặp cạnh đối song song và bằng nhau)
        ds_day = ['hình chữ nhật', 'hình bình hành', 'hình vuông', 'hình thoi']
        ten_day = random.choice(ds_day)
    
        # Các cặp vectơ ngược hướng tương ứng với cạnh đối trong đáy ABCD
        # Mỗi phần tử gồm: (vectơ đề bài, vectơ ngược hướng đúng, cạnh chứa vectơ đề, cạnh đối, các vectơ sai)
        ds_cau = [
            ('AB', 'CD', 'AB', 'CD', ['DC', 'AD', 'BC', 'DA', 'CB']),
            ('BA', 'DC', 'AB', 'CD', ['CD', 'AD', 'BC', 'DA', 'CB']),
            ('CD', 'AB', 'CD', 'AB', ['BA', 'AD', 'BC', 'DA', 'CB']),
            ('DC', 'BA', 'CD', 'AB', ['AB', 'AD', 'BC', 'DA', 'CB']),
            ('AD', 'CB', 'AD', 'BC', ['BC', 'AB', 'CD', 'BA', 'DC']),
            ('DA', 'BC', 'AD', 'BC', ['CB', 'AB', 'CD', 'BA', 'DC']),
            ('BC', 'DA', 'BC', 'AD', ['AD', 'AB', 'CD', 'BA', 'DC']),
            ('CB', 'AD', 'BC', 'AD', ['DA', 'AB', 'CD', 'BA', 'DC']),
        ]
    
        vt_de, vt_dung, canh_1, canh_2, ds_sai = random.choice(ds_cau)
    
        # Các đáp án trắc nghiệm (không có dấu chấm ở cuối)
        du = ['$\\overrightarrow{%s}$' % (vt_dung)]
        da = random.choice(du)
        s = ['$\\overrightarrow{%s}$' % (v) for v in ds_sai]
    
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
    
        # Câu hỏi
        noidungcauhoi = ('''Cho hình chóp $S.ABCD$ có đáy $ABCD$ là %s. Vectơ nào dưới đây ngược hướng với vectơ $\\overrightarrow{%s}$?'''
                         % (ten_day, vt_de))
    
        # Các đáp án
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
    
        # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
    
        # Nội dung lời giải (có hình vẽ TikZ với đáy ABCD là hình bình hành)
        loigiai = ('''\\begin{center}
    \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (0,0);
    \\coordinate (B) at (6,0);
    \\coordinate (D) at (1.8,-1.5);
    \\coordinate (C) at ($(B)+(D)-(A)$);
    \\coordinate (S) at (2.7,3.5);
    \\draw[line width=1pt] (S)--(A) (S)--(D) (S)--(C)  (A)--(D)--(C) ;
    \\draw[line width=1pt, dashed] (A)--(B) (S)--(B) (C)--(B) (A)--(B);
    \\fill (A) circle (1pt) node[left] {$A$};
    \\fill (B) circle (1pt) node[right] {$B$};
    \\fill (C) circle (1pt) node[right] {$C$};
    \\fill (D) circle (1pt) node[below] {$D$};
    \\fill (S) circle (1pt) node[above] {$S$};
    \\end{tikzpicture}
    \\end{center}
    Vì $ABCD$ là %s nên hai cạnh đối $%s$ và $%s$ song song với nhau ($%s // %s$). \\\\
    Do đó giá của hai vectơ $\\overrightarrow{%s}$ và $\\overrightarrow{%s}$ song song với nhau, nên hai vectơ $\\overrightarrow{%s}$ và $\\overrightarrow{%s}$ cùng phương. \\\\
    Dựa vào thứ tự các đỉnh của %s $ABCD$, ta thấy hai vectơ $\\overrightarrow{%s}$ và $\\overrightarrow{%s}$ có hướng ngược nhau. \\\\
    Vậy vectơ ngược hướng với vectơ $\\overrightarrow{%s}$ là $\\overrightarrow{%s}$.'''
                   % (ten_day, canh_1, canh_2, canh_1, canh_2,
                      vt_de, vt_dung, vt_de, vt_dung,
                      ten_day, vt_de, vt_dung,
                      vt_de, vt_dung))
    
    # Xuất câu trắc nghiệm
    
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n' + str(noidungcauhoi) + '\\choice \n' '{' + str(list_1[1]) + '}\n' '{' + str(list_1[2]) + '}\n' '{' + str(list_1[3]) + '}\n' '{' + str(list_1[0]) + '}\n' '\\loigiai{' + str(loigiai) + '}\n' '\\end{ex}\n \\end{minipage} \n\n')
    
    return content
