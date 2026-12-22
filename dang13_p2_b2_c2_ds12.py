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


def bt_dang13_p2_b2_c2_ds12(self):
    def fmt_dec(val):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = '{:f}'.format(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    def rand_freqs(total_n):
        while True:
            f0 = randint(1, 5)
            f1 = randint(3, 12)
            f2 = randint(8, 18)
            f3 = randint(4, 14)
            f4 = total_n - (f0 + f1 + f2 + f3)
            if 1 <= f4 <= 10:
                return [f0, f1, f2, f3, f4]

    # Random tham số bảng 5 nhóm điểm kiểm tra
    a0, h = random.choice([(5, 1), (5, 1), (4, 1), (0, 2)])
    k = 5
    a_last = a0 + k * h
    R_true = a_last - a0
    mids_rat = [Rational(2 * a0 + (2 * i + 1) * h, 2) for i in range(k)]

    n_A = random.choice([30, 40, 40, 50])
    n_B = random.choice([30, 40, 40, 50])

    while True:
        freqs_A = rand_freqs(n_A)
        freqs_B = rand_freqs(n_B)
        if freqs_A == freqs_B:
            continue

        mean_A_rat = sum(freqs_A[i] * mids_rat[i] for i in range(k)) / n_A
        mean_B_rat = sum(freqs_B[i] * mids_rat[i] for i in range(k)) / n_B
        var_A_rat = sum(freqs_A[i] * (mids_rat[i] ** 2) for i in range(k)) / n_A - mean_A_rat ** 2
        var_B_rat = sum(freqs_B[i] * (mids_rat[i] ** 2) for i in range(k)) / n_B - mean_B_rat ** 2

        if abs(mean_A_rat - mean_B_rat) >= Rational(1, 5) and abs(var_A_rat - var_B_rat) >= Rational(1, 10):
            break

    mean_A_dec = Decimal(mean_A_rat.p) / Decimal(mean_A_rat.q)
    mean_B_dec = Decimal(mean_B_rat.p) / Decimal(mean_B_rat.q)
    var_A_dec = Decimal(var_A_rat.p) / Decimal(var_A_rat.q)
    var_B_dec = Decimal(var_B_rat.p) / Decimal(var_B_rat.q)
    std_A_dec = var_A_dec.sqrt().quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    std_B_dec = var_B_dec.sqrt().quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    mids_str_list = [fmt_dec(Decimal(m.p) / Decimal(m.q)) for m in mids_rat]
    mean_A_str = fmt_dec(mean_A_dec)
    mean_B_str = fmt_dec(mean_B_dec)
    var_A_str = fmt_dec(var_A_dec.quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP))
    var_B_str = fmt_dec(var_B_dec.quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP))
    std_A_str = fmt_dec(std_A_dec)
    std_B_str = fmt_dec(std_B_dec)

    # Tạo bảng số liệu ghép nhóm
    group_cells = []
    for i in range(k):
        left_ep = a0 + i * h
        right_ep = a0 + (i + 1) * h
        if i < k - 1:
            group_cells.append('$[%s;%s)$' % (str(left_ep), str(right_ep)))
        else:
            group_cells.append('$[%s;%s]$' % (str(left_ep), str(right_ep)))
    row_nhom = ' & '.join(group_cells)
    row_A = ' & '.join('$%s$' % str(f) for f in freqs_A)
    row_B = ' & '.join('$%s$' % str(f) for f in freqs_B)

    bang_so_lieu = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\n'
        '\\textbf{Khoảng điểm} & %s \\\\\n'
        '\\hline\n'
        '\\textbf{Lớp 12A (số học sinh)} & %s \\\\\n'
        '\\hline\n'
        '\\textbf{Lớp 12B (số học sinh)} & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
        % (row_nhom, row_A, row_B)
    )

    noidungcauhoi = (
        'Khảo sát điểm kiểm tra môn Toán của hai lớp $12A$ và $12B$ thu được kết quả ở bảng số liệu ghép nhóm sau:\n'
        '%s'
        % bang_so_lieu
    )

    # Ý a: Cỡ mẫu lớp 12A
    wrong_nA = n_A + random.choice([-5, 5, 10])
    a_da_d = '\\True Cỡ mẫu dữ liệu khảo sát của lớp $12A$ là $n_A = %s$' % str(n_A)
    a_da_s = 'Cỡ mẫu dữ liệu khảo sát của lớp $12A$ là $n_A = %s$' % str(wrong_nA)
    list_a = [a_da_d, a_da_s]
    sum_A_expr = ' + '.join(str(f) for f in freqs_A)
    lg_a_base = 'Cỡ mẫu dữ liệu khảo sát của lớp $12A$ là $n_A = %s = %s$.' % (sum_A_expr, str(n_A))
    list_lg_a = [lg_a_base + ' Mệnh đề đúng.', lg_a_base + ' Do đó không phải $%s$. Mệnh đề sai.' % str(wrong_nA)]

    # Ý b: Khoảng biến thiên lớp 12B
    wrong_R = R_true - h if R_true - h > 0 else R_true + h
    if a0 > 0 and wrong_R != a_last:
        wrong_R = random.choice([R_true - h, a_last])
    b_da_d = '\\True Khoảng biến thiên của mẫu số liệu lớp $12B$ là $R_B = %s$' % str(R_true)
    b_da_s = 'Khoảng biến thiên của mẫu số liệu lớp $12B$ là $R_B = %s$' % str(wrong_R)
    list_b = [b_da_d, b_da_s]
    lg_b_base = (
        'Vì cả nhóm đầu $[%s;%s)$ và nhóm cuối $[%s;%s]$ của lớp $12B$ đều có tần số khác $0$ nên khoảng biến thiên của mẫu số liệu lớp $12B$ là $R_B = %s - %s = %s$.'
        % (str(a0), str(a0 + h), str(a_last - h), str(a_last), str(a_last), str(a0), str(R_true))
    )
    list_lg_b = [lg_b_base + ' Mệnh đề đúng.', lg_b_base + ' Do đó không phải $%s$. Mệnh đề sai.' % str(wrong_R)]

    # Ý c: So sánh điểm trung bình của 12A và 12B
    if mean_A_rat > mean_B_rat:
        c_da_d = '\\True Điểm trung bình kiểm tra của lớp $12A$ lớn hơn điểm trung bình kiểm tra của lớp $12B$'
        c_da_s = 'Điểm trung bình kiểm tra của lớp $12A$ nhỏ hơn điểm trung bình kiểm tra của lớp $12B$'
        cmp_mean_tex = '>'
    else:
        c_da_d = '\\True Điểm trung bình kiểm tra của lớp $12A$ nhỏ hơn điểm trung bình kiểm tra của lớp $12B$'
        c_da_s = 'Điểm trung bình kiểm tra của lớp $12A$ lớn hơn điểm trung bình kiểm tra của lớp $12B$'
        cmp_mean_tex = '<'
    list_c = [c_da_d, c_da_s]
    expr_mean_A = ' + '.join('%s \\cdot %s' % (str(freqs_A[i]), mids_str_list[i]) for i in range(k))
    expr_mean_B = ' + '.join('%s \\cdot %s' % (str(freqs_B[i]), mids_str_list[i]) for i in range(k))
    lg_c_base = (
        'Giá trị đại diện của các nhóm lần lượt là %s.\\\\\n'
        'Điểm trung bình của lớp $12A$: $\\overline{x}_A = \\dfrac{%s}{%s} = %s$.\\\\\n'
        'Điểm trung bình của lớp $12B$: $\\overline{x}_B = \\dfrac{%s}{%s} = %s$.\\\\\n'
        'Vì $%s %s %s$ nên $\\overline{x}_A %s \\overline{x}_B$.'
        % (
            '; '.join('$%s$' % s for s in mids_str_list),
            expr_mean_A, str(n_A), mean_A_str,
            expr_mean_B, str(n_B), mean_B_str,
            mean_A_str, cmp_mean_tex, mean_B_str, cmp_mean_tex,
        )
    )
    list_lg_c = [lg_c_base + ' Mệnh đề đúng.', lg_c_base + ' Mệnh đề sai.']

    # Ý d: So sánh độ lệch chuẩn của 12A và 12B
    if var_A_rat < var_B_rat:
        d_da_d = '\\True Độ lệch chuẩn của mẫu số liệu lớp $12A$ nhỏ hơn độ lệch chuẩn của mẫu số liệu lớp $12B$'
        d_da_s = 'Độ lệch chuẩn của mẫu số liệu lớp $12A$ lớn hơn độ lệch chuẩn của mẫu số liệu lớp $12B$'
        cmp_std_tex = '<'
    else:
        d_da_d = '\\True Độ lệch chuẩn của mẫu số liệu lớp $12A$ lớn hơn độ lệch chuẩn của mẫu số liệu lớp $12B$'
        d_da_s = 'Độ lệch chuẩn của mẫu số liệu lớp $12A$ nhỏ hơn độ lệch chuẩn của mẫu số liệu lớp $12B$'
        cmp_std_tex = '>'
    list_d = [d_da_d, d_da_s]
    sq_A_expr = ' + '.join('%s \\cdot (%s)^2' % (str(freqs_A[i]), mids_str_list[i]) for i in range(k))
    sq_B_expr = ' + '.join('%s \\cdot (%s)^2' % (str(freqs_B[i]), mids_str_list[i]) for i in range(k))
    lg_d_base = (
        'Phương sai và độ lệch chuẩn của lớp $12A$:\\\\\n'
        '$s_A^2 = \\dfrac{%s}{%s} - (%s)^2 = %s \\Rightarrow s_A = \\sqrt{s_A^2} \\approx %s$.\\\\\n'
        'Phương sai và độ lệch chuẩn của lớp $12B$:\\\\\n'
        '$s_B^2 = \\dfrac{%s}{%s} - (%s)^2 = %s \\Rightarrow s_B = \\sqrt{s_B^2} \\approx %s$.\\\\\n'
        'Vì $s_A %s s_B$ nên độ lệch chuẩn của mẫu số liệu lớp $12A$ %s độ lệch chuẩn của lớp $12B$.'
        % (
            sq_A_expr, str(n_A), mean_A_str, var_A_str, std_A_str,
            sq_B_expr, str(n_B), mean_B_str, var_B_str, std_B_str,
            cmp_std_tex, 'nhỏ hơn' if cmp_std_tex == '<' else 'lớn hơn',
        )
    )
    list_lg_d = [lg_d_base + ' Mệnh đề đúng.', lg_d_base + ' Mệnh đề sai.']

    # Chọn tổ hợp sao cho 1 <= số ý đúng <= 3
    while True:
        ia = random.choice([0, 1])
        ib = random.choice([0, 1])
        ic = random.choice([0, 1])
        id_ = random.choice([0, 1])
        answers = [list_a[ia], list_b[ib], list_c[ic], list_d[id_]]
        true_count = sum('\\True' in ans for ans in answers)
        if 1 <= true_count <= 3:
            break

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(list_a[ia]) + '}\n'
        '{' + str(list_b[ib]) + '}\n'
        '{' + str(list_c[ic]) + '}\n'
        '{' + str(list_d[id_]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(list_lg_a[ia]) + '\n'
        '\\item ' + str(list_lg_b[ib]) + '\n'
        '\\item ' + str(list_lg_c[ic]) + '\n'
        '\\item ' + str(list_lg_d[id_]) + '\n'
        '\\end{enumEX}\n}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
