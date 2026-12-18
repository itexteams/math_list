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


def bt_dang33_p2_b1_c1_ds12(self):
    def fmt_dec(val):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = '{:f}'.format(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Random tham số sao cho P'(x) = -3a(x - x0)(x + x1) có nghiệm dương x0 đẹp và P(x0) nguyên dương
    while True:
        a_dec = random.choice([Decimal('0.0005'), Decimal('0.001')])
        x0 = random.choice([60, 80, 100, 120])
        delta = random.choice([20, 40])
        x1 = x0 + delta

        b_dec = (Decimal('3') * a_dec * Decimal(delta)) / Decimal('2')
        d_dec = Decimal('3') * a_dec * Decimal(x0) * Decimal(x1)
        if d_dec == int(d_dec):
            d_val = int(d_dec)
            c1_val = random.choice([18, 20, 22, 25])
            p0_val = c1_val + d_val
            f_val = random.choice([400, 500, 600, 700])
            n_max = x0 + random.choice([20, 40, 60])

            # Tính lợi nhuận cực đại tại x0
            term1 = a_dec * Decimal(x0**3)
            term2 = b_dec * Decimal(x0**2)
            p_max_dec = -term1 - term2 + Decimal(d_val * x0) - Decimal(f_val)
            if p_max_dec == int(p_max_dec) and p_max_dec > 100:
                p_max = int(p_max_dec)
                break

    a3_dec = Decimal('3') * a_dec
    b2_dec = Decimal('2') * b_dec

    a_str = fmt_dec(a_dec)
    b_str = fmt_dec(b_dec)
    a3_str = fmt_dec(a3_dec)
    b2_str = fmt_dec(b2_dec)

    p0_str = str(p0_val)
    c1_str = str(c1_val)
    d_str = str(d_val)
    f_str = str(f_val)
    n_max_str = str(n_max)
    x0_str = str(x0)
    x1_str = str(x1)
    p_max_str = str(p_max)

    noidungcauhoi = (
        'Một cơ sở X chuyên lắp ráp một loại sản phẩm và bán ra thị trường với giá $%s$ triệu đồng cho mỗi sản phẩm. '
        'Chi phí mỗi tháng của cơ sở X là $C(x) = %sx^3 + %sx^2 + %sx + %s$ (triệu đồng), với $x$ là số sản phẩm lắp ráp được trong tháng đó. '
        'Biết rằng, mỗi tháng cơ sở X lắp ráp được không quá $%s$ sản phẩm và số sản phẩm lắp ráp đều được bán hết trong tháng đó. '
        'Gọi $P(x)$ là lợi nhuận trong một tháng của cơ sở X (đơn vị: triệu đồng).'
        % (p0_str, a_str, b_str, c1_str, f_str, n_max_str)
    )

    # Ý a: Doanh thu
    a_da_d = '\\True Doanh thu trong một tháng của cơ sở X là $%sx$ (triệu đồng)' % p0_str
    a_da_s = 'Doanh thu trong một tháng của cơ sở X là $%sx$ (triệu đồng)' % c1_str
    list_a = [a_da_d, a_da_s]
    lg_a_d = 'Doanh thu khi bán hết $x$ sản phẩm với giá $%s$ triệu đồng/sản phẩm là $R(x) = %sx$ (triệu đồng). Mệnh đề đúng.' % (p0_str, p0_str)
    lg_a_s = 'Doanh thu khi bán hết $x$ sản phẩm với giá $%s$ triệu đồng/sản phẩm là $R(x) = %sx$ (triệu đồng), không phải $%sx$. Mệnh đề sai.' % (p0_str, p0_str, c1_str)
    list_lg_a = [lg_a_d, lg_a_s]

    # Ý b: Hàm lợi nhuận P(x)
    b_da_d = '\\True $P(x) = -%sx^3 - %sx^2 + %sx - %s$' % (a_str, b_str, d_str, f_str)
    b_da_s = '$P(x) = -%sx^3 + %sx^2 + %sx - %s$' % (a_str, b_str, d_str, f_str)
    list_b = [b_da_d, b_da_s]
    lg_b_base = (
        'Lợi nhuận trong một tháng là:\\\\\n'
        '$P(x) = R(x) - C(x) = %sx - (%sx^3 + %sx^2 + %sx + %s) = -%sx^3 - %sx^2 + %sx - %s$.'
        % (p0_str, a_str, b_str, c1_str, f_str, a_str, b_str, d_str, f_str)
    )
    lg_b_d = lg_b_base + ' Mệnh đề đúng.'
    lg_b_s = lg_b_base + ' Do đó hạng tử bậc hai phải mang dấu trừ ($-%sx^2$). Mệnh đề sai.' % b_str
    list_lg_b = [lg_b_d, lg_b_s]

    # Ý c: Đạo hàm P'(x)
    c_da_d = '\\True $P\'(x) = -%sx^2 - %sx + %s$' % (a3_str, b2_str, d_str)
    c_da_s = '$P\'(x) = -%sx^2 - %sx + %s$' % (a3_str, b_str, d_str)
    list_c = [c_da_d, c_da_s]
    lg_c_base = 'Đạo hàm của hàm lợi nhuận là $P\'(x) = -%sx^2 - %sx + %s$.' % (a3_str, b2_str, d_str)
    lg_c_d = lg_c_base + ' Mệnh đề đúng.'
    lg_c_s = lg_c_base + ' Do đó hệ số của $x$ là $-%s$, không phải $-%s$. Mệnh đề sai.' % (b2_str, b_str)
    list_lg_c = [lg_c_d, lg_c_s]

    # Ý d: Giá trị lớn nhất của P(x) trên [0; n_max]
    d_da_d = '\\True Lợi nhuận trong một tháng mà cơ sở X đạt được không vượt quá $%s$ triệu đồng' % p_max_str
    d_da_s = 'Lợi nhuận trong một tháng mà cơ sở X đạt được có thể lớn hơn $%s$ triệu đồng' % p_max_str
    list_d = [d_da_d, d_da_s]
    p_0_val = -f_val
    p_nmax_dec = -a_dec * Decimal(n_max**3) - b_dec * Decimal(n_max**2) + Decimal(d_val * n_max) - Decimal(f_val)
    p_nmax_str = fmt_dec(p_nmax_dec)
    lg_d_base = (
        'Xét hàm số $P(x) = -%sx^3 - %sx^2 + %sx - %s$ trên đoạn $[0;%s]$.\\\\\n'
        'Ta có $P\'(x) = -%sx^2 - %sx + %s = 0 \\Leftrightarrow x = %s$ (nhận) hoặc $x = -%s$ (loại).\\\\\n'
        'Tính các giá trị: $P(0) = %s$, $P(%s) = %s$, $P(%s) = %s$.\\\\\n'
        'Suy ra $\\max_{[0;%s]} P(x) = %s$ (triệu đồng) tại $x = %s$.'
        % (
            a_str, b_str, d_str, f_str, n_max_str,
            a3_str, b2_str, d_str, x0_str, x1_str,
            str(p_0_val), x0_str, p_max_str, n_max_str, p_nmax_str,
            n_max_str, p_max_str, x0_str,
        )
    )
    lg_d_d = lg_d_base + ' Vậy lợi nhuận không vượt quá $%s$ triệu đồng. Mệnh đề đúng.' % p_max_str
    lg_d_s = lg_d_base + ' Vậy lợi nhuận tối đa chỉ đạt $%s$ triệu đồng, không thể lớn hơn $%s$ triệu đồng. Mệnh đề sai.' % (p_max_str, p_max_str)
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
