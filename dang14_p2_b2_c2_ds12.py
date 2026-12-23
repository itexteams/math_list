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


def bt_dang14_p2_b2_c2_ds12(self):
    def fmt_frac_vi(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        d = (Decimal(fr.numerator) / Decimal(fr.denominator)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    def fmt_sqrt_vi(fr):
        val = Decimal(str(math.sqrt(float(fr)))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        return ('%s' % val).replace('.', ',')

    def rand_freqs_mean(N, h, equal_to_center):
        # Sinh 5 tần số >= 2 có tổng N
        while True:
            n1 = random.randint(2, N // 4)
            n5 = random.randint(2, N // 4)
            n2 = random.randint(4, N // 3)
            n4 = random.randint(4, N // 3)
            n3 = N - n1 - n2 - n4 - n5
            if n3 < 5:
                continue
            diff = (-2) * n1 + (-1) * n2 + 1 * n4 + 2 * n5
            if equal_to_center:
                if diff != 0:
                    continue
            else:
                if diff == 0 or (diff * h * 4) % N != 0:
                    continue
            return [n1, n2, n3, n4, n5]

    # Random trạng thái đúng/sai cho 4 ý (đảm bảo 1 <= số ý đúng <= 3)
    valid_tf = [
        (tf_a, tf_b, tf_c, tf_d)
        for tf_a in (True, False)
        for tf_b in (True, False)
        for tf_c in (True, False)
        for tf_d in (True, False)
        if 1 <= (int(tf_a) + int(tf_b) + int(tf_c) + int(tf_d)) <= 3
    ]
    tf_a, tf_b, tf_c, tf_d = random.choice(valid_tf)

    while True:
        M0 = random.choice([200, 250, 250, 300, 400, 500])
        h = random.choice([2, 2, 4])
        N = random.choice([40, 40, 60, 80])

        x0 = M0 - (5 * h) // 2
        bounds = [x0 + i * h for i in range(6)]
        mids = [x0 + h // 2 + i * h for i in range(5)]

        freqs_A = rand_freqs_mean(N, h, True)
        freqs_B = rand_freqs_mean(N, h, tf_c)

        # Tính Q1, Q3 của dây chuyền A
        cf_A = []
        s_run = 0
        for v in freqs_A:
            s_run += v
            cf_A.append(s_run)

        pos_q1 = Fraction(N, 4)
        pos_q3 = Fraction(3 * N, 4)
        idx_q1 = next(idx for idx, cf in enumerate(cf_A) if cf >= pos_q1)
        idx_q3 = next(idx for idx, cf in enumerate(cf_A) if cf >= pos_q3)

        # Yêu cầu Q1, Q3 nằm gọn trong nhóm (1 <= idx_q1 < idx_q3 <= 3) và có số thập phân hữu hạn <= 2 chữ số
        if not (idx_q1 in (0, 1, 2) and idx_q3 in (2, 3, 4) and idx_q1 < idx_q3):
            continue

        cf_prev_q1 = cf_A[idx_q1 - 1] if idx_q1 > 0 else 0
        cf_prev_q3 = cf_A[idx_q3 - 1] if idx_q3 > 0 else 0
        if not (cf_prev_q1 < pos_q1 < cf_A[idx_q1] and cf_prev_q3 < pos_q3 < cf_A[idx_q3]):
            continue

        Q1_A = Fraction(bounds[idx_q1]) + ((pos_q1 - cf_prev_q1) / freqs_A[idx_q1]) * h
        Q3_A = Fraction(bounds[idx_q3]) + ((pos_q3 - cf_prev_q3) / freqs_A[idx_q3]) * h
        delta_Q = Q3_A - Q1_A

        if 100 % Q1_A.denominator != 0 or 100 % Q3_A.denominator != 0 or 100 % delta_Q.denominator != 0:
            continue

        # Tính số trung bình và phương sai chính xác bằng Fraction
        mean_A = Fraction(sum(freqs_A[i] * mids[i] for i in range(5)), N)
        mean_B = Fraction(sum(freqs_B[i] * mids[i] for i in range(5)), N)

        var_A = Fraction(sum(freqs_A[i] * (mids[i] ** 2) for i in range(5)), N) - mean_A ** 2
        var_B = Fraction(sum(freqs_B[i] * (mids[i] ** 2) for i in range(5)), N) - mean_B ** 2

        if abs(float(var_A) - float(var_B)) < 0.5:
            continue
        break

    # Ý a): Nhóm chứa tứ phân vị thứ nhất của dây chuyền A
    if tf_a:
        idx_a_given = idx_q1
    else:
        other_idxs = [k for k in [0, 1, 2, 3] if k != idx_q1]
        idx_a_given = random.choice(other_idxs)

    stmt_a = '%sNhóm chứa tứ phân vị thứ nhất của mẫu số liệu ghép nhóm dây chuyền $A$ là $[%s; %s)$' % (
        '\\True ' if tf_a else '  ',
        bounds[idx_a_given], bounds[idx_a_given + 1]
    )

    # Ý b): Khoảng tứ phân vị của dây chuyền A
    if tf_b:
        delta_Q_given = delta_Q
    else:
        while True:
            cand = delta_Q + random.choice([Fraction(-1, 5), Fraction(1, 5), Fraction(-2, 5), Fraction(2, 5), Fraction(3, 10)])
            if cand > 0 and cand != delta_Q:
                delta_Q_given = cand
                break

    stmt_b = '%sKhoảng tứ phân vị của mẫu số liệu ghép nhóm dây chuyền $A$ bằng $%s$ gam' % (
        '\\True ' if tf_b else '  ',
        fmt_frac_vi(delta_Q_given)
    )

    # Ý c): Số trung bình của cả hai dây chuyền đều bằng M0 gam
    stmt_c = '%sSố trung bình của mẫu số liệu ghép nhóm ở cả hai dây chuyền đều bằng $%s$ gam' % (
        '\\True ' if tf_c else '  ',
        M0
    )

    # Ý d): So sánh độ lệch chuẩn (dây chuyền có độ lệch chuẩn nhỏ hơn đóng gói đồng đều hơn)
    a_better = var_A < var_B
    claim_A_better = a_better if tf_d else (not a_better)
    if claim_A_better:
        stmt_d = '%sCăn cứ vào độ lệch chuẩn của hai mẫu số liệu ghép nhóm, dây chuyền $A$ đóng gói đồng đều hơn dây chuyền $B$' % (
            '\\True ' if tf_d else '  '
        )
    else:
        stmt_d = '%sCăn cứ vào độ lệch chuẩn của hai mẫu số liệu ghép nhóm, dây chuyền $B$ đóng gói đồng đều hơn dây chuyền $A$' % (
            '\\True ' if tf_d else '  '
        )

    list_1 = [stmt_d, stmt_a, stmt_b, stmt_c]

    noidungcauhoi = (
        'Một cơ sở chế biến đặc sản tại Lạng Sơn tiến hành kiểm tra độ ổn định của hai dây chuyền đóng gói tự động $A$ và $B$ đối với sản phẩm hoa hồi khô có khối lượng định mức $%s$ gam/gói. '
        'Bộ phận kiểm định lấy ngẫu nhiên $%s$ gói từ dây chuyền $A$ và $%s$ gói từ dây chuyền $B$, thu được bảng phân bố tần số ghép nhóm về khối lượng (đơn vị: gam) như sau:\n'
        '\\begin{center}\n'
        '\\renewcommand{\\arraystretch}{1.4}\n'
        '\\setlength{\\tabcolsep}{5pt}\n'
        '\\begin{tabular}{|c|c|c|c|c|c|}\n'
        '\\hline\n'
        '\\textbf{Khối lượng (gam)} & \\makebox[1.85cm][c]{$[%s; %s)$} & \\makebox[1.85cm][c]{$[%s; %s)$} & \\makebox[1.85cm][c]{$[%s; %s)$} & \\makebox[1.85cm][c]{$[%s; %s)$} & \\makebox[1.85cm][c]{$[%s; %s)$} \\\\\n'
        '\\hline\n'
        '\\textbf{Số gói dây chuyền A} & \\makebox[1.85cm][c]{$%s$} & \\makebox[1.85cm][c]{$%s$} & \\makebox[1.85cm][c]{$%s$} & \\makebox[1.85cm][c]{$%s$} & \\makebox[1.85cm][c]{$%s$} \\\\\n'
        '\\hline\n'
        '\\textbf{Số gói dây chuyền B} & \\makebox[1.85cm][c]{$%s$} & \\makebox[1.85cm][c]{$%s$} & \\makebox[1.85cm][c]{$%s$} & \\makebox[1.85cm][c]{$%s$} & \\makebox[1.85cm][c]{$%s$} \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
    ) % (
        M0, N, N,
        bounds[0], bounds[1], bounds[1], bounds[2], bounds[2], bounds[3], bounds[3], bounds[4], bounds[4], bounds[5],
        freqs_A[0], freqs_A[1], freqs_A[2], freqs_A[3], freqs_A[4],
        freqs_B[0], freqs_B[1], freqs_B[2], freqs_B[3], freqs_B[4]
    )

    mean_A_str = fmt_frac_vi(mean_A)
    mean_B_str = fmt_frac_vi(mean_B)
    var_A_str = fmt_frac_vi(var_A)
    var_B_str = fmt_frac_vi(var_B)
    sA_str = fmt_sqrt_vi(var_A)
    sB_str = fmt_sqrt_vi(var_B)
    cmp_sym = '<' if var_A < var_B else '>'
    better_line = 'A' if var_A < var_B else 'B'
    worse_line = 'B' if var_A < var_B else 'A'

    sum_nc_A = sum(freqs_A[i] * mids[i] for i in range(5))
    sum_nc_B = sum(freqs_B[i] * mids[i] for i in range(5))
    sum_nc2_A = sum(freqs_A[i] * (mids[i] ** 2) for i in range(5))
    sum_nc2_B = sum(freqs_B[i] * (mids[i] ** 2) for i in range(5))

    if tf_c:
        kl_c = 'Suy ra $\\overline{x}_A = \\overline{x}_B = %s$ (gam). Vậy c) đúng.' % M0
    else:
        kl_c = 'Suy ra $\\overline{x}_A = %s$ (gam) và $\\overline{x}_B = %s \\neq %s$ (gam). Vậy c) sai.' % (mean_A_str, mean_B_str, M0)

    loigiai = (
        'a) Cỡ mẫu của dây chuyền $A$ là $n = %s$, suy ra $\\dfrac{n}{4} = %s$.\\\\\n'
        'Tần số tích lũy của các nhóm lần lượt là $%s$; $%s$; $%s$; $%s$; $%s$.\\\\\n'
        'Do đó nhóm chứa tứ phân vị thứ nhất $Q_1$ của dây chuyền $A$ là $[%s; %s)$. Vậy a) %s.\\\\\n'
        'b) Tứ phân vị thứ nhất của dây chuyền $A$ là:\n'
        '$$Q_1 = %s + \\dfrac{%s - %s}{%s} \\cdot %s = %s.$$\n'
        'Vì $\\dfrac{3n}{4} = %s$ nên nhóm chứa $Q_3$ là $[%s; %s)$, suy ra:\n'
        '$$Q_3 = %s + \\dfrac{%s - %s}{%s} \\cdot %s = %s.$$\n'
        'Khoảng tứ phân vị của dây chuyền $A$ là $\\Delta_Q = Q_3 - Q_1 = %s - %s = %s$ (gam). Vậy b) %s.\\\\\n'
        'c) Giá trị đại diện của các nhóm lần lượt là $%s$; $%s$; $%s$; $%s$; $%s$.\\\\\n'
        'Số trung bình của hai mẫu số liệu ghép nhóm là:\n'
        '$$\\overline{x}_A = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = \\dfrac{%s}{%s} = %s;$$\n'
        '$$\\overline{x}_B = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = \\dfrac{%s}{%s} = %s.$$\n'
        '%s\\\\\n'
        'd) Phương sai và độ lệch chuẩn của hai mẫu số liệu ghép nhóm là:\n'
        '$$\\begin{aligned}\n'
        's_A^2 &= \\dfrac{%s}{%s} - %s^2 = %s \\Rightarrow s_A \\approx %s, \\\\\n'
        's_B^2 &= \\dfrac{%s}{%s} - %s^2 = %s \\Rightarrow s_B \\approx %s.\n'
        '\\end{aligned}$$\n'
        'Vì $s_A %s s_B$ nên dây chuyền $%s$ đóng gói đồng đều hơn dây chuyền $%s$. Vậy d) %s.'
    ) % (
        N, N // 4,
        cf_A[0], cf_A[1], cf_A[2], cf_A[3], cf_A[4],
        bounds[idx_q1], bounds[idx_q1 + 1], 'đúng' if tf_a else 'sai',
        bounds[idx_q1], N // 4, cf_prev_q1, freqs_A[idx_q1], h, fmt_frac_vi(Q1_A),
        (3 * N) // 4, bounds[idx_q3], bounds[idx_q3 + 1],
        bounds[idx_q3], (3 * N) // 4, cf_prev_q3, freqs_A[idx_q3], h, fmt_frac_vi(Q3_A),
        fmt_frac_vi(Q3_A), fmt_frac_vi(Q1_A), fmt_frac_vi(delta_Q), 'đúng' if tf_b else 'sai',
        mids[0], mids[1], mids[2], mids[3], mids[4],
        freqs_A[0], mids[0], freqs_A[1], mids[1], freqs_A[2], mids[2], freqs_A[3], mids[3], freqs_A[4], mids[4], N, sum_nc_A, N, mean_A_str,
        freqs_B[0], mids[0], freqs_B[1], mids[1], freqs_B[2], mids[2], freqs_B[3], mids[3], freqs_B[4], mids[4], N, sum_nc_B, N, mean_B_str,
        kl_c,
        sum_nc2_A, N, mean_A_str, var_A_str, sA_str,
        sum_nc2_B, N, mean_B_str, var_B_str, sB_str,
        cmp_sym, better_line, worse_line, 'đúng' if tf_d else 'sai'
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\choiceTFn \n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '{' + str(list_1[0]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
