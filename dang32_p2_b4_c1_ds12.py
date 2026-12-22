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


def bt_dang32_p2_b4_c1_ds12(self):
    x_sym = sp.Symbol('x')

    # Random hàm bậc ba có hệ số nguyên và hai điểm cực trị nguyên x1 < x2
    a_val = random.choice([1, -1])
    while True:
        x1 = randint(-3, 2)
        k = random.choice([1, 2])
        if x1 + k != 0:
            break
    x2 = x1 + 2 * k
    d_const = random.choice([i for i in range(-5, 6) if i != 0])

    f_expr = sp.expand(a_val * x_sym**3 - 3 * a_val * (x1 + k) * x_sym**2 + 3 * a_val * x1 * x2 * x_sym + d_const)
    df_expr = sp.expand(sp.diff(f_expr, x_sym))
    wrong_df_expr = sp.expand(3 * a_val * x_sym**2 + 6 * a_val * (x1 + k) * x_sym + 3 * a_val * x1 * x2)

    f_tex = latex(f_expr)
    df_tex = latex(df_expr)
    wrong_df_tex = latex(wrong_df_expr)

    y_x1 = int(f_expr.subs(x_sym, x1))
    y_x2 = int(f_expr.subs(x_sym, x2))

    if a_val == 1:
        x_cd, y_cd = x1, y_x1
        x_ct, y_ct = x2, y_x2
        tab_signs = ',+,0,-,0,+,'
        tab_vars = '-/$-\\infty$,+/$%s$,-/$%s$,+/$+\\infty$' % (str(y_cd), str(y_ct))
        mid_mono_true = 'nghịch biến'
        mid_mono_false = 'đồng biến'
    else:
        x_ct, y_ct = x1, y_x1
        x_cd, y_cd = x2, y_x2
        tab_signs = ',-,0,+,0,-,'
        tab_vars = '+/$+\\infty$,-/$%s$,+/$%s$,-/$-\\infty$' % (str(y_ct), str(y_cd))
        mid_mono_true = 'đồng biến'
        mid_mono_false = 'nghịch biến'

    noidungcauhoi = (
        'Cho hàm số $y = f(x) = %s$ có đồ thị $(C)$. Xét tính đúng/sai của các khẳng định sau:'
        % f_tex
    )

    # Ý a: Đạo hàm của hàm số
    a_da_d = '\\True Đạo hàm của hàm số là $y\' = %s$' % df_tex
    a_da_s = 'Đạo hàm của hàm số là $y\' = %s$' % wrong_df_tex
    list_a = [a_da_d, a_da_s]
    lg_a_d = 'Ta có $y\' = (%s)\' = %s$. Mệnh đề đúng.' % (f_tex, df_tex)
    lg_a_s = 'Ta có $y\' = (%s)\' = %s \\ne %s$. Mệnh đề sai.' % (f_tex, df_tex, wrong_df_tex)
    list_lg_a = [lg_a_d, lg_a_s]

    # Ý b: Tính đơn điệu trên (x1; x2)
    b_da_d = '\\True Hàm số %s trên khoảng $(%s;%s)$' % (mid_mono_true, str(x1), str(x2))
    b_da_s = 'Hàm số %s trên khoảng $(%s;%s)$' % (mid_mono_false, str(x1), str(x2))
    list_b = [b_da_d, b_da_s]
    op_sign = '<' if a_val == 1 else '>'
    lg_b_base = (
        'Xét $y\' = %s = 0 \\Leftrightarrow \\left[\\begin{array}{l} x = %s \\\\ x = %s \\end{array}\\right.$. '
        'Trên khoảng $(%s;%s)$, ta có $y\' %s 0$ nên hàm số %s trên khoảng $(%s;%s)$.'
        % (df_tex, str(x1), str(x2), str(x1), str(x2), op_sign, mid_mono_true, str(x1), str(x2))
    )
    list_lg_b = [lg_b_base + ' Mệnh đề đúng.', lg_b_base + ' Mệnh đề sai.']

    # Ý c: Điểm cực tiểu và điểm cực đại của đồ thị (C)
    c_da_d = '\\True Đồ thị hàm số $(C)$ có điểm cực tiểu là $A(%s;%s)$ và điểm cực đại là $B(%s;%s)$' % (str(x_ct), str(y_ct), str(x_cd), str(y_cd))
    c_da_s = 'Đồ thị hàm số $(C)$ có điểm cực tiểu là $A(%s;%s)$ và điểm cực đại là $B(%s;%s)$' % (str(x_cd), str(y_cd), str(x_ct), str(y_ct))
    list_c = [c_da_d, c_da_s]
    lg_c_base = (
        'Tính giá trị tại hai điểm cực trị: $f(%s) = %s$ và $f(%s) = %s$. '
        'Qua bảng biến thiên, đồ thị hàm số $(C)$ có điểm cực tiểu là $A(%s;%s)$ và điểm cực đại là $B(%s;%s)$.'
        % (str(x_ct), str(y_ct), str(x_cd), str(y_cd), str(x_ct), str(y_ct), str(x_cd), str(y_cd))
    )
    list_lg_c = [lg_c_base + ' Mệnh đề đúng.', lg_c_base + ' Mệnh đề sai.']

    # Ý d: Số nghiệm của phương trình f(x) = m
    d_da_d = '\\True Phương trình $%s = m$ có $3$ nghiệm phân biệt khi và chỉ khi $%s < m < %s$' % (f_tex, str(y_ct), str(y_cd))
    d_false_mode = random.choice(['lt', 'le'])
    if d_false_mode == 'lt':
        d_da_s = 'Phương trình $%s = m$ có $3$ nghiệm phân biệt khi và chỉ khi $m < %s$' % (f_tex, str(y_cd))
        lg_d_s = (
            'Số nghiệm của phương trình $%s = m$ là số giao điểm của đồ thị $(C)$ và đường thẳng $y = m$. '
            'Dựa vào bảng biến thiên, phương trình có $3$ nghiệm phân biệt khi và chỉ khi $%s < m < %s$ (không phải $m < %s$). Mệnh đề sai.'
            % (f_tex, str(y_ct), str(y_cd), str(y_cd))
        )
    else:
        d_da_s = 'Phương trình $%s = m$ có $3$ nghiệm phân biệt khi và chỉ khi $%s \\le m \\le %s$' % (f_tex, str(y_ct), str(y_cd))
        lg_d_s = (
            'Số nghiệm của phương trình $%s = m$ là số giao điểm của đồ thị $(C)$ và đường thẳng $y = m$. '
            'Tại $m = %s$ hoặc $m = %s$, đường thẳng chỉ cắt $(C)$ tại $2$ điểm phân biệt; phương trình có $3$ nghiệm phân biệt khi và chỉ khi $%s < m < %s$. Mệnh đề sai.'
            % (f_tex, str(y_ct), str(y_cd), str(y_ct), str(y_cd))
        )
    lg_d_d = (
        'Số nghiệm của phương trình $%s = m$ là số giao điểm của đồ thị $(C)$ và đường thẳng $y = m$. '
        'Dựa vào bảng biến thiên, đường thẳng $y = m$ cắt $(C)$ tại $3$ điểm phân biệt khi và chỉ khi $%s < m < %s$. Mệnh đề đúng.'
        % (f_tex, str(y_ct), str(y_cd))
    )
    list_d = [d_da_d, d_da_s]
    list_lg_d = [lg_d_d, lg_d_s]

    # Chọn tổ hợp sao cho 1 <= số mệnh đề đúng <= 3
    while True:
        ia = random.choice([0, 1])
        ib = random.choice([0, 1])
        ic = random.choice([0, 1])
        id_ = random.choice([0, 1])
        answers = [list_a[ia], list_b[ib], list_c[ic], list_d[id_]]
        true_count = sum('\\True' in ans for ans in answers)
        if 1 <= true_count <= 3:
            break

    bbt_tex = (
        'Ta có bảng biến thiên của hàm số $y = f(x)$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[espcl=2.5,lgt=1.5]\n'
        '{$x$/1,$y\'$/0.8,$y$/2.2}\n'
        '{$-\\infty$,$%s$,$%s$,$+\\infty$}\n'
        '\\tkzTabLine{%s}\n'
        '\\tkzTabVar{%s}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        % (str(x1), str(x2), tab_signs, tab_vars)
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(list_a[ia]) + '}\n'
        '{' + str(list_b[ib]) + '}\n'
        '{' + str(list_c[ic]) + '}\n'
        '{' + str(list_d[id_]) + '}\n'
        '\\loigiai{ \n' + bbt_tex +
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(list_lg_a[ia]) + '\n'
        '\\item ' + str(list_lg_b[ib]) + '\n'
        '\\item ' + str(list_lg_c[ic]) + '\n'
        '\\item ' + str(list_lg_d[id_]) + '\n'
        '\\end{enumEX}\n}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
