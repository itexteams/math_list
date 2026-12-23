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


def bt_dang7_p2_b2_c4_ds11(self):
    def fmt_dec(val):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = '{:f}'.format(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Random tham số A, B, C sao cho v(t) > 0 (A*C - B > (C + 2)^2) và t_max không quá sát số nguyên
    while True:
        A = randint(20, 45)
        C = randint(3, 8)
        B = randint(5, 15)
        diff_const = A * C - B
        if diff_const <= (C + 2) ** 2:
            continue

        t_max_dec = (Decimal(diff_const).sqrt() - Decimal(C))
        frac_part = t_max_dec - int(t_max_dec)
        if Decimal('0.15') <= frac_part <= Decimal('0.85'):
            break

    t_target = random.choice([20, 22, 24, 25, 26])
    year_target = 2000 + t_target

    v_t_rat = Rational(diff_const, (t_target + C) ** 2)

    v_dec = Decimal(v_t_rat.p) / Decimal(v_t_rat.q)
    v_round = v_dec.quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)
    v_wrong_round = v_round + Decimal('0.1')

    v_val_str = fmt_dec(v_round)
    v_wrong_str = fmt_dec(v_wrong_round)
    t_max_str = fmt_dec(t_max_dec.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

    num_years = int(t_max_dec)
    wrong_years = num_years + random.choice([2, 3])

    noidungcauhoi = (
        'Số dân của một thị trấn sau $t$ năm kể từ năm $2000$ được mô tả bởi hàm số '
        '$f(t) = \\dfrac{%s t + %s}{t + %s},\\ t > 0$, trong đó $f(t)$ được tính bằng nghìn người. '
        'Tốc độ tăng dân số của thị trấn vào năm thứ $t_0$ kể từ năm $2000$ là '
        '$v(t_0) = \\lim\\limits_{t \\to t_0} \\dfrac{f(t) - f(t_0)}{t - t_0}$ (tính bằng nghìn người/năm).\n'
        % (str(A), str(B), str(C))
    )

    # Ý a: Giới hạn hàm số dân số khi t -> +oo
    wrong_lim = A + random.choice([-3, -2, 2, 3])
    a_da_d = '\\True Giới hạn của hàm số dân số khi $t \\to +\\infty$ là $%s$ (nghìn người)' % str(A)
    a_da_s = 'Giới hạn của hàm số dân số khi $t \\to +\\infty$ là $%s$ (nghìn người)' % str(wrong_lim)
    list_a = [a_da_d, a_da_s]
    lg_a_base = (
        'Ta có $\\lim\\limits_{t \\to +\\infty} f(t) = \\lim\\limits_{t \\to +\\infty} \\dfrac{%s t + %s}{t + %s} '
        '= \\lim\\limits_{t \\to +\\infty} \\dfrac{%s + \\dfrac{%s}{t}}{1 + \\dfrac{%s}{t}} = %s$.'
        % (str(A), str(B), str(C), str(A), str(B), str(C), str(A))
    )
    list_lg_a = [lg_a_base + ' Mệnh đề đúng.', lg_a_base + ' Do đó giới hạn không phải $%s$. Mệnh đề sai.' % str(wrong_lim)]

    # Ý b: Xu hướng dân số khi t -> +oo
    b_da_d = '\\True Khi thời gian $t$ càng lớn, số dân của thị trấn sẽ tiến dần đến ngưỡng $%s$ nghìn người' % str(A)
    b_da_s = 'Khi thời gian $t$ càng lớn, số dân của thị trấn sẽ tăng lên vô hạn'
    list_b = [b_da_d, b_da_s]
    lg_b_base = (
        'Vì $\\lim\\limits_{t \\to +\\infty} f(t) = %s$ và $f\'(t) = \\dfrac{%s}{(t + %s)^2} > 0$ với mọi $t > 0$ '
        'nên khi $t$ càng lớn, số dân thị trấn tăng nhưng bị chặn trên và tiến sát ngưỡng $%s$ nghìn người.'
        % (str(A), str(diff_const), str(C), str(A))
    )
    list_lg_b = [lg_b_base + ' Mệnh đề đúng.', lg_b_base + ' Vì vậy dân số không tăng vô hạn. Mệnh đề sai.']

    # Ý c: Tốc độ tăng dân số tại năm year_target (t = t_target)
    c_da_d = '\\True Tốc độ tăng dân số vào năm $%s$ xấp xỉ $%s$ nghìn người/năm' % (str(year_target), v_val_str)
    c_da_s = 'Tốc độ tăng dân số vào năm $%s$ xấp xỉ $%s$ nghìn người/năm' % (str(year_target), v_wrong_str)
    list_c = [c_da_d, c_da_s]
    lg_c_base = (
        'Tốc độ tăng dân số tại thời điểm $t$ là $v(t) = f\'(t) = \\dfrac{%s}{(t + %s)^2}$.\\\\\n'
        'Tại năm $%s$ (ứng với $t = %s - 2000 = %s$), ta có '
        '$v(%s) = \\dfrac{%s}{(%s + %s)^2} = \\dfrac{%s}{%s} \\approx %s$ (nghìn người/năm).'
        % (
            str(diff_const), str(C),
            str(year_target), str(year_target), str(t_target),
            str(t_target), str(diff_const), str(t_target), str(C), str(diff_const), str((t_target + C) ** 2), v_val_str,
        )
    )
    list_lg_c = [lg_c_base + ' Mệnh đề đúng.', lg_c_base + ' Do đó không phải xấp xỉ $%s$ nghìn người/năm. Mệnh đề sai.' % v_wrong_str]

    # Ý d: Số giá trị nguyên dương của t để v(t) > 1 (1000 người/năm)
    d_da_d = '\\True Có đúng $%s$ năm nguyên $t \\in \\mathbb{N}^*$ kể từ năm $2000$ mà tốc độ tăng dân số vượt quá $1\\,000$ người/năm' % str(num_years)
    d_da_s = 'Có đúng $%s$ năm nguyên $t \\in \\mathbb{N}^*$ kể từ năm $2000$ mà tốc độ tăng dân số vượt quá $1\\,000$ người/năm' % str(wrong_years)
    list_d = [d_da_d, d_da_s]
    lg_d_base = (
        'Tốc độ tăng dân số vượt quá $1\\,000$ người/năm (tức $1$ nghìn người/năm) khi và chỉ khi:\\\\\n'
        '$v(t) > 1 \\Leftrightarrow \\dfrac{%s}{(t + %s)^2} > 1 \\Leftrightarrow (t + %s)^2 < %s \\Leftrightarrow 0 < t < \\sqrt{%s} - %s \\approx %s$ (vì $t > 0$).\\\\\n'
        'Suy ra các giá trị nguyên dương $t \\in \\mathbb{N}^*$ thỏa mãn là $t \\in \\{1; 2; \\dots; %s\\}$, gồm có $%s$ năm.'
        % (str(diff_const), str(C), str(C), str(diff_const), str(diff_const), str(C), t_max_str, str(num_years), str(num_years))
    )
    list_lg_d = [lg_d_base + ' Mệnh đề đúng.', lg_d_base + ' Do đó không phải $%s$ năm. Mệnh đề sai.' % str(wrong_years)]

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

    # Xuất câu trắc nghiệm chuẩn cấu trúc dang1_p2_b1_c1_ds12.py
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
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

