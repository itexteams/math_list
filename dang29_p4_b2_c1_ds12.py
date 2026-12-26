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


def bt_dang29_p4_b2_c1_ds12(self):
    def _fmt_frac_or_dec(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        if 10 % fr.denominator == 0:
            dec = Decimal(fr.numerator) / Decimal(fr.denominator)
            return str(dec.normalize()).replace('.', ',')
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    ten_sp = random.choice(['A', 'B', 'M', 'X'])
    m_max = random.choice([15, 16, 18, 20, 24])

    candidates = []
    for a_c in (1, 1, 2):
        for x0 in range(5, m_max - 3):
            for b_c in range(4, 2 * a_c * x0 - 1):
                d_c = (x0 * x0) * (2 * a_c * x0 - b_c)
                if not (80 <= d_c <= 900):
                    continue
                if (10 * d_c) % m_max != 0:
                    continue
                c_min = (b_c * b_c) // (3 * a_c) + 5
                # Chọn c tròn chục hoặc bội 5 đẹp
                for c_c in range(((c_min + 4) // 5) * 5, c_min + 45, 5):
                    g_min = a_c * (x0 * x0) - b_c * x0 + c_c + d_c // x0
                    if 20 <= g_min <= 400:
                        candidates.append((a_c, b_c, c_c, d_c, x0, g_min))

    a_c, b_c, c_c, d_c, x0, g_min = random.choice(candidates)

    c_poly = a_c * x**3 - b_c * x**2 + c_c * x + d_c
    g_poly = a_c * x**2 - b_c * x + c_c
    dg_num = 2 * a_c * x**3 - b_c * x**2 - d_c
    quad_fac = sp.factor(dg_num)

    # Tính G(1) và G(m_max) cho bảng biến thiên
    g_1 = a_c - b_c + c_c + d_c
    g_m_frac = Fraction(a_c * (m_max ** 2) - b_c * m_max + c_c) + Fraction(d_c, m_max)
    g_m_tex = _fmt_frac_or_dec(g_m_frac)

    c_tex = sp.latex(c_poly)
    g_poly_tex = sp.latex(g_poly)
    dg_part_tex = sp.latex(2 * a_c * x - b_c)
    dg_num_tex = sp.latex(dg_num)
    quad_fac_tex = sp.latex(quad_fac)

    g_m_tab = '{%s}' % g_m_tex if ',' in g_m_tex else g_m_tex

    noidungcauhoi = (
        'Một cơ sở sản xuất sản phẩm %s, mỗi ngày sản xuất được không quá $%s$ sản phẩm. '
        'Giả sử chi phí sản xuất $x$ sản phẩm %s được cho bởi hàm số $C(x) = %s$ (nghìn đồng). '
        'Biết chi phí bình quân (đơn vị: nghìn đồng) cho một sản phẩm là $G(x) = \\dfrac{C(x)}{x}$ '
        'với $1 \\le x \\le %s$. Chi phí bình quân nhỏ nhất cho một sản phẩm %s là bao nhiêu nghìn đồng?\n'
    ) % (ten_sp, m_max, ten_sp, c_tex, m_max, ten_sp)

    loigiai = (
        'Với $1 \\le x \\le %s$, hàm chi phí bình quân là:\\\\\n'
        '$G(x) = \\dfrac{C(x)}{x} = \\dfrac{%s}{x} = %s + \\dfrac{%s}{x}$.\\\\\n'
        'Ta có đạo hàm:\\\\\n'
        '$G\'(x) = %s - \\dfrac{%s}{x^2} = \\dfrac{%s}{x^2} = \\dfrac{%s}{x^2}$.\\\\\n'
        'Cho $G\'(x) = 0 \\Leftrightarrow %s = 0 \\Leftrightarrow x = %s \\in [1; %s]$ '
        '(vì nhân tử bậc hai còn lại có $\\Delta < 0$).\\\\\n'
        'Ta có $G(1) = %s$, $G(%s) = %s$, $G(%s) = %s$.\\\\\n'
        'Bảng biến thiên của $G(x)$ trên đoạn $[1; %s]$:\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[espcl=2.8,lgt=1.5,deltacl=0.8]\n'
        '{$x$/0.7,$G\'(x)$/0.7,$G(x)$/2.1}\n'
        '{$1$,$%s$,$%s$}\n'
        '\\tkzTabLine{,-,0,+,}\n'
        '\\tkzTabVar{+/$%s$,-/$%s$,+/$%s$}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        'Từ bảng biến thiên suy ra $\\min_{[1; %s]} G(x) = G(%s) = %s$.\\\\\n'
        'Vậy chi phí bình quân nhỏ nhất cho một sản phẩm %s là $%s$ nghìn đồng.'
    ) % (
        m_max,
        c_tex, g_poly_tex, d_c,
        dg_part_tex, d_c, dg_num_tex, quad_fac_tex,
        dg_num_tex, x0, m_max,
        g_1, x0, g_min, m_max, g_m_tex,
        m_max,
        x0, m_max,
        g_1, g_min, g_m_tab,
        m_max, x0, g_min,
        ten_sp, g_min,
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content
