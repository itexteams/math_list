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


def bt_dang24_p1_b2_c2_ds12(self):
    def _fmt_frac(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    def _fmt_paren_frac_sq(fr):
        if fr.denominator == 1:
            return '%s^2' % fr.numerator
        return '\\left(\\dfrac{%s}{%s}\\right)^2' % (fr.numerator, fr.denominator)

    def _round2_str(dec_val):
        q = dec_val.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        return str(q).replace('.', ',')

    def _near_tie_100(dec_val):
        rem = (dec_val * 100) % 1
        return Decimal('0.47') <= rem <= Decimal('0.53')

    ky_kiem_tra = random.choice(['giữa kì 1', 'cuối kì 1', 'giữa kì 2', 'cuối kì 2'])
    lop = random.choice(['12A', '12A1', '12A2', '12B', '12B1', '12C'])
    mids_frac = [Fraction(5, 4), Fraction(15, 4), Fraction(25, 4), Fraction(35, 4)]

    while True:
        f0 = randint(2, 8)
        f1 = randint(4, 12)
        f2 = randint(12, 22)
        f3 = randint(8, 18)
        n_hs = f0 + f1 + f2 + f3
        if not (32 <= n_hs <= 48):
            continue

        freqs = [f0, f1, f2, f3]
        xbar = sum(f * m for f, m in zip(freqs, mids_frac)) / n_hs
        x2bar = sum(f * (m ** 2) for f, m in zip(freqs, mids_frac)) / n_hs
        var_frac = x2bar - xbar ** 2
        if var_frac <= 0:
            continue

        var_n1_frac = var_frac * Fraction(n_hs, n_hs - 1)

        var_exact = Decimal(str(sp.N(sp.Rational(var_frac.numerator, var_frac.denominator), 30)))
        var_n1_exact = Decimal(str(sp.N(sp.Rational(var_n1_frac.numerator, var_n1_frac.denominator), 30)))
        std_exact = Decimal(str(sp.N(sp.sqrt(sp.Rational(var_frac.numerator, var_frac.denominator)), 30)))
        std_n1_exact = Decimal(str(sp.N(sp.sqrt(sp.Rational(var_n1_frac.numerator, var_n1_frac.denominator)), 30)))

        if any(_near_tie_100(d) for d in (var_exact, var_n1_exact, std_exact, std_n1_exact)):
            continue

        s_str = _round2_str(std_exact)
        var_str = _round2_str(var_exact)
        var_n1_str = _round2_str(var_n1_exact)
        s_n1_str = _round2_str(std_n1_exact)

        if len({s_str, var_str, var_n1_str, s_n1_str}) == 4:
            break

    da_d = '\\True $%s$' % s_str
    da_s1 = '$%s$' % var_str
    da_s2 = '$%s$' % var_n1_str
    da_s3 = '$%s$' % s_n1_str

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    noidungcauhoi = (
        'Thống kê điểm kiểm tra %s của học sinh lớp %s, được bảng số liệu ghép nhóm như sau:\n'
        '\\begin{center}\n'
        '\\renewcommand{\\arraystretch}{1.35}\n'
        '\\setlength{\\tabcolsep}{10pt}\n'
        '\\begin{tabular}{|c|c|c|c|c|}\n'
        '\\hline\n'
        '\\textbf{Điểm} & $[0,0; 2,5)$ & $[2,5; 5,0)$ & $[5,0; 7,5)$ & $[7,5; 10]$ \\\\\n'
        '\\hline\n'
        'Số học sinh & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Độ lệch chuẩn của mẫu số liệu đã cho bằng bao nhiêu (\\textit{làm tròn kết quả đến hàng phần trăm})?\n'
    ) % (ky_kiem_tra, lop, f0, f1, f2, f3)

    xbar_tex = _fmt_frac(xbar)
    x2bar_tex = _fmt_frac(x2bar)
    var_tex = _fmt_frac(var_frac)

    loigiai = (
        'Tổng số học sinh là $n = %s + %s + %s + %s = %s$.\\\\\n'
        'Giá trị đại diện của bốn nhóm lần lượt là: $1,25$; $3,75$; $6,25$; $8,75$.\\\\\n'
        'Số trung bình cộng của mẫu số liệu ghép nhóm là:\\\\\n'
        '$\\overline{x} = \\dfrac{%s \\cdot 1,25 + %s \\cdot 3,75 + %s \\cdot 6,25 + %s \\cdot 8,75}{%s} = %s$.\\\\\n'
        'Trung bình cộng của bình phương các giá trị đại diện là:\\\\\n'
        '$\\overline{x^2} = \\dfrac{%s \\cdot 1,25^2 + %s \\cdot 3,75^2 + %s \\cdot 6,25^2 + %s \\cdot 8,75^2}{%s} = %s$.\\\\\n'
        'Phương sai của mẫu số liệu ghép nhóm là:\\\\\n'
        '$s^2 = \\overline{x^2} - (\\overline{x})^2 = %s - %s = %s \\approx %s$.\\\\\n'
        'Độ lệch chuẩn của mẫu số liệu ghép nhóm là:\\\\\n'
        '$s = \\sqrt{s^2} = \\sqrt{%s} \\approx %s$.'
    ) % (
        f0, f1, f2, f3, n_hs,
        f0, f1, f2, f3, n_hs, xbar_tex,
        f0, f1, f2, f3, n_hs, x2bar_tex,
        x2bar_tex, _fmt_paren_frac_sq(xbar), var_tex, var_str,
        var_tex, s_str,
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\choice \n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '{' + str(list_1[0]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content
