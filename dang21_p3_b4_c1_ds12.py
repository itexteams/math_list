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


def bt_dang21_p3_b4_c1_ds12(self):
    x_sym = sp.Symbol('x')

    # Random hàm bậc hai trên bậc nhất y = p*x + t + p*d^2/(x - m) cho hai điểm cực trị nguyên và a nguyên
    d = random.choice([1, 1, 2])
    s = random.choice([1, 1, -1])
    k = 1 if d == 2 else random.choice([1, 2, 3])
    p = s * k * d
    m = random.choice([-2, -1, 1, 1, 2, 3])
    t = random.choice([-3, -2, -1, 0, 1, 1, 2, 3])

    num_expr = sp.expand(p * x_sym * (x_sym - m) + t * (x_sym - m) + p * (d ** 2))
    den_expr = x_sym - m
    f_expr = num_expr / den_expr
    df_num_expr = sp.expand(p * ((x_sym - m) ** 2 - d ** 2))

    x1 = m - d
    x2 = m + d
    y1 = int(f_expr.subs(x_sym, x1))
    y2 = int(f_expr.subs(x_sym, x2))

    if p > 0:
        x_cd, y_cd = x1, y1
        x_ct, y_ct = x2, y2
        tab_line = ',+,0,-,d,-,0,+,'
        tab_var = '-/$-\\infty$,+/$%s$,-D+/$-\\infty$/$+\\infty$,-/$%s$,+/$+\\infty$' % (str(y1), str(y2))
    else:
        x_ct, y_ct = x1, y1
        x_cd, y_cd = x2, y2
        tab_line = ',-,0,+,d,+,0,-,'
        tab_var = '+/$+\\infty$,-/$%s$,+D-/$+\\infty$/$-\\infty$,+/$%s$,-/$-\\infty$' % (str(y1), str(y2))

    # Parabol (P): đi qua (x_cd; y_cd) và có đỉnh là (x_ct; y_ct)
    # (P): y = a_p * (x - x_ct)^2 + y_ct => a_p = (y_cd - y_ct) / (x_cd - x_ct)^2
    a_p = (y_cd - y_ct) // ((x_cd - x_ct) ** 2)
    b_p = -2 * a_p * x_ct
    c_p = a_p * (x_ct ** 2) + y_ct
    P_expr = sp.expand(a_p * (x_sym ** 2) + b_p * x_sym + c_p)
    kq = a_p + b_p + c_p

    num_tex = latex(num_expr)
    den_tex = latex(den_expr)
    df_num_tex = latex(df_num_expr)
    P_tex = latex(P_expr)

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho hàm số $y = \\dfrac{%s}{%s}$ có đồ thị $(C)$ và parabol $(P): y = ax^2 + bx + c$ '
        'đi qua điểm cực đại của $(C)$ và có đỉnh là điểm cực tiểu của $(C)$. Tính $a + b + c$.\n'
        % (num_tex, den_tex)
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Tập xác định của hàm số $(C)$ là $D = \\mathbb{R} \\setminus \\{%s\\}$.\\\\\n'
        'Ta có đạo hàm $y\' = \\dfrac{%s}{(%s)^2}$.\\\\\n'
        'Cho $y\' = 0 \\Leftrightarrow %s = 0 \\Leftrightarrow \\left[\\begin{array}{l} x = %s \\\\ x = %s \\end{array}\\right.$.\\\\\n'
        'Bảng biến thiên của hàm số $(C)$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[espcl=2,lgt=1.5]\n'
        '{$x$/1,$y\'$/0.8,$y$/2.2}\n'
        '{$-\\infty$,$%s$,$%s$,$%s$,$+\\infty$}\n'
        '\\tkzTabLine{%s}\n'
        '\\tkzTabVar{%s}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        'Từ bảng biến thiên ta có đồ thị $(C)$ có điểm cực đại là $A(%s;%s)$ và điểm cực tiểu là $B(%s;%s)$.\\\\\n'
        'Vì parabol $(P): y = ax^2 + bx + c$ ($a \\ne 0$) có đỉnh là $B(%s;%s)$ nên phương trình của $(P)$ có dạng:\\\\\n'
        '$y = a(x - %s)^2 + %s$ (hoặc dùng hệ điều kiện $-\\dfrac{b}{2a} = %s$ và $a(%s)^2 + b(%s) + c = %s$).\\\\\n'
        'Do $(P)$ đi qua điểm $A(%s;%s)$ nên ta có:\\\\\n'
        '$a(%s - %s)^2 + %s = %s \\Leftrightarrow %s a = %s \\Leftrightarrow a = %s$.\\\\\n'
        'Suy ra $(P): y = %s(x - %s)^2 + %s = %s$.\\\\\n'
        'Do đó $a = %s$, $b = %s$, $c = %s$.\\\\\n'
        'Vậy $a + b + c = %s$.'
        % (
            str(m),
            df_num_tex, den_tex,
            df_num_tex, str(x1), str(x2),
            str(x1), str(m), str(x2), tab_line, tab_var,
            str(x_cd), str(y_cd), str(x_ct), str(y_ct),
            str(x_ct), str(y_ct),
            str(x_ct), str(y_ct), str(x_ct), str(x_ct), str(x_ct), str(y_ct),
            str(x_cd), str(y_cd),
            str(x_cd), str(x_ct), str(y_ct), str(y_cd), str((x_cd - x_ct) ** 2), str(y_cd - y_ct), str(a_p),
            str(a_p), str(x_ct), str(y_ct), P_tex,
            str(a_p), str(b_p), str(c_p),
            str(kq),
        )
    )

    # Xuất câu trắc nghiệm
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac').replace('--', '+').replace('+ -', '- ')
    return content
