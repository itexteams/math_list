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
    QApplication, QWidget, QMainWindow, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QWidget, QMainWindow, QVBoxLayout, QHBoxLayout,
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


def bt_dang85_p2_b3_c1_hh12(self):
    def sqfree(num):
        res = 1
        d = 2
        while d * d <= num:
            c = 0
            while num % d == 0:
                num //= d
                c += 1
            if c % 2 == 1:
                res *= d
            d += 1
        return res * num

    def det3(mat):
        return (
            mat[0][0] * (mat[1][1] * mat[2][2] - mat[1][2] * mat[2][1])
            - mat[0][1] * (mat[1][0] * mat[2][2] - mat[1][2] * mat[2][0])
            + mat[0][2] * (mat[1][0] * mat[2][1] - mat[1][1] * mat[2][0])
        )

    def solve3(mat, rhs_vec):
        d = det3(mat)
        if d == 0:
            return None
        sol = []
        for col in range(3):
            mc = [[rhs_vec[r] if j == col else mat[r][j] for j in range(3)] for r in range(3)]
            sol.append(Fraction(det3(mc), d))
        return sol

    def fmt_frac(fr):
        if fr.denominator == 1:
            return '%s' % fr.numerator
        if fr.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(fr.numerator), fr.denominator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    def fmt_pt_frac(pt):
        return '\\left(%s; %s; %s\\right)' % (fmt_frac(pt[0]), fmt_frac(pt[1]), fmt_frac(pt[2]))

    def fmt_lin3(c1, c2, c3, rhs_val):
        parts = []
        for coef, vname in ((c1, 'a'), (c2, 'b'), (c3, 'c')):
            if coef == 0:
                continue
            if not parts:
                if coef == 1:
                    parts.append(vname)
                elif coef == -1:
                    parts.append('-%s' % vname)
                else:
                    parts.append('%s%s' % (coef, vname))
            else:
                if coef == 1:
                    parts.append('+ %s' % vname)
                elif coef == -1:
                    parts.append('- %s' % vname)
                elif coef > 0:
                    parts.append('+ %s%s' % (coef, vname))
                else:
                    parts.append('- %s%s' % (abs(coef), vname))
        return '%s = %s' % (' '.join(parts), rhs_val)

    def fmt_sq(v):
        if v < 0:
            return '(%s)^2' % v
        return '%s^2' % v

    while True:
        A = (randint(-6, 6), randint(-6, 6), randint(-6, 6))
        B = (randint(-6, 6), randint(-6, 6), randint(-6, 6))
        C = (randint(-6, 6), randint(-6, 6), randint(-6, 6))
        oa2 = A[0] ** 2 + A[1] ** 2 + A[2] ** 2
        oc2 = C[0] ** 2 + C[1] ** 2 + C[2] ** 2
        if oa2 == 0 or oc2 == 0:
            continue
        dot_ac = A[0] * C[0] + A[1] * C[1] + A[2] * C[2]
        if dot_ac == 0:
            continue
        if (A[1] * C[2] - A[2] * C[1], A[2] * C[0] - A[0] * C[2], A[0] * C[1] - A[1] * C[0]) == (0, 0, 0):
            continue
        if sqfree(oa2 * oc2) > 35:
            continue

        ab = (B[0] - A[0], B[1] - A[1], B[2] - A[2])
        ac = (C[0] - A[0], C[1] - A[1], C[2] - A[2])
        n_vec = (
            ab[1] * ac[2] - ab[2] * ac[1],
            ab[2] * ac[0] - ab[0] * ac[2],
            ab[0] * ac[1] - ab[1] * ac[0],
        )
        if n_vec == (0, 0, 0):
            continue

        ob2 = B[0] ** 2 + B[1] ** 2 + B[2] ** 2
        eq1 = (2 * ab[0], 2 * ab[1], 2 * ab[2], ob2 - oa2)
        eq2 = (2 * ac[0], 2 * ac[1], 2 * ac[2], oc2 - oa2)
        eq3 = (n_vec[0], n_vec[1], n_vec[2], n_vec[0] * A[0] + n_vec[1] * A[1] + n_vec[2] * A[2])

        I_sol = solve3([[eq1[0], eq1[1], eq1[2]], [eq2[0], eq2[1], eq2[2]], [eq3[0], eq3[1], eq3[2]]], [eq1[3], eq2[3], eq3[3]])
        if not I_sol or max(v.denominator for v in I_sol) > 2:
            continue
        sum_I_frac = I_sol[0] + 2 * I_sol[1] + I_sol[2]
        if sum_I_frac.denominator != 1 or sum_I_frac == 0:
            continue
        sum_I = sum_I_frac.numerator

        k_ratio = random.choice([2, 3, 4])
        bc = (C[0] - B[0], C[1] - B[1], C[2] - B[2])
        M_sol = [B[i] + Fraction(bc[i], k_ratio + 1) for i in range(3)]
        val_M_frac = M_sol[0] + 2 * M_sol[1] + M_sol[2]
        if val_M_frac.denominator != 1 or val_M_frac == 0:
            continue
        val_M = val_M_frac.numerator
        break

    k_word_map = {2: 'hai', 3: 'ba', 4: 'bốn'}
    k_word = k_word_map[k_ratio]

    num_true = random.choice([1, 2, 2, 3])
    flags = [True] * num_true + [False] * (4 - num_true)
    random.shuffle(flags)
    flag_a, flag_b, flag_c, flag_d = flags

    # Ý a) AC
    ac2 = ac[0] ** 2 + ac[1] ** 2 + ac[2] ** 2
    ac_exact = sp.sqrt(ac2)
    ac_true_tex = sp.latex(ac_exact)
    if flag_a:
        ac_stmt_tex = ac_true_tex
        da_a = '\\True $AC = %s$' % ac_stmt_tex
    else:
        ac_wrong_sq = ac2 + random.choice([-2, -1, 1, 2])
        if ac_wrong_sq <= 0 or ac_wrong_sq == ac2:
            ac_wrong_sq = ac2 + 3
        ac_stmt_tex = sp.latex(sp.sqrt(ac_wrong_sq))
        da_a = '$AC = %s$' % ac_stmt_tex

    # Ý b) cos(AOC)
    cos_exact = sp.simplify(sp.Rational(dot_ac, 1) / sp.sqrt(oa2 * oc2))
    cos_true_tex = sp.latex(cos_exact)
    if flag_b:
        cos_stmt_tex = cos_true_tex
        da_b = '\\True $\\cos\\widehat{AOC} = %s$' % cos_stmt_tex
    else:
        cos_stmt_tex = sp.latex(-cos_exact)
        da_b = '$\\cos\\widehat{AOC} = %s$' % cos_stmt_tex

    # Ý c) Tâm ngoại tiếp I(a; b; c)
    if flag_c:
        sum_I_stmt = sum_I
        da_c = '\\True Tâm đường tròn ngoại tiếp của tam giác $ABC$ là $I(a; b; c)$. Khi đó $a + 2b + c = %s$' % sum_I_stmt
    else:
        sum_I_stmt = random.choice([-sum_I, sum_I + random.choice([-4, -2, 2, 4])])
        if sum_I_stmt == sum_I:
            sum_I_stmt = sum_I + 2
        da_c = 'Tâm đường tròn ngoại tiếp của tam giác $ABC$ là $I(a; b; c)$. Khi đó $a + 2b + c = %s$' % sum_I_stmt

    # Ý d) Điểm M trên cạnh BC
    if flag_d:
        val_M_stmt = val_M
        da_d = '\\True Điểm $M(x_0; y_0; z_0)$ thuộc cạnh $BC$ sao cho diện tích tam giác $MAC$ gấp %s lần diện tích tam giác $MAB$. Khi đó $x_0 + 2y_0 + z_0 = %s$' % (k_word, val_M_stmt)
    else:
        val_M_stmt = -val_M
        da_d = 'Điểm $M(x_0; y_0; z_0)$ thuộc cạnh $BC$ sao cho diện tích tam giác $MAC$ gấp %s lần diện tích tam giác $MAB$. Khi đó $x_0 + 2y_0 + z_0 = %s$' % (k_word, val_M_stmt)

    noidungcauhoi = (
        'Trong không gian $Oxyz$, cho tam giác $ABC$ có $A(%s; %s; %s)$, $B(%s; %s; %s)$ và $C(%s; %s; %s)$.'
    ) % (A[0], A[1], A[2], B[0], B[1], B[2], C[0], C[1], C[2])

    ac_step_tex = '\\sqrt{%s}' % ac2 if ac_true_tex == '\\sqrt{%s}' % ac2 else '\\sqrt{%s} = %s' % (ac2, ac_true_tex)

    loigiai = (
        '\\textbf{a) %s.} Ta có $\\overrightarrow{AC} = (%s; %s; %s) \\Rightarrow AC = \\sqrt{%s + %s + %s} = %s$.\\\\ \n'
        '\\textbf{b) %s.} Ta có $\\overrightarrow{OA} = (%s; %s; %s)$, $\\overrightarrow{OC} = (%s; %s; %s)$.\\\\ \n'
        'Suy ra $\\cos\\widehat{AOC} = \\dfrac{\\overrightarrow{OA} \\cdot \\overrightarrow{OC}}{OA \\cdot OC} = \\dfrac{%s}{\\sqrt{%s} \\cdot \\sqrt{%s}} = %s$.\\\\ \n'
        '\\textbf{c) %s.} Tâm đường tròn ngoại tiếp $I(a; b; c)$ của tam giác $ABC$ thỏa mãn:\\\\ \n'
        '$\\begin{cases} IA^2 = IB^2 \\\\ IA^2 = IC^2 \\\\ \\left[\\overrightarrow{AB}, \\overrightarrow{AC}\\right] \\cdot \\overrightarrow{AI} = 0 \\end{cases} '
        '\\Leftrightarrow \\begin{cases} %s \\\\ %s \\\\ %s \\end{cases} '
        '\\Rightarrow I%s$.\\\\ \n'
        'Khi đó $a + 2b + c = %s$.\\\\ \n'
        '\\textbf{d) %s.} Vì điểm $M(x_0; y_0; z_0)$ thuộc cạnh $BC$ và $S_{\\triangle MAC} = %s S_{\\triangle MAB}$ nên $\\dfrac{MC}{MB} = %s$, suy ra $BC = %s MB$, tức $\\overrightarrow{BM} = \\dfrac{1}{%s}\\overrightarrow{BC}$.\\\\ \n'
        'Với $\\overrightarrow{BC} = (%s; %s; %s)$, ta có $M%s$.\\\\ \n'
        'Khi đó $x_0 + 2y_0 + z_0 = %s$.'
    ) % (
        'Đúng' if flag_a else 'Sai', ac[0], ac[1], ac[2], fmt_sq(ac[0]), fmt_sq(ac[1]), fmt_sq(ac[2]), ac_step_tex,
        'Đúng' if flag_b else 'Sai', A[0], A[1], A[2], C[0], C[1], C[2],
        dot_ac, oa2, oc2, cos_true_tex,
        'Đúng' if flag_c else 'Sai',
        fmt_lin3(*eq1), fmt_lin3(*eq2), fmt_lin3(*eq3), fmt_pt_frac(I_sol),
        sum_I,
        'Đúng' if flag_d else 'Sai', k_ratio, k_ratio, k_ratio + 1, k_ratio + 1,
        bc[0], bc[1], bc[2], fmt_pt_frac(M_sol),
        val_M
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(da_a) + '}\n'
        '{' + str(da_b) + '}\n'
        '{' + str(da_c) + '}\n'
        '{' + str(da_d) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
