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


def bt_dang35_p2_b4_c1_ds12(self):
    def fmt_linear_combo(coeffs, names):
        parts = []
        for coef, name in zip(coeffs, names):
            if coef == 0:
                continue
            sign = '' if not parts else (' + ' if coef > 0 else ' - ')
            if not parts and coef < 0:
                sign = '-'
            ac = abs(coef)
            term = name if ac == 1 else '%s%s' % (ac, name)
            parts.append(sign + term)
        return ''.join(parts) if parts else '0'

    def fmt_denom(val):
        if val > 0:
            return 'x - %s' % val
        return 'x + %s' % (-val)

    def fmt_deriv_num(x0_val):
        # Tử của y' là a x^2 - 2 a x_0 x - x_0 b - c
        t2 = 'a x^2'
        k1 = -2 * x0_val
        if k1 > 0:
            t1 = ' + %sa x' % k1
        else:
            t1 = ' - %sa x' % (-k1)
        if x0_val > 0:
            tb = ' - %sb' % ('' if x0_val == 1 else x0_val)
        else:
            tb = ' + %sb' % ('' if -x0_val == 1 else (-x0_val))
        return '%s%s%s - c' % (t2, t1, tb)

    # Sinh hàm số y = (ax^2 + bx + c)/(x - x0) = ax + beta + (a*d^2)/(x - x0) với a > 0
    while True:
        a_val = random.choice([1, 1, 1, 2])
        x0 = random.choice([-3, -2, -1, 1, 2, 2, 3, 4])
        d = random.choice([1, 1, 2])
        beta = random.randint(-4, 4)

        b_val = beta - a_val * x0
        c_val = a_val * (d ** 2) - beta * x0
        if b_val == 0 or c_val == 0:
            continue

        x1 = x0 - d
        x2 = x0 + d
        if x1 == 0 or x2 == 0:
            continue

        y1 = a_val * x0 + beta - 2 * a_val * d  # Giá trị cực đại
        y2 = a_val * x0 + beta + 2 * a_val * d  # Giá trị cực tiểu
        if y1 == y2 or y1 == x0 or y2 == x0:
            continue
        break

    # Hệ số cho biểu thức ý d): m1*a + m2*b + m3*c
    m1, m2, m3 = random.choice([
        (1, 2, 3), (1, 2, 3), (1, 1, 1), (2, 1, 1),
        (1, -1, 2), (2, 1, -1), (3, 2, 1), (1, 3, 2)
    ])
    expr_d_tex = fmt_linear_combo([m1, m2, m3], ['a', 'b', 'c'])
    K_true = m1 * a_val + m2 * b_val + m3 * c_val

    # Random trạng thái đúng/sai cho 4 ý (đảm bảo 1 <= số ý đúng <= 3)
    valid_tf = [
        (tf_a, tf_b, tf_c, tf_d)
        for tf_a in (True, False)
        for tf_b in (True, False)
        for tf_c in (True, False)
        for tf_d in (True, False)
        if 1 <= (int(tf_a) + int(tf_b) + int(tf_c) + int(tf_d)) <= 3
    ]
    tf_a, tf_b, tf_c, tf_d = random.choice(valid_tf)

    # Ý a): Giá trị cực tiểu hoặc giá trị cực đại
    ask_min_a = random.choice([True, True, False])
    if ask_min_a:
        val_a_given = y2 if tf_a else y1
        stmt_a = '%sHàm số có giá trị cực tiểu bằng $%s$' % (
            '\\True ' if tf_a else '  ',
            val_a_given
        )
        lg_a = 'Nhìn vào bảng biến thiên ta thấy giá trị cực tiểu của hàm số bằng $%s$. Vậy a) %s.' % (
            y2, 'đúng' if tf_a else 'sai'
        )
    else:
        val_a_given = y1 if tf_a else y2
        stmt_a = '%sHàm số có giá trị cực đại bằng $%s$' % (
            '\\True ' if tf_a else '  ',
            val_a_given
        )
        lg_a = 'Nhìn vào bảng biến thiên ta thấy giá trị cực đại của hàm số bằng $%s$. Vậy a) %s.' % (
            y1, 'đúng' if tf_a else 'sai'
        )

    # Ý b): Đường tiệm cận đứng x = x0
    x0_fake = random.choice([v for v in [x1, x2, -x0] if v != x0])
    x0_given = x0 if tf_b else x0_fake
    stmt_b = '%sĐồ thị hàm số có đường tiệm cận đứng là $x = %s$' % (
        '\\True ' if tf_b else '  ',
        x0_given
    )
    lg_b = 'Từ bảng biến thiên ta có $\\lim\\limits_{x \\to %s^-} y = -\\infty$ suy ra $x = %s$ là đường tiệm cận đứng. Vậy b) %s.' % (
        x0, x0, 'đúng' if tf_b else 'sai'
    )

    # Ý c): Tính đơn điệu (bẫy chứa x0 nếu sai)
    if tf_c:
        sub_c = random.choice([(x1, x0), (x0, x2)])
        stmt_c = '\\True Hàm số nghịch biến trên khoảng $(%s; %s)$' % (sub_c[0], sub_c[1])
        lg_c = 'Từ bảng biến thiên, trên khoảng $(%s; %s)$ ta có $y\' < 0$ nên hàm số nghịch biến trên khoảng $(%s; %s)$. Vậy c) đúng.' % (
            sub_c[0], sub_c[1], sub_c[0], sub_c[1]
        )
    else:
        stmt_c = '  Hàm số nghịch biến trên khoảng $(%s; %s)$' % (x1, x2)
        lg_c = 'Hàm số không xác định tại $x = %s \\in (%s; %s)$ nên không liên tục trên $(%s; %s)$. Vậy c) sai.' % (
            x0, x1, x2, x1, x2
        )

    # Ý d): Giá trị biểu thức m1*a + m2*b + m3*c
    if tf_d:
        K_given = K_true
    else:
        K_given = K_true + random.choice([-4, -3, -2, 2, 3, 4])
    stmt_d = '%s$%s = %s$' % (
        '\\True ' if tf_d else '  ',
        expr_d_tex, K_given
    )

    list_1 = [stmt_d, stmt_a, stmt_b, stmt_c]

    denom_tex = fmt_denom(x0)

    # Bảng biến thiên bằng tkz-tab đúng chuẩn hình dạng từ ảnh
    bbt_tex = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tikzset{double style/.append style={double distance=1.5pt}}\n'
        '\\tkzTabInit[nocadre=false,lgt=1.2,espcl=2.2,deltacl=0.5]\n'
        '{$x$/0.6,$y\'$/0.6,$y$/2}\n'
        '{$-\\infty$,$%s$,$%s$,$%s$,$+\\infty$}\n'
        '\\tkzTabLine{,+,0,-,d,-,0,+,}\n'
        '\\tkzTabVar{-/$-\\infty$,+/$%s$,-D+/$-\\infty$/$+\\infty$,-/$%s$,+/$+\\infty$}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (x1, x0, x2, y1, y2)
    )

    noidungcauhoi = (
        'Cho hàm số $y = \\dfrac{ax^2 + bx + c}{%s}$ ($a \\neq 0$) có bảng biến thiên như hình vẽ.\n'
        '%s\n'
        % (denom_tex, bbt_tex)
    )

    # Chi tiết giải ý d): 3 phương trình từ đi qua (x1; y1), (x2; y2) và cực trị y'(x1) = 0
    eq1_lhs = fmt_linear_combo([x1 ** 2, x1, 1], ['a', 'b', 'c'])
    eq1_rhs = y1 * (x1 - x0)
    eq2_lhs = fmt_linear_combo([x2 ** 2, x2, 1], ['a', 'b', 'c'])
    eq2_rhs = y2 * (x2 - x0)
    eq3_lhs = fmt_linear_combo([x1 ** 2 - 2 * x0 * x1, -x0, -1], ['a', 'b', 'c'])

    deriv_num_tex = fmt_deriv_num(x0)

    loigiai = (
        'a) %s\\\\\n'
        'b) %s\\\\\n'
        'c) %s\\\\\n'
        'd) Ta có $y\' = \\dfrac{%s}{(%s)^2}$.\\\\\n'
        'Từ bảng biến thiên ta thấy đồ thị hàm số đi qua các điểm $(%s; %s)$, $(%s; %s)$ và đạt cực trị tại $x = %s$ nên ta có hệ phương trình:\n'
        '$$\\begin{cases} %s = %s \\\\ %s = %s \\\\ %s = 0 \\end{cases} \\Leftrightarrow \\begin{cases} a = %s \\\\ b = %s \\\\ c = %s. \\end{cases}$$\n'
        'Suy ra $%s = %s$. Vậy d) %s.'
    ) % (
        lg_a,
        lg_b,
        lg_c,
        deriv_num_tex, denom_tex,
        x1, y1, x2, y2, x1,
        eq1_lhs, eq1_rhs, eq2_lhs, eq2_rhs, eq3_lhs,
        a_val, b_val, c_val,
        expr_d_tex, K_true, 'đúng' if tf_d else 'sai'
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\choiceTFn \n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '{' + str(list_1[0]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
