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


def bt_dang88_p3_b2_c1_ds12(self):
    def fmt_decimal_comma(val, places=1):
        quant = Decimal('1') if places == 0 else Decimal('1.' + '0' * places)
        d = Decimal(str(val)).quantize(quant, rounding=ROUND_HALF_UP)
        s = format(d, 'f')
        return s.replace('.', ',')

    def fmt_ln_frac(fr):
        if fr.denominator == 1:
            return '\\ln %s' % fr.numerator
        return '\\ln\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    def fmt_coeff_frac(fr):
        if fr.denominator == 1:
            return '%s' % fr.numerator
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    def solve_min_wait(A_val, T_val, M_val):
        ratio = A_val * T_val / M_val
        def g_val(a_val):
            k_val = math.exp(a_val / T_val)
            return math.log(ratio) + math.log(1.0 + k_val) - (a_val * k_val) / (T_val * (1.0 + k_val)) - 1.0
        lo, hi = 1e-6, 80.0
        if g_val(lo) <= 0 or g_val(hi) >= 0:
            return None
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            if g_val(mid) > 0:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    candidates = []
    for T_cand in (2, 3, 4):
        for B_cand in range(2, 9):
            A_cand = B_cand * T_cand
            c_max = (A_cand * T_cand) / math.e
            for M_cand in range(8, 31):
                if 1.15 * c_max <= M_cand <= 1.80 * c_max:
                    a0 = solve_min_wait(A_cand, T_cand, M_cand)
                    if a0 is not None and 3.0 <= a0 <= 9.9:
                        frac_part = (a0 * 10.0) % 1.0
                        if abs(frac_part - 0.5) >= 0.03 and abs(a0 - round(a0)) > 0.06:
                            cmax_frac = (c_max * 100.0) % 1.0
                            if abs(cmax_frac - 0.5) >= 0.03:
                                ans_check = fmt_decimal_comma(a0, 1)
                                if len(ans_check) <= 4:
                                    candidates.append((A_cand, T_cand, M_cand, a0, c_max, ans_check))

    A, T, M_lim, a0_exact, c_max_val, ans_s = random.choice(candidates)
    B = A // T
    AT = A * T
    T2 = T * T

    ratio_K = Fraction(AT, M_lim)
    ratio_2K = Fraction(2 * AT, M_lim)

    c_max_str = fmt_decimal_comma(c_max_val, 2)
    K_coeff_str = fmt_coeff_frac(ratio_K)
    lnK_str = fmt_ln_frac(ratio_K)
    ln2K_str = fmt_ln_frac(ratio_2K)

    noidungcauhoi = (
        'Sau khi uống một liều thuốc, nồng độ thuốc trong máu của bệnh nhân sau $t$ giờ được mô hình hóa bởi công thức\n'
        '$$C(t) = %s t e^{\\tfrac{-t}{%s}} \\text{ (mg/L)},\\; t \\ge 0.$$ \n'
        'Bệnh nhân uống liều thứ hai giống hệt sau liều đầu $a$ giờ và nồng độ thuốc trong máu bằng tổng nồng độ do hai liều tạo ra. '
        'Để tránh ngộ độc, nồng độ thuốc không được vượt quá $%s\\text{ mg/L}$ tại bất kỳ thời điểm nào. '
        'Hỏi phải đợi ít nhất bao nhiêu giờ mới được uống liều thứ hai? (làm tròn kết quả đến hàng phần mười).'
    ) % (A, T, M_lim)

    loigiai = (
        'Ta có: $C(t) = %s t e^{\\tfrac{-t}{%s}} \\text{ (mg/L)},\\; t \\ge 0 \\Rightarrow C\'(t) = %s e^{\\tfrac{-t}{%s}}(%s - t) \\Rightarrow C\'(t) = 0 \\Leftrightarrow t = %s$.\n'
        '\\begin{center}\\vspace{-11pt}\n'
        '\\begin{tikzpicture}[scale=0.76, transform shape]\n'
        '\\tkzTabInit[espcl=2.5,lgt=1.5]\n'
        '{$t$/0.7,$C\'(t)$/0.7,$C(t)$/2.1}\n'
        '{$0$,$%s$,$+\\infty$}\n'
        '\\tkzTabLine{,+,0,-,}\n'
        '\\tkzTabVar{-/$0$,+/$\\dfrac{%s}{e}$,-/$0$}\n'
        '\\end{tikzpicture}\n'
        '\\vspace{-11pt}\\end{center}\n'
        'Như vậy một liều đơn đạt giá trị lớn nhất tại $t = %s$ và $\\max\\limits_{[0;+\\infty)} C(t) = C(%s) = \\dfrac{%s}{e} \\approx %s < %s$. '
        'Do đó chỉ cần xét $t \\ge a$.\\\\ \n'
        'Xét tổng nồng độ khi uống liều thứ hai sau liều đầu $a$ giờ tại thời điểm liều thứ nhất đã uống được $t$ giờ: '
        '$f(t) = C(t) + C(t-a) = %s t e^{\\tfrac{-t}{%s}} + %s(t-a)e^{\\tfrac{-(t-a)}{%s}} = %s e^{\\tfrac{-t}{%s}}\\left[\\left(e^{\\tfrac{a}{%s}} + 1\\right)t - a e^{\\tfrac{a}{%s}}\\right]$.\\\\ \n'
        'Đặt $k = e^{\\tfrac{a}{%s}}$, tổng nồng độ là $f(t) = C(t) + C(t-a) = %s e^{\\tfrac{-t}{%s}}\\left[(1+k)t - ak\\right]$.\\\\ \n'
        'Ta có $f\'(t) = %s e^{\\tfrac{-t}{%s}}\\left[-\\dfrac{1}{%s}(1+k)t + \\dfrac{1}{%s}ak + 1 + k\\right] \\Rightarrow f\'(t) = 0 \\Leftrightarrow t = %s + \\dfrac{ak}{1+k}$.\n'
        '\\begin{center}\\vspace{-11pt}\n'
        '\\begin{tikzpicture}[scale=0.76, transform shape]\n'
        '\\tkzTabInit[espcl=3.2,lgt=1.5]\n'
        '{$t$/1.2,$f\'(t)$/0.7,$f(t)$/2.1}\n'
        '{$a$,$%s + \\dfrac{ak}{1+k}$,$+\\infty$}\n'
        '\\tkzTabLine{,+,0,-,}\n'
        '\\tkzTabVar{-/,+/,-/}\n'
        '\\end{tikzpicture}\n'
        '\\vspace{-11pt}\\end{center}\n'
        'Xét bảng biến thiên hàm số $f(t)$ ta thấy: khi $t > a$ (tức là $\\dfrac{a}{1+k} < %s$, luôn đúng với mọi $a > 0$) thì giá trị lớn nhất của $f(t)$ đạt tại $t = %s + \\dfrac{ak}{1+k}$ '
        'với $\\max f(t) = f\\left(%s + \\dfrac{ak}{1+k}\\right) = %s(1+k)e^{\\tfrac{-\\left(%s + \\tfrac{ak}{1+k}\\right)}{%s}}$.\\\\ \n'
        'Để tránh ngộ độc, nồng độ thuốc không được vượt quá $%s\\text{ mg/L}$ tại bất kỳ thời điểm nào, suy ra: '
        '$\\max f(t) = f\\left(%s + \\dfrac{ak}{1+k}\\right) = %s(1+k)e^{\\tfrac{-\\left(%s + \\tfrac{ak}{1+k}\\right)}{%s}} \\le %s \\Leftrightarrow %s(1+k)e^{\\tfrac{-\\left(%s + \\tfrac{ak}{1+k}\\right)}{%s}} \\le 1$.\\\\ \n'
        'Lấy lôgarit cơ số $e$ hai vế bất phương trình trên tương đương với $%s + \\ln(1+k) - \\dfrac{ak}{%s(1+k)} - 1 \\le 0$.\\\\ \n'
        'Xét hàm số $g(a) = %s + \\ln(1+k) - \\dfrac{ak}{%s(1+k)} - 1$ ($a > 0$). '
        'Vì $g\'(a) = -\\dfrac{ak}{%s(1+k)^2} < 0,\\; \\forall a > 0$ nên $g(a)$ nghịch biến trên $(0; +\\infty)$.\\\\ \n'
        'Mặt khác $\\lim\\limits_{a \\to 0^+} g(a) = %s - 1 > 0$; $\\lim\\limits_{a \\to +\\infty} g(a) = %s - 1 < 0$.\n'
        '\\begin{center}\\vspace{-11pt}\n'
        '\\begin{tikzpicture}[scale=0.76, transform shape]\n'
        '\\tkzTabInit[espcl=5.0,lgt=1.5]\n'
        '{$a$/0.7,$g\'(a)$/0.7,$g(a)$/2.1}\n'
        '{$0$,$+\\infty$}\n'
        '\\tkzTabLine{,-,}\n'
        '\\tkzTabVar{+/,-/}\n'
        '\\tkzTabVal{1}{2}{0.5}{$a_0$}{$0$}\n'
        '\\end{tikzpicture}\n'
        '\\vspace{-11pt}\\end{center}\n'
        'Giải $g(a) = 0$ ta được $a_0 \\approx %s$. Vậy phải đợi ít nhất khoảng $%s$ giờ.'
    ) % (
        A, T,
        B, T, T, T,
        T, AT,
        T, T, AT, c_max_str, M_lim,
        A, T, A, T, A, T, T, T,
        T, A, T,
        A, T, T, T, T,
        T,
        T, T, T, AT, T, T,
        M_lim,
        T, AT, T, T, M_lim, K_coeff_str, T, T,
        lnK_str, T,
        lnK_str, T,
        T2,
        ln2K_str, lnK_str,
        ans_s,
        ans_s
    )

    dapan = ' \\shortans[0]{$%s$} ' % ans_s
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
