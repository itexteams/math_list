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


def bt_dang9_p3_b1_c2_ds12(self):
    def _fmt_frac(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    def _fmt_dec_clean(dec_val):
        s = str(dec_val.normalize())
        if 'E' in s or 'e' in s:
            s = '{:f}'.format(dec_val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    doi_tuong = random.choice([
        'một bộ phim mới công chiếu',
        'một chương trình nghệ thuật mới ra mắt',
        'một vở kịch mới công diễn',
        'một triển lãm sáng tạo mới khai mạc',
    ])

    h = 20
    bounds = [0, 20, 40, 60, 80, 100]

    while True:
        f0 = randint(3, 10)
        f1 = randint(8, 16)
        f2 = randint(14, 24)
        f3 = randint(10, 20)
        f4 = randint(4, 12)
        freqs = [f0, f1, f2, f3, f4]
        n_total = sum(freqs)
        if not (45 <= n_total <= 75):
            continue

        cfs = []
        run_sum = 0
        for f in freqs:
            run_sum += f
            cfs.append(run_sum)

        pos1 = Fraction(n_total, 4)
        pos3 = Fraction(3 * n_total, 4)

        idx1 = None
        idx3 = None
        for idx in range(5):
            prev_cf = cfs[idx - 1] if idx > 0 else 0
            if prev_cf + 2 <= pos1 <= cfs[idx] - 2:
                idx1 = idx
            if prev_cf + 2 <= pos3 <= cfs[idx] - 2:
                idx3 = idx

        if idx1 is None or idx3 is None or idx1 >= idx3:
            continue

        c1 = cfs[idx1 - 1] if idx1 > 0 else 0
        c3 = cfs[idx3 - 1] if idx3 > 0 else 0
        u1 = bounds[idx1]
        u3 = bounds[idx3]

        q1 = Fraction(u1) + Fraction(pos1 - c1, freqs[idx1]) * h
        q3 = Fraction(u3) + Fraction(pos3 - c3, freqs[idx3]) * h
        delta_q = q3 - q1

        delta_dec = Decimal(delta_q.numerator) / Decimal(delta_q.denominator)
        frac_tenth = (delta_dec * 10) % 1
        if Decimal('0.46') <= frac_tenth <= Decimal('0.54'):
            continue

        ans_dec = delta_dec.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        ans_str = str(ans_dec).replace('.', ',')
        if not ans_str.endswith(',0') and len(ans_str) <= 4:
            break

    pos1_dec = Decimal(pos1.numerator) / Decimal(pos1.denominator)
    pos3_dec = Decimal(pos3.numerator) / Decimal(pos3.denominator)
    pos1_str = _fmt_dec_clean(pos1_dec)
    pos3_str = _fmt_dec_clean(pos3_dec)

    bang_so_lieu = (
        '\\begin{center}\n'
        '\\renewcommand{\\arraystretch}{1.4}\n'
        '\\setlength{\\tabcolsep}{6pt}\n'
        '\\begin{tabular}{|c|c|c|c|c|c|}\n'
        '\\hline\n'
        '\\textbf{Điểm đánh giá} & \\makebox[1.65cm][c]{$[0; 20)$} & \\makebox[1.65cm][c]{$[20; 40)$} & '
        '\\makebox[1.65cm][c]{$[40; 60)$} & \\makebox[1.65cm][c]{$[60; 80)$} & \\makebox[1.65cm][c]{$[80; 100)$} \\\\\n'
        '\\hline\n'
        'Số khán giả & \\makebox[1.65cm][c]{$%s$} & \\makebox[1.65cm][c]{$%s$} & '
        '\\makebox[1.65cm][c]{$%s$} & \\makebox[1.65cm][c]{$%s$} & \\makebox[1.65cm][c]{$%s$} \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (f0, f1, f2, f3, f4)

    noidungcauhoi = (
        'Người ta tiến hành khảo sát ý kiến của khán giả về %s. '
        'Người được khảo sát đánh giá bằng cách cho điểm theo một số tiêu chí nêu trong phiếu điều tra '
        'và sau đó lấy tổng số điểm (thang điểm $100$). Bảng thống kê ghép nhóm dưới đây trình bày kết quả '
        'khảo sát một nhóm khán giả:\n%s\n'
        'Khoảng tứ phân vị về điểm đánh giá của nhóm khán giả được khảo sát bằng bao nhiêu '
        '(\\textit{làm tròn kết quả đến hàng phần mười})?'
    ) % (doi_tuong, bang_so_lieu)

    q1_tex = _fmt_frac(q1)
    q3_tex = _fmt_frac(q3)
    delta_tex = _fmt_frac(delta_q)

    loigiai = (
        'Cỡ mẫu là $n = %s + %s + %s + %s + %s = %s$.\\\\\n'
        'Các tần số tích lũy lần lượt là $%s$; $%s$; $%s$; $%s$; $%s$.\\\\\n'
        'Ta có $\\dfrac{n}{4} = \\dfrac{%s}{4} = %s$. Vì $%s < %s < %s$ nên nhóm chứa tứ phân vị thứ nhất $Q_1$ là $[%s; %s)$.\\\\\n'
        'Do đó: $Q_1 = %s + \\dfrac{%s - %s}{%s} \\cdot %s = %s$.\\\\\n'
        'Ta có $\\dfrac{3n}{4} = \\dfrac{3 \\cdot %s}{4} = %s$. Vì $%s < %s < %s$ nên nhóm chứa tứ phân vị thứ ba $Q_3$ là $[%s; %s)$.\\\\\n'
        'Do đó: $Q_3 = %s + \\dfrac{%s - %s}{%s} \\cdot %s = %s$.\\\\\n'
        'Vậy khoảng tứ phân vị của mẫu số liệu ghép nhóm trên là:\\\\\n'
        '$\\Delta_Q = Q_3 - Q_1 = %s - %s = %s \\approx %s$.'
    ) % (
        f0, f1, f2, f3, f4, n_total,
        cfs[0], cfs[1], cfs[2], cfs[3], cfs[4],
        n_total, pos1_str, c1, pos1_str, cfs[idx1], u1, u1 + h,
        u1, pos1_str, c1, freqs[idx1], h, q1_tex,
        n_total, pos3_str, c3, pos3_str, cfs[idx3], u3, u3 + h,
        u3, pos3_str, c3, freqs[idx3], h, q3_tex,
        q3_tex, q1_tex, delta_tex, ans_str,
    )

    dapan = ' \\shortans[0]{$%s$} ' % (ans_str)
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content
