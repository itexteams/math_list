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


def bt_dang21_p1_b2_c2_ds12(self):
    def fmt_dec(val):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = '{:f}'.format(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Random bảng 4 nhóm số giờ tự học mỗi tuần sao cho các giá trị đại diện nguyên và kết quả làm tròn rõ ràng
    while True:
        a0 = random.choice([0, 0, 2, 4])
        h = random.choice([4, 4, 6])
        n_total = random.choice([40, 40, 45, 50])

        f0 = randint(4, 10)
        f1 = randint(8, 16)
        f2 = randint(8, 16)
        f3 = n_total - (f0 + f1 + f2)
        if f3 < 4 or f3 > 14:
            continue

        freqs = [f0, f1, f2, f3]
        mids = [a0 + i * h + h // 2 for i in range(4)]

        sum_fc = sum(freqs[i] * mids[i] for i in range(4))
        mean_rat = Rational(sum_fc, n_total)
        var_rat = Rational(sum(freqs[i] * (mids[i] ** 2) for i in range(4)), n_total) - mean_rat ** 2
        if var_rat <= 0:
            continue

        mean_dec = Decimal(mean_rat.p) / Decimal(mean_rat.q)
        var_dec = Decimal(var_rat.p) / Decimal(var_rat.q)
        std_dec = var_dec.sqrt()

        scaled_std = std_dec * Decimal('10')
        scaled_round = scaled_std.quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        if abs(scaled_std - scaled_round) >= Decimal('0.45'):
            continue

        kq_dec = std_dec.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        mean_1dec = mean_dec.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        var_1dec = var_dec.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

        if abs(kq_dec - mean_1dec) >= Decimal('0.3') and abs(kq_dec - var_1dec) >= Decimal('0.3') and abs(mean_1dec - var_1dec) >= Decimal('0.3'):
            break

    kq_str = fmt_dec(kq_dec)
    mean_str = fmt_dec(mean_dec.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
    var_str = fmt_dec(var_dec.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
    std_2dec_str = fmt_dec(std_dec.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

    # Tạo 3 phương án nhiễu phân biệt (số trung bình, phương sai, và độ lệch lân cận)
    candidates = [
        mean_1dec,
        var_1dec,
        kq_dec + Decimal('2.3'),
        kq_dec + Decimal('1.5'),
        kq_dec - Decimal('1.2'),
    ]
    distractors = []
    for cand in candidates:
        if cand > 0 and fmt_dec(cand) != kq_str and fmt_dec(cand) not in distractors:
            distractors.append(fmt_dec(cand))
    step = Decimal('0.5')
    while len(distractors) < 3:
        cand = kq_dec + step
        if fmt_dec(cand) != kq_str and fmt_dec(cand) not in distractors:
            distractors.append(fmt_dec(cand))
        step += Decimal('0.5')

    da_d = '\\True $%s$' % kq_str
    da_s1 = '$%s$' % distractors[0]
    da_s2 = '$%s$' % distractors[1]
    da_s3 = '$%s$' % distractors[2]

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    # Bảng số liệu ghép nhóm
    row_nhom = ' & '.join('$[%s;%s)$' % (str(a0 + i * h), str(a0 + (i + 1) * h)) for i in range(4))
    row_tanso = ' & '.join('$%s$' % str(f) for f in freqs)
    bang_so_lieu = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        '\\textbf{Số giờ} & %s \\\\\n'
        '\\hline\n'
        '\\textbf{Tần số} & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
        % (row_nhom, row_tanso)
    )

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Ghi lại số giờ tự học mỗi tuần của $%s$ học sinh, kết quả được cho trong bảng sau:\n'
        '%s\n'
        'Độ lệch chuẩn (đơn vị: giờ) của mẫu số liệu trên là giá trị nào sau đây (kết quả làm tròn đến hàng phần chục)?\n'
        % (str(n_total), bang_so_lieu)
    )

    # Nội dung lời giải chi tiết
    mean_expr = ' + '.join('%s \\cdot %s' % (str(freqs[i]), str(mids[i])) for i in range(4))
    sq_expr = ' + '.join('%s \\cdot %s^2' % (str(freqs[i]), str(mids[i])) for i in range(4))
    mids_list_tex = '; '.join('$%s$' % str(m) for m in mids)

    mean_exact_tex = latex(mean_rat) if mean_rat.q != 1 else str(mean_rat)
    mean_disp = mean_str if mean_rat.q == 1 or Decimal(sum_fc * 100) % n_total == 0 else ('%s \\approx %s' % (mean_exact_tex, mean_str))
    mean_sq_in_var = fmt_dec(mean_dec) if (Decimal(sum_fc * 100) % n_total == 0) else mean_str

    loigiai = (
        'Giá trị đại diện của $4$ nhóm lần lượt là %s.\\\\\n'
        'Số trung bình cộng của mẫu số liệu ghép nhóm là:\\\\\n'
        '$\\overline{x} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s$.\\\\\n'
        'Phương sai của mẫu số liệu ghép nhóm là:\\\\\n'
        '$s^2 = \\dfrac{%s}{%s} - (%s)^2 \\approx %s$.\\\\\n'
        'Độ lệch chuẩn của mẫu số liệu ghép nhóm là:\\\\\n'
        '$s = \\sqrt{s^2} \\approx %s \\approx %s$ (giờ).'
        % (
            mids_list_tex,
            mean_expr, str(n_total), str(sum_fc), str(n_total), mean_disp,
            sq_expr, str(n_total), mean_sq_in_var, var_str,
            std_2dec_str, kq_str,
        )
    )

    # Xuất câu trắc nghiệm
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
