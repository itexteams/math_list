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


def bt_dang8_p3_b1_c2_ds12(self):
    def fmt_dec(val):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = '{:f}'.format(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Random mốc đầu, độ rộng nhóm và bảng tần số 5 nhóm
    while True:
        a0 = random.choice([5, 10, 10, 15, 20])
        h = random.choice([4, 5, 5, 6, 8])
        n_total = random.choice([40, 44, 48, 50, 50, 52, 60])

        f0 = randint(3, 10)
        f1 = randint(8, 18)
        f2 = randint(10, 22)
        f3 = randint(6, 16)
        f4 = n_total - (f0 + f1 + f2 + f3)
        if f4 < 2 or f4 > 12:
            continue

        freqs = [f0, f1, f2, f3, f4]
        cfs = []
        running = 0
        for f in freqs:
            running += f
            cfs.append(running)

        pos1 = Rational(n_total, 4)
        pos3 = Rational(3 * n_total, 4)

        idx1 = None
        idx3 = None
        for idx in range(5):
            prev_cf = cfs[idx - 1] if idx > 0 else 0
            if prev_cf + 2 <= pos1 <= cfs[idx] - 2:
                idx1 = idx
            if prev_cf + 2 <= pos3 <= cfs[idx] - 2:
                idx3 = idx

        if idx1 is None or idx3 is None or idx1 == idx3:
            continue

        c1 = cfs[idx1 - 1] if idx1 > 0 else 0
        c3 = cfs[idx3 - 1] if idx3 > 0 else 0
        u1 = a0 + idx1 * h
        u3 = a0 + idx3 * h

        q1_rat = Rational(u1) + Rational(pos1 - c1, freqs[idx1]) * h
        q3_rat = Rational(u3) + Rational(pos3 - c3, freqs[idx3]) * h
        delta_rat = q3_rat - q1_rat

        delta_dec = Decimal(delta_rat.p) / Decimal(delta_rat.q)
        scaled = delta_dec * Decimal('100')
        scaled_round = scaled.quantize(Decimal('1'), rounding=ROUND_HALF_UP)

        # Tránh sát ranh giới ,5 và chữ số hàng phần trăm bằng 0
        if abs(scaled - scaled_round) < Decimal('0.45') and int(scaled_round) % 10 != 0:
            break

    kq_dec = delta_dec.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    kq_str = str(kq_dec).replace('.', ',')

    pos1_str = fmt_dec(Decimal(pos1.p) / Decimal(pos1.q))
    pos3_str = fmt_dec(Decimal(pos3.p) / Decimal(pos3.q))
    q1_approx_str = str((Decimal(q1_rat.p) / Decimal(q1_rat.q)).quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP)).replace('.', ',')
    q3_approx_str = str((Decimal(q3_rat.p) / Decimal(q3_rat.q)).quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP)).replace('.', ',')

    # Bảng số liệu ghép nhóm
    row_nhom = ' & '.join('$[%s;%s)$' % (str(a0 + i * h), str(a0 + (i + 1) * h)) for i in range(5))
    row_tanso = ' & '.join('$%s$' % str(f) for f in freqs)
    bang_so_lieu = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\n'
        '\\textbf{Thời gian (phút)} & %s \\\\\n'
        '\\hline\n'
        '\\textbf{Số học sinh} & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
        % (row_nhom, row_tanso)
    )

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Thống kê thời gian di chuyển từ nhà đến trường (phút) của $%s$ học sinh được cho bởi bảng số liệu ghép nhóm:\n'
        '%s\n'
        'Tính khoảng tứ phân vị $\\Delta_Q$ của mẫu số liệu ghép nhóm trên (làm tròn kết quả đến hàng phần trăm).\n'
        % (str(n_total), bang_so_lieu)
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % kq_str

    # Nội dung lời giải chi tiết
    if n_total % 4 == 0:
        k1_a, k1_b = n_total // 4, n_total // 4 + 1
        k3_a, k3_b = 3 * n_total // 4, 3 * n_total // 4 + 1
        q1_where = 'Do $%s < %s < %s \\le %s$ nên trung vị của nửa dưới (trung bình cộng của $x_{%s}$ và $x_{%s}$) thuộc nhóm $[%s;%s)$' % (
            str(c1), str(k1_a), str(k1_b), str(cfs[idx1]), str(k1_a), str(k1_b), str(u1), str(u1 + h)
        )
        q3_where = 'Do $%s < %s < %s \\le %s$ nên trung vị của nửa trên (trung bình cộng của $x_{%s}$ và $x_{%s}$) thuộc nhóm $[%s;%s)$' % (
            str(c3), str(k3_a), str(k3_b), str(cfs[idx3]), str(k3_a), str(k3_b), str(u3), str(u3 + h)
        )
    else:
        k1_ord = (n_total + 2) // 4
        k3_ord = (3 * n_total + 2) // 4
        q1_where = 'Do $%s < %s \\le %s$ nên tứ phân vị thứ nhất $x_{%s}$ thuộc nhóm $[%s;%s)$' % (
            str(c1), str(k1_ord), str(cfs[idx1]), str(k1_ord), str(u1), str(u1 + h)
        )
        q3_where = 'Do $%s < %s \\le %s$ nên tứ phân vị thứ ba $x_{%s}$ thuộc nhóm $[%s;%s)$' % (
            str(c3), str(k3_ord), str(cfs[idx3]), str(k3_ord), str(u3), str(u3 + h)
        )

    q1_end = '' if q1_rat.q == 1 else (' \\approx %s' % q1_approx_str)
    q3_end = '' if q3_rat.q == 1 else (' \\approx %s' % q3_approx_str)

    loigiai = (
        'Cỡ mẫu là $n = %s$. Giả sử $x_1 \\le x_2 \\le \\dots \\le x_{%s}$ là mẫu số liệu gốc được sắp xếp theo thứ tự không giảm.\\\\\n'
        'Ta có $\\dfrac{n}{4} = \\dfrac{%s}{4} = %s$. %s.\\\\\n'
        'Khi đó $u_1 = %s$, $n_1 = %s$, $C_1 = %s$, độ dài nhóm $h = %s$, suy ra:\\\\\n'
        '$Q_1 = %s + \\dfrac{%s - %s}{%s} \\cdot %s = %s%s$.\\\\\n'
        'Ta có $\\dfrac{3n}{4} = \\dfrac{3 \\cdot %s}{4} = %s$. %s.\\\\\n'
        'Khi đó $u_3 = %s$, $n_3 = %s$, $C_3 = %s$, độ dài nhóm $h = %s$, suy ra:\\\\\n'
        '$Q_3 = %s + \\dfrac{%s - %s}{%s} \\cdot %s = %s%s$.\\\\\n'
        'Vậy khoảng tứ phân vị của mẫu số liệu ghép nhóm trên là:\\\\\n'
        '$\\Delta_Q = Q_3 - Q_1 = %s - %s = %s \\approx %s$.'
        % (
            str(n_total), str(n_total),
            str(n_total), pos1_str, q1_where,
            str(u1), str(freqs[idx1]), str(c1), str(h),
            str(u1), pos1_str, str(c1), str(freqs[idx1]), str(h), latex(q1_rat), q1_end,
            str(n_total), pos3_str, q3_where,
            str(u3), str(freqs[idx3]), str(c3), str(h),
            str(u3), pos3_str, str(c3), str(freqs[idx3]), str(h), latex(q3_rat), q3_end,
            latex(q3_rat), latex(q1_rat), latex(delta_rat), kq_str,
        )
    )

    # Xuất câu trắc nghiệm
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
