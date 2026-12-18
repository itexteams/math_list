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


def bt_dang11_p2_b2_c2_ds12(self):
    def fmt_dec(val):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = '{:f}'.format(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Random mốc đầu và tần số của 6 nhóm có độ rộng h = 2, tổng n = 50
    n_total = 50
    h = 2
    a0 = random.choice([494, 496, 498])
    while True:
        f0 = randint(1, 4)
        f1 = randint(3, 7)
        f2 = randint(13, 19)
        f3 = randint(12, 18)
        f4 = randint(6, 10)
        f5 = n_total - (f0 + f1 + f2 + f3 + f4)
        if 2 <= f5 <= 6:
            break

    freqs = [f0, f1, f2, f3, f4, f5]
    mids = [a0 + 1 + 2 * i for i in range(6)]
    sum_fc = sum(freqs[i] * mids[i] for i in range(6))

    mean_dec = Decimal(sum_fc) / Decimal(n_total)
    mean_rat = Rational(sum_fc, n_total)
    var_rat = Rational(sum(freqs[i] * (mids[i] ** 2) for i in range(6)), n_total) - mean_rat ** 2
    var_dec = Decimal(var_rat.p) / Decimal(var_rat.q)

    # Ngưỡng so sánh phương sai đẹp có 1 chữ số thập phân lớn hơn var_dec một chút (như 5,5 > 5,4224)
    k_thresh = (Decimal(int(var_dec * 10) + 1)) / Decimal('10')

    m_thresh = a0 + 4
    count_less = f0 + f1
    count_less_wrong = count_less + random.choice([-1, 1, 2])
    if count_less_wrong <= 0 or count_less_wrong == count_less:
        count_less_wrong = count_less + 1

    left_b = a0 + 4
    right_b = a0 + 6
    mid_b = mids[2]

    mean_wrong_dec = mean_dec + random.choice([Decimal('0.2'), Decimal('-0.2'), Decimal('0.5')])

    mean_str = fmt_dec(mean_dec)
    mean_wrong_str = fmt_dec(mean_wrong_dec)
    var_str = fmt_dec(var_dec)
    k_thresh_str = fmt_dec(k_thresh)

    # Bảng số liệu ghép nhóm
    row_nhom = ' & '.join('$[%s;%s)$' % (str(a0 + 2 * i), str(a0 + 2 * (i + 1))) for i in range(6))
    row_tanso = ' & '.join('$%s$' % str(f) for f in freqs)
    bang_so_lieu = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|}\n'
        '\\hline\n'
        'Khối lượng (gam) & %s \\\\\n'
        '\\hline\n'
        'Số gói & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
        % (row_nhom, row_tanso)
    )

    noidungcauhoi = (
        'Kiểm tra khối lượng $%s$ gói cà phê của một dây chuyền đóng gói, người ta thu được mẫu số liệu ghép nhóm như sau:\n'
        '%s'
        % (str(n_total), bang_so_lieu)
    )

    # Ý a: Số gói có khối lượng nhỏ hơn m_thresh
    a_da_d = '\\True Số gói cà phê có khối lượng nhỏ hơn $%s$ gam là $%s$ gói' % (str(m_thresh), str(count_less))
    a_da_s = 'Số gói cà phê có khối lượng nhỏ hơn $%s$ gam là $%s$ gói' % (str(m_thresh), str(count_less_wrong))
    list_a = [a_da_d, a_da_s]
    lg_a_base = (
        'Số gói cà phê có khối lượng nhỏ hơn $%s$ gam gồm hai nhóm $[%s;%s)$ và $[%s;%s)$, tổng số gói là $%s + %s = %s$ gói.'
        % (str(m_thresh), str(a0), str(a0 + 2), str(a0 + 2), str(a0 + 4), str(f0), str(f1), str(count_less))
    )
    lg_a_d = lg_a_base + ' Mệnh đề đúng.'
    lg_a_s = lg_a_base + ' Do đó không phải $%s$ gói. Mệnh đề sai.' % str(count_less_wrong)
    list_lg_a = [lg_a_d, lg_a_s]

    # Ý b: Giá trị đại diện của nhóm [left_b; right_b)
    b_da_d = '\\True Giá trị đại diện của nhóm $[%s;%s)$ là $%s$' % (str(left_b), str(right_b), str(mid_b))
    b_da_s = 'Giá trị đại diện của nhóm $[%s;%s)$ là $%s$' % (str(left_b), str(right_b), str(left_b))
    list_b = [b_da_d, b_da_s]
    lg_b_base = (
        'Giá trị đại diện của nhóm $[%s;%s)$ là $\\dfrac{%s+%s}{2} = %s$.'
        % (str(left_b), str(right_b), str(left_b), str(right_b), str(mid_b))
    )
    lg_b_d = lg_b_base + ' Mệnh đề đúng.'
    lg_b_s = lg_b_base + ' Do đó không phải $%s$. Mệnh đề sai.' % str(left_b)
    list_lg_b = [lg_b_d, lg_b_s]

    # Ý c: Khối lượng trung bình
    c_da_d = '\\True Trong mẫu số liệu ghép nhóm trên, khối lượng trung bình của các gói cà phê là $%s$ gam' % mean_str
    c_da_s = 'Trong mẫu số liệu ghép nhóm trên, khối lượng trung bình của các gói cà phê là $%s$ gam' % mean_wrong_str
    list_c = [c_da_d, c_da_s]
    sum_expr = ' + '.join('%s \\cdot %s' % (str(freqs[i]), str(mids[i])) for i in range(6))
    lg_c_base = (
        'Các giá trị đại diện của $6$ nhóm lần lượt là %s.\\\\\n'
        'Khối lượng trung bình của mẫu số liệu ghép nhóm là:\\\\\n'
        '$\\overline{x} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s$ (gam).'
        % ('; '.join('$%s$' % str(m) for m in mids), sum_expr, str(n_total), str(sum_fc), str(n_total), mean_str)
    )
    lg_c_d = lg_c_base + ' Mệnh đề đúng.'
    lg_c_s = lg_c_base + ' Do đó không phải $%s$ gam. Mệnh đề sai.' % mean_wrong_str
    list_lg_c = [lg_c_d, lg_c_s]

    # Ý d: Phương sai của mẫu số liệu ghép nhóm
    d_da_d = '\\True Phương sai của mẫu số liệu ghép nhóm trên nhỏ hơn $%s$' % k_thresh_str
    d_da_s = 'Phương sai của mẫu số liệu ghép nhóm trên lớn hơn $%s$' % k_thresh_str
    list_d = [d_da_d, d_da_s]
    sq_expr = ' + '.join('%s \\cdot %s^2' % (str(freqs[i]), str(mids[i])) for i in range(6))
    lg_d_base = (
        'Phương sai của mẫu số liệu ghép nhóm là:\\\\\n'
        '$s^2 = \\dfrac{%s}{%s} - (%s)^2 = %s$.\\\\\n'
        'Vì $%s < %s$ nên phương sai của mẫu số liệu ghép nhóm nhỏ hơn $%s$.'
        % (sq_expr, str(n_total), mean_str, var_str, var_str, k_thresh_str, k_thresh_str)
    )
    lg_d_d = lg_d_base + ' Mệnh đề đúng.'
    lg_d_s = lg_d_base + ' Mệnh đề sai.'
    list_lg_d = [lg_d_d, lg_d_s]

    # Chọn tổ hợp sao cho có từ 1 đến 3 mệnh đề đúng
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
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
