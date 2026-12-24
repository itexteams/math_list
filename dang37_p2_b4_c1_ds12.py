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


def bt_dang37_p2_b4_c1_ds12(self):
    def fmt_line_eq(m_slope, q_int):
        if m_slope == 1:
            mx = 'x'
        elif m_slope == -1:
            mx = '-x'
        else:
            mx = '%sx' % m_slope
        if q_int == 0:
            return 'y = %s' % mx
        if q_int > 0:
            return 'y = %s + %s' % (mx, q_int)
        return 'y = %s - %s' % (mx, abs(q_int))

    lead_sign = random.choice([1, -1])
    x1 = randint(-3, 2)
    dx = random.choice([1, 2, 3, 4])
    x2 = x1 + dx

    if lead_sign == 1:
        k_slope = random.choice([-3, -2, -1])
        y1 = randint(-1, 8)
        y2 = y1 + k_slope * dx
        tab_signs = ',+,0,-,0,+,'
        tab_vars = '-/$-\\infty$,+/$%s$,-/$%s$,+/$+\\infty$' % (y1, y2)
        true_mono_word = 'nghịch biến'
        false_mono_word = 'đồng biến'
        y_cd, y_ct = y1, y2
    else:
        k_slope = random.choice([1, 2, 3])
        y1 = randint(-8, 1)
        y2 = y1 + k_slope * dx
        tab_signs = ',-,0,+,0,-,'
        tab_vars = '+/$+\\infty$,-/$%s$,+/$%s$,-/$-\\infty$' % (y1, y2)
        true_mono_word = 'đồng biến'
        false_mono_word = 'nghịch biến'
        y_cd, y_ct = y2, y1

    q_intercept = y1 - k_slope * x1
    line_tex = fmt_line_eq(k_slope, q_intercept)

    num_true = random.choice([1, 2, 2, 3])
    flags = [True] * num_true + [False] * (4 - num_true)
    random.shuffle(flags)
    flag_a, flag_b, flag_c, flag_d = flags

    # a) Tính đơn điệu trên (x1; x2)
    mono_stmt = true_mono_word if flag_a else false_mono_word
    da_a = ('\\True ' if flag_a else '') + 'Hàm số đã cho %s trên khoảng $(%s; %s)$' % (mono_stmt, x1, x2)

    # b) Giá trị cực đại / cực tiểu
    ask_ext = random.choice(['CT', 'CĐ'])
    if ask_ext == 'CT':
        ext_word = 'cực tiểu'
        ext_true = y_ct
    else:
        ext_word = 'cực đại'
        ext_true = y_cd

    if flag_b:
        ext_stmt = ext_true
    else:
        ext_wrong_pool = [v for v in (ext_true + 2, ext_true - 2, x1, x2, y_cd if ask_ext == 'CT' else y_ct) if v != ext_true]
        ext_stmt = random.choice(ext_wrong_pool)
    da_b = ('\\True ' if flag_b else '') + 'Giá trị %s của hàm số đã cho bằng $%s$' % (ext_word, ext_stmt)

    # c) GTLN / GTNN trên đoạn [x1; x2]
    ask_mm = random.choice(['max', 'min'])
    if ask_mm == 'max':
        mm_word = 'lớn nhất'
        mm_true = y_cd
        mm_tex = '\\max'
    else:
        mm_word = 'nhỏ nhất'
        mm_true = y_ct
        mm_tex = '\\min'

    if flag_c:
        mm_stmt = mm_true
    else:
        mm_wrong_pool = [v for v in (mm_true - 1, mm_true + 1, mm_true - 2, mm_true + 2) if v != mm_true]
        mm_stmt = random.choice(mm_wrong_pool)
    da_c = ('\\True ' if flag_c else '') + 'Giá trị %s của hàm số $y = f(x)$ trên đoạn $[%s; %s]$ bằng $%s$' % (mm_word, x1, x2, mm_stmt)

    # d) Điểm M thuộc đường thẳng đi qua hai điểm cực trị
    xM = random.choice([x2 + 1, x2 + 2, x1 - 1])
    yM_true = k_slope * xM + q_intercept
    if flag_d:
        yM_stmt = yM_true
    else:
        yM_stmt = yM_true + random.choice([-3, -2, 2, 3])
    da_d = ('\\True ' if flag_d else '') + 'Điểm $M(%s; %s)$ thuộc đường thẳng đi qua hai điểm cực trị của đồ thị hàm số $y = f(x)$' % (xM, yM_stmt)

    noidungcauhoi = (
        'Cho hàm số bậc ba $y = f(x)$ có bảng biến thiên như sau:\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[espcl=2.5,lgt=1.5]\n'
        '{$x$/0.7,$y\'$/0.7,$y$/2.1}\n'
        '{$-\\infty$,$%s$,$%s$,$+\\infty$}\n'
        '\\tkzTabLine{%s}\n'
        '\\tkzTabVar{%s}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (x1, x2, tab_signs, tab_vars)

    loigiai = (
        '\\textbf{a) %s.} Từ bảng biến thiên, trên khoảng $(%s; %s)$ ta có $y\' %s 0$ nên hàm số đã cho %s trên khoảng $(%s; %s)$.\\\\ \n'
        '\\textbf{b) %s.} Từ bảng biến thiên suy ra giá trị %s của hàm số bằng $%s$.\\\\ \n'
        '\\textbf{c) %s.} Trên đoạn $[%s; %s]$, hàm số đơn điệu một chiều nên $\\mathop{%s}\\limits_{[%s; %s]} f(x) = %s$.\\\\ \n'
        '\\textbf{d) %s.} Hai điểm cực trị của đồ thị hàm số là $A(%s; %s)$ và $B(%s; %s)$.\\\\ \n'
        'Phương trình đường thẳng $AB$ đi qua hai điểm cực trị là $%s$.\\\\ \n'
        'Thay $x = %s$ vào phương trình đường thẳng $AB$ ta được $y = %s$. %s'
    ) % (
        'Đúng' if flag_a else 'Sai', x1, x2, '<' if lead_sign == 1 else '>', true_mono_word, x1, x2,
        'Đúng' if flag_b else 'Sai', ext_word, ext_true,
        'Đúng' if flag_c else 'Sai', x1, x2, mm_tex, x1, x2, mm_true,
        'Đúng' if flag_d else 'Sai', x1, y1, x2, y2,
        line_tex,
        xM, yM_true, 'Do đó $M(%s; %s) \\in AB$.' % (xM, yM_stmt) if flag_d else 'Do đó $M(%s; %s) \\notin AB$.' % (xM, yM_stmt)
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
