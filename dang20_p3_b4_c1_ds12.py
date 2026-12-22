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


def bt_dang20_p3_b4_c1_ds12(self):
    def join_latex_terms(expr_list):
        parts = []
        for idx, ex in enumerate(expr_list):
            if ex == 0:
                continue
            t_str = latex(ex)
            if not parts:
                parts.append(t_str)
            elif t_str.startswith('-'):
                parts.append(' - ' + t_str[1:].lstrip())
            else:
                parts.append(' + ' + t_str)
        return ''.join(parts) if parts else '0'

    x_sym, a_sym = sp.symbols('x a')

    # Random điểm A(x0; y0) và hai hoành độ cực trị x1 < x2 thỏa x_far - x_near = 2*(x_near - x0)
    x0 = random.choice([0, 0, 0, -2, -1, 1, 2])
    y0 = random.choice([i for i in range(-15, 16) if i != 0])
    k_step = random.choice([-3, -2, -1, 1, 1, 2, 3])

    x_near = x0 + k_step
    x_far = x0 + 3 * k_step
    x1, x2 = sorted([x_near, x_far])

    # Biểu diễn hàm số theo tham số a và y0
    b_coef = Rational(-3 * (x1 + x2), 2)
    c_coef = Rational(3 * x1 * x2)
    poly_a_part = x_sym**3 + b_coef * x_sym**2 + c_coef * x_sym

    val_x0 = Rational(poly_a_part.subs(x_sym, x0))
    d_expr = y0 - a_sym * val_x0

    y_expr = sp.expand(a_sym * poly_a_part + d_expr)
    kq = int(sp.simplify(y_expr.subs(x_sym, x_far)))

    fact_yprime_tex = latex(3 * a_sym * sp.expand((x_sym - x1) * (x_sym - x2)))
    b_a_tex = latex(b_coef * a_sym)
    c_a_tex = latex(c_coef * a_sym)
    d_tex = latex(d_expr)
    y_x_tex = latex(sp.collect(y_expr, x_sym))

    # Biểu thức thay x = x_far vào y(x) trước khi rút gọn để trình bày rõ ràng
    sub_terms = [
        a_sym * (x_far**3),
        b_coef * a_sym * (x_far**2),
        c_coef * a_sym * x_far,
    ]
    y_xfar_sub_tex = join_latex_terms(sub_terms + [y0, -a_sym * val_x0])

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho hàm số bậc ba $y = ax^3 + bx^2 + cx + d\\ (a \\ne 0)$ có đồ thị đi qua điểm $A(%s;%s)$ '
        'và đạt cực trị tại các điểm $x_1 = %s$, $x_2 = %s$. Tính $y(%s)$.\n'
        % (str(x0), str(y0), str(x1), str(x2), str(x_far))
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    # Nội dung lời giải chi tiết
    if val_x0 == 0:
        d_step_tex = (
            'Vì đồ thị hàm số đi qua điểm $A(%s;%s)$ nên $y(%s) = %s \\Rightarrow d = %s$.\\\\\n'
            % (str(x0), str(y0), str(x0), str(y0), str(y0))
        )
    else:
        a_x0_tex = latex(val_x0 * a_sym)
        d_step_tex = (
            'Vì đồ thị hàm số đi qua điểm $A(%s;%s)$ nên $y(%s) = %s \\Leftrightarrow %s + d = %s \\Leftrightarrow d = %s$.\\\\\n'
            % (str(x0), str(y0), str(x0), str(y0), a_x0_tex, str(y0), d_tex)
        )

    loigiai = (
        'Ta có đạo hàm $y\' = 3ax^2 + 2bx + c$.\\\\\n'
        'Vì hàm số bậc ba ($a \\ne 0$) đạt cực trị tại các điểm $x_1 = %s$ và $x_2 = %s$ nên:\\\\\n'
        '$y\' = 3a(x - %s)(x - %s) = %s$.\\\\\n'
        'Đồng nhất hệ số của $y\'$ với $3ax^2 + 2bx + c$, ta suy ra:\\\\\n'
        '$b = %s$ và $c = %s$.\\\\\n'
        '%s'
        'Từ đó ta viết lại được công thức hàm số theo $a$ là:\\\\\n'
        '$y(x) = %s$.\\\\\n'
        'Thay $x = %s$ vào hàm số trên, ta được:\\\\\n'
        '$y(%s) = %s = %s$.\\\\\n'
        'Vậy $y(%s) = %s$.'
        % (
            str(x1), str(x2),
            str(x1), str(x2), fact_yprime_tex,
            b_a_tex, c_a_tex,
            d_step_tex,
            y_x_tex,
            str(x_far),
            str(x_far), y_xfar_sub_tex, str(kq),
            str(x_far), str(kq),
        )
    )

    # Xuất câu trắc nghiệm
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac').replace('--', '+')
    return content
