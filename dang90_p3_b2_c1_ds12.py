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


def bt_dang90_p3_b2_c1_ds12(self):
    def _fmt_int_tex(n_val):
        s = str(abs(n_val))
        groups = []
        while len(s) > 3:
            groups.append(s[-3:])
            s = s[:-3]
        groups.append(s)
        res = '\\,'.join(reversed(groups))
        return ('-' + res) if n_val < 0 else res

    san_pham = random.choice([
        'sầu riêng',
        'nho mẫu đơn',
        'bơ sáp',
        'xoài cát',
        'vải thiều',
    ])

    candidates = []
    for p_nhap in (40, 45, 50, 55, 60, 65, 70, 75, 80):
        for diff in range(30, 75, 5):
            p0 = p_nhap + diff
            for dp in (2, 4, 5, 10):
                for k in (2, 3, 4, 5):
                    dq = dp * k
                    for q0 in (50, 60, 70, 80, 90, 100, 120):
                        num = q0 + k * (p0 + p_nhap)
                        if num % (2 * k) != 0:
                            continue
                        x_opt = num // (2 * k)
                        if not (p_nhap + 8 <= x_opt <= p0 - 8):
                            continue
                        a_const = q0 + k * p0
                        l_max = (x_opt - p_nhap) * (a_const - k * x_opt)
                        l_0 = (p0 - p_nhap) * q0
                        if l_max > l_0 > 0 and len(str(x_opt)) <= 4:
                            candidates.append((p_nhap, p0, q0, dp, dq, k, a_const, x_opt, l_max, l_0))

    p_nhap, p0, q0, dp, dq, k, a_const, x_opt, l_max, l_0 = random.choice(candidates)

    b_coef = a_const + k * p_nhap
    c_coef = a_const * p_nhap

    p_nhap_dong = _fmt_int_tex(p_nhap * 1000)
    p0_dong = _fmt_int_tex(p0 * 1000)
    dp_dong = _fmt_int_tex(dp * 1000)

    c_coef_tex = _fmt_int_tex(c_coef)
    l_max_tex = _fmt_int_tex(l_max)
    l_0_tex = _fmt_int_tex(l_0)

    noidungcauhoi = (
        'Một cửa hàng nhập %s với giá nhập là $%s$ đồng/$1\\text{ kg}$ và bán %s đó với giá bán là $%s$ đồng/$1\\text{ kg}$. '
        'Với giá bán này thì cửa hàng dự kiến bán được $%s\\text{ kg}$. Cửa hàng quyết định giảm giá bán. '
        'Biết rằng nếu cửa hàng cứ giảm giá bán mỗi kg $%s$ đồng thì lượng %s bán được tăng thêm $%s\\text{ kg}$. '
        'Hỏi cửa hàng trên nên bán %s với giá bao nhiêu nghìn đồng một kg để thu được lợi nhuận lớn nhất?'
    ) % (san_pham, p_nhap_dong, san_pham, p0_dong, q0, dp_dong, san_pham, dq, san_pham)

    loigiai = (
        'Đổi đơn vị: $%s$ đồng $= %s$ nghìn đồng; $%s$ đồng $= %s$ nghìn đồng; $%s$ đồng $= %s$ nghìn đồng.\\\\\n'
        'Gọi giá bán mới của mỗi kg %s là $x$ (nghìn đồng/kg), điều kiện $%s \\le x \\le %s$.\\\\\n'
        'Số tiền giảm giá trên mỗi kg là $%s - x$ (nghìn đồng).\\\\\n'
        'Vì cứ giảm giá $%s$ nghìn đồng/kg thì lượng %s bán được tăng thêm $%s\\text{ kg}$ nên lượng %s bán được là:\\\\\n'
        '$Q(x) = %s + \\dfrac{%s - x}{%s} \\cdot %s = %s + %s(%s - x) = %s - %sx\\text{ (kg)}$.\\\\\n'
        'Lợi nhuận cửa hàng thu được (tính theo nghìn đồng) là:\\\\\n'
        '$L(x) = (x - %s)(%s - %sx) = -%sx^2 + %sx - %s$.\\\\\n'
        'Xét hàm số $L(x) = -%sx^2 + %sx - %s$ trên đoạn $[%s; %s]$.\\\\\n'
        'Ta có $L\'(x) = -%sx + %s$; $L\'(x) = 0 \\Leftrightarrow x = %s \\in (%s; %s)$.\\\\\n'
        'Bảng biến thiên của hàm số $L(x)$ trên đoạn $[%s; %s]$:\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[espcl=2.8,lgt=1.5,deltacl=0.8]\n'
        '{$x$/0.7,$L\'(x)$/0.7,$L(x)$/2.1}\n'
        '{$%s$,$%s$,$%s$}\n'
        '\\tkzTabLine{,+,0,-,}\n'
        '\\tkzTabVar{-/$0$,+/$%s$,-/$%s$}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        'Từ bảng biến thiên, lợi nhuận lớn nhất đạt được tại $x = %s$ (nghìn đồng/kg), '
        'với mức lợi nhuận tối đa là $%s$ nghìn đồng.\\\\\n'
        'Vậy cửa hàng nên bán %s với giá $%s$ nghìn đồng một kg.'
    ) % (
        p_nhap_dong, p_nhap, p0_dong, p0, dp_dong, dp,
        san_pham, p_nhap, p0,
        p0,
        dp, san_pham, dq, san_pham,
        q0, p0, dp, dq, q0, k, p0, a_const, k,
        p_nhap, a_const, k, k, b_coef, c_coef_tex,
        k, b_coef, c_coef_tex, p_nhap, p0,
        2 * k, b_coef, x_opt, p_nhap, p0,
        p_nhap, p0,
        p_nhap, x_opt, p0,
        l_max_tex, l_0_tex,
        x_opt, l_max_tex,
        san_pham, x_opt,
    )

    dapan = ' \\shortans[0]{$%s$} ' % (x_opt)
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content
