import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang17_p3_b1_c1_hh12(self):
    def _frac_tex(val):
        f = Fraction(val)
        if f.denominator == 1:
            return str(f.numerator)
        if f.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (-f.numerator, f.denominator)
        return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

    def _signed_coef_tex(val, sym_tex, is_first=False):
        f = Fraction(val)
        if f == 0:
            return ''
        if is_first:
            sign = '-' if f < 0 else ''
        else:
            sign = ' - ' if f < 0 else ' + '
        mag = abs(f)
        if mag == 1:
            return '%s%s' % (sign, sym_tex)
        if mag.denominator == 1:
            return '%s%s%s' % (sign, mag.numerator, sym_tex)
        return '%s\\dfrac{%s}{%s}%s' % (sign, mag.numerator, mag.denominator, sym_tex)

    def _lincomb_tex(coeffs, vec_names):
        parts = []
        for c, vname in zip(coeffs, vec_names):
            if c != 0:
                parts.append(_signed_coef_tex(c, vname, is_first=(len(parts) == 0)))
        return ''.join(parts) if parts else '\\vec{0}'

    def _a2_term_tex(val, is_first=False):
        f = Fraction(val)
        if f == 0:
            return ''
        if is_first:
            sign = '-' if f < 0 else ''
        else:
            sign = ' - ' if f < 0 else ' + '
        mag = abs(f)
        if mag == 1:
            return '%sa^2' % sign
        if mag.denominator == 1:
            return '%s%sa^2' % (sign, mag.numerator)
        num_str = '' if mag.numerator == 1 else str(mag.numerator)
        return '%s\\dfrac{%sa^2}{%s}' % (sign, num_str, mag.denominator)

    def _a_len_tex(sq_frac):
        r = sp.sqrt(sp.Rational(sq_frac.numerator, sq_frac.denominator))
        if r == 1:
            return 'a'
        num, den = sp.fraction(sp.simplify(r))
        if den == 1:
            return '%sa' % sp.latex(num)
        if num == 1:
            return '\\dfrac{a}{%s}' % sp.latex(den)
        return '\\dfrac{%sa}{%s}' % (sp.latex(num), sp.latex(den))

    # Các mẫu cấu hình hình học điển hình cho kết quả cos > 0 và không tầm thường
    # (edge_M, edge_N, u_pair, v_pair) trên tứ diện đều ABCD
    base_configs = [
        (('A', 'B'), ('B', 'D'), ('C', 'M'), ('C', 'N')),  # 5/6 ~ 0,83 (mẫu gốc)
        (('A', 'B'), ('A', 'C'), ('C', 'M'), ('N', 'D')),  # 1/6 ~ 0,17
        (('A', 'B'), ('A', 'C'), ('A', 'M'), ('N', 'D')),  # sqrt(3)/6 ~ 0,29
        (('A', 'B'), ('C', 'D'), ('A', 'M'), ('A', 'N')),  # sqrt(3)/3 ~ 0,58
        (('A', 'B'), ('C', 'D'), ('C', 'M'), ('N', 'A')),  # 2/3 ~ 0,67
        (('A', 'B'), ('C', 'D'), ('C', 'M'), ('N', 'M')),  # sqrt(6)/3 ~ 0,82
        (('A', 'B'), ('A', 'C'), ('A', 'M'), ('N', 'B')),  # sqrt(3)/2 ~ 0,87
    ]

    edge_m0, edge_n0, u0, v0 = random.choice(base_configs)
    # Hoán vị ngẫu nhiên tên 4 đỉnh A, B, C, D để đa dạng câu hỏi
    verts_orig = ['A', 'B', 'C', 'D']
    verts_perm = ['A', 'B', 'C', 'D']
    random.shuffle(verts_perm)
    vmap = dict(zip(verts_orig, verts_perm))
    vmap['M'] = 'M'
    vmap['N'] = 'N'

    e_m = tuple(sorted((vmap[edge_m0[0]], vmap[edge_m0[1]])))
    e_n = tuple(sorted((vmap[edge_n0[0]], vmap[edge_n0[1]])))
    u1, u2 = vmap[u0[0]], vmap[u0[1]]
    v1, v2 = vmap[v0[0]], vmap[v0[1]]

    # Chọn đỉnh gốc O phù hợp nhất (ưu tiên gốc chung của u, v nếu là đỉnh; nếu không chọn đỉnh xuất hiện nhiều nhất)
    endpoints = [p for p in (u1, u2, v1, v2) if p in ('A', 'B', 'C', 'D')]
    if u1 == v1 and u1 in ('A', 'B', 'C', 'D'):
        origin = u1
    elif endpoints:
        origin = max(set(endpoints), key=endpoints.count)
    else:
        origin = 'A'

    basis_verts = [v for v in ('A', 'B', 'C', 'D') if v != origin]
    basis_names = ['\\overrightarrow{%s%s}' % (origin, v) for v in basis_verts]

    pt_coords = {origin: (Fraction(0), Fraction(0), Fraction(0))}
    for idx_v, bv in enumerate(basis_verts):
        c_vec = [Fraction(0), Fraction(0), Fraction(0)]
        c_vec[idx_v] = Fraction(1)
        pt_coords[bv] = tuple(c_vec)
    pt_coords['M'] = tuple((pt_coords[e_m[0]][k] + pt_coords[e_m[1]][k]) / 2 for k in range(3))
    pt_coords['N'] = tuple((pt_coords[e_n[0]][k] + pt_coords[e_n[1]][k]) / 2 for k in range(3))

    u_c = [pt_coords[u2][k] - pt_coords[u1][k] for k in range(3)]
    v_c = [pt_coords[v2][k] - pt_coords[v1][k] for k in range(3)]

    def _dot_from_coords(c1, c2):
        res = Fraction(0)
        for i in range(3):
            for j in range(3):
                res += c1[i] * c2[j] * (Fraction(1) if i == j else Fraction(1, 2))
        return res

    dot_uv = _dot_from_coords(u_c, v_c)
    norm_u_sq = _dot_from_coords(u_c, u_c)
    norm_v_sq = _dot_from_coords(v_c, v_c)

    cos_exact = sp.Rational(dot_uv.numerator, dot_uv.denominator) / (
        sp.sqrt(sp.Rational(norm_u_sq.numerator, norm_u_sq.denominator))
        * sp.sqrt(sp.Rational(norm_v_sq.numerator, norm_v_sq.denominator))
    )
    cos_exact = sp.simplify(cos_exact)
    cos_dec = Decimal(str(sp.N(cos_exact, 30))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    ans_str = str(cos_dec).replace('.', ',')

    u_tex = '\\overrightarrow{%s%s}' % (u1, u2)
    v_tex = '\\overrightarrow{%s%s}' % (v1, v2)
    u_lin_tex = _lincomb_tex(u_c, basis_names)
    v_lin_tex = _lincomb_tex(v_c, basis_names)

    def _describe_vec(p1, p2, lin_tex):
        if p1 == origin:
            return '$%s = %s$' % ('\\overrightarrow{%s%s}' % (p1, p2), lin_tex)
        if p2 == origin:
            return '$%s = -\\%s = %s$' % (
                '\\overrightarrow{%s%s}' % (p1, p2),
                'overrightarrow{%s%s}' % (p2, p1),
                lin_tex,
            )
        return '$%s = \\overrightarrow{%s%s} - \\overrightarrow{%s%s} = %s$' % (
            '\\overrightarrow{%s%s}' % (p1, p2),
            origin, p2,
            origin, p1,
            lin_tex,
        )

    def _expand_dot_detail(c1, c2, name1, name2):
        sym_terms = []
        val_terms = []
        for i in range(3):
            for j in range(3):
                prod = c1[i] * c2[j]
                if prod == 0:
                    continue
                if i == j:
                    pair_sym = '%s^2' % basis_names[i]
                    val_term = _a2_term_tex(prod, is_first=(len(val_terms) == 0))
                else:
                    pair_sym = '%s \\cdot %s' % (basis_names[i], basis_names[j])
                    val_term = _a2_term_tex(prod * Fraction(1, 2), is_first=(len(val_terms) == 0))
                sym_terms.append(_signed_coef_tex(prod, pair_sym, is_first=(len(sym_terms) == 0)))
                val_terms.append(val_term)
        sym_str = ''.join(sym_terms)
        val_str = ''.join(val_terms)
        res_str = _a2_term_tex(_dot_from_coords(c1, c2), is_first=True)
        return '$%s \\cdot %s = \\left(%s\\right) \\cdot \\left(%s\\right) = %s = %s = %s$' % (
            name1, name2, _lincomb_tex(c1, basis_names), _lincomb_tex(c2, basis_names),
            sym_str, val_str, res_str
        )

    def _expand_norm_detail(c_vec, vec_tex, norm_sq):
        sym_terms = []
        val_terms = []
        for i in range(3):
            if c_vec[i] != 0:
                p_sq = c_vec[i] * c_vec[i]
                sym_terms.append(_signed_coef_tex(p_sq, '%s^2' % basis_names[i], is_first=(len(sym_terms) == 0)))
                val_terms.append(_a2_term_tex(p_sq, is_first=(len(val_terms) == 0)))
        for i in range(3):
            for j in range(i + 1, 3):
                p_ij = 2 * c_vec[i] * c_vec[j]
                if p_ij != 0:
                    pair_sym = '%s \\cdot %s' % (basis_names[i], basis_names[j])
                    sym_terms.append(_signed_coef_tex(p_ij, pair_sym, is_first=(len(sym_terms) == 0)))
                    val_terms.append(_a2_term_tex(p_ij * Fraction(1, 2), is_first=(len(val_terms) == 0)))
        sq_res = _a2_term_tex(norm_sq, is_first=True)
        len_res = _a_len_tex(norm_sq)
        if len(sym_terms) == 1:
            return '$\\left|%s\\right| = \\left|%s\\right| = %s$' % (vec_tex, _lincomb_tex(c_vec, basis_names), len_res)
        return '$\\left|%s\\right|^2 = \\left(%s\\right)^2 = %s = %s = %s \\Rightarrow \\left|%s\\right| = %s$' % (
            vec_tex, _lincomb_tex(c_vec, basis_names), ''.join(sym_terms), ''.join(val_terms), sq_res, vec_tex, len_res
        )

    u_desc = _describe_vec(u1, u2, u_lin_tex)
    v_desc = _describe_vec(v1, v2, v_lin_tex)
    dot_detail = _expand_dot_detail(u_c, v_c, u_tex, v_tex)
    norm_u_detail = _expand_norm_detail(u_c, u_tex, norm_u_sq)
    norm_v_detail = _expand_norm_detail(v_c, v_tex, norm_v_sq)

    b0, b1, b2 = basis_names
    em_str = '%s%s' % (e_m[0], e_m[1])
    en_str = '%s%s' % (e_n[0], e_n[1])

    dot_res_tex = _a2_term_tex(dot_uv, is_first=True)
    len_u_tex = _a_len_tex(norm_u_sq)
    len_v_tex = _a_len_tex(norm_v_sq)
    cos_exact_tex = sp.latex(cos_exact)

    noidungcauhoi = (
        'Cho tứ diện đều $ABCD$ có tất cả các cạnh bằng $a$. '
        'Gọi $M$, $N$ lần lượt là trung điểm của $%s$ và $%s$. '
        'Tính cosin của góc giữa hai vectơ $%s$ và $%s$ (kết quả làm tròn đến hàng phần trăm).'
    ) % (em_str, en_str, u_tex, v_tex)

    loigiai = (
        'Vì $ABCD$ là tứ diện đều cạnh $a$ nên các mặt là các tam giác đều cạnh $a$. '
        'Xét các vectơ cạnh xuất phát từ đỉnh $%s$, ta có:\\\\\n'
        '$\\left|%s\\right| = \\left|%s\\right| = \\left|%s\\right| = a$ và '
        '$%s \\cdot %s = %s \\cdot %s = %s \\cdot %s = a^2 \\cos 60^\\circ = \\dfrac{a^2}{2}$.\\\\\n'
        'Biểu diễn $%s$ và $%s$ theo các vectơ cạnh xuất phát từ $%s$:\\\\\n'
        '%s;\\\\\n'
        '%s.\\\\\n'
        'Suy ra tích vô hướng:\\\\\n'
        '%s.\\\\\n'
        'Tính độ dài các vectơ:\\\\\n'
        '%s;\\\\\n'
        '%s.\\\\\n'
        'Vậy cosin của góc giữa hai vectơ $%s$ và $%s$ là:\\\\\n'
        '$\\cos\\left(%s, %s\\right) = \\dfrac{%s \\cdot %s}{\\left|%s\\right| \\cdot \\left|%s\\right|} = '
        '\\dfrac{%s}{%s \\cdot %s} = %s \\approx %s$.'
    ) % (
        origin,
        b0, b1, b2,
        b0, b1, b1, b2, b2, b0,
        u_tex, v_tex, origin,
        u_desc,
        v_desc,
        dot_detail,
        norm_u_detail,
        norm_v_detail,
        u_tex, v_tex,
        u_tex, v_tex, u_tex, v_tex, u_tex, v_tex,
        dot_res_tex, len_u_tex, len_v_tex, cos_exact_tex, ans_str,
    )

    dapan = ' \\shortans[0]{$%s$} ' % (ans_str)
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content
