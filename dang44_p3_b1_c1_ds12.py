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


def bt_dang44_p3_b1_c1_ds12(self):
    def fmt_poly(coeffs):
        parts = []
        for deg, coef in coeffs:
            if coef == 0:
                continue
            sign = '' if not parts else (' + ' if coef > 0 else ' - ')
            if not parts and coef < 0:
                sign = '-'
            ac = abs(coef)
            if deg == 0:
                term = str(ac)
            elif deg == 1:
                term = 'x' if ac == 1 else '%sx' % ac
            else:
                term = ('x^%s' % deg) if ac == 1 else ('%sx^%s' % (ac, deg))
            parts.append(sign + term)
        return ''.join(parts) if parts else '0'

    def fmt_parens(v):
        return '(%s)' % v if v < 0 else str(v)

    # Random hàm bậc ba y = a*x^3 + b*x^2 + c*x + d có hai điểm cực trị nguyên x1 < x2
    while True:
        a = random.choice([1, 1, -1, 2, -2])
        x1 = random.randint(-4, 2)
        if abs(a) == 1:
            dx = random.choice([2, 4, 4, 6])
        else:
            dx = random.choice([2, 3, 4])
        x2 = x1 + dx

        if (3 * a * (x1 + x2)) % 2 != 0:
            continue

        b = -(3 * a * (x1 + x2)) // 2
        c = 3 * a * x1 * x2
        d = random.choice([v for v in range(-12, 13) if v != 0])
        if b == 0 or c == 0:
            continue

        y1 = a * (x1 ** 3) + b * (x1 ** 2) + c * x1 + d
        y2 = a * (x2 ** 3) + b * (x2 ** 2) + c * x2 + d

        if a > 0:
            x_CD, y_CD = x1, y1
            x_CT, y_CT = x2, y2
        else:
            x_CD, y_CD = x2, y2
            x_CT, y_CT = x1, y1

        ans = y_CD - y_CT
        if len(str(ans)) > 4:
            continue
        break

    poly_tex = fmt_poly([(3, a), (2, b), (1, c), (0, d)])
    deriv_tex = fmt_poly([(2, 3 * a), (1, 2 * b), (0, c)])

    if a > 0:
        sign_desc = (
            'Ta có $y\' > 0$ trên các khoảng $(-\\infty; %s)$ và $(%s; +\\infty)$, $y\' < 0$ trên khoảng $(%s; %s)$.'
            % (x1, x2, x1, x2)
        )
    else:
        sign_desc = (
            'Ta có $y\' < 0$ trên các khoảng $(-\\infty; %s)$ và $(%s; +\\infty)$, $y\' > 0$ trên khoảng $(%s; %s)$.'
            % (x1, x2, x1, x2)
        )

    noidungcauhoi = (
        'Cho hàm số $y = %s$ có giá trị cực đại là $y_{\\text{CĐ}}$ và giá trị cực tiểu là $y_{\\text{CT}}$. '
        'Giá trị của biểu thức $y_{\\text{CĐ}} - y_{\\text{CT}}$ bằng bao nhiêu?\n'
        % poly_tex
    )

    loigiai = (
        'Tập xác định: $D = \\mathbb{R}$.\\\\\n'
        'Ta có $y\' = %s$.\\\\\n'
        'Giải $y\' = 0 \\Leftrightarrow %s = 0 \\Leftrightarrow \\left[\\begin{array}{l} x = %s \\\\ x = %s \\end{array}\\right.$.\\\\\n'
        '%s\\\\\n'
        'Suy ra hàm số đạt cực đại tại $x_{\\text{CĐ}} = %s$ với giá trị cực đại $y_{\\text{CĐ}} = %s$ '
        'và đạt cực tiểu tại $x_{\\text{CT}} = %s$ với giá trị cực tiểu $y_{\\text{CT}} = %s$.\\\\\n'
        'Vậy $y_{\\text{CĐ}} - y_{\\text{CT}} = %s - %s = %s$.'
    ) % (
        deriv_tex,
        deriv_tex, x1, x2,
        sign_desc,
        x_CD, y_CD, x_CT, y_CT,
        y_CD, fmt_parens(y_CT), ans
    )

    dapan = ' \\shortans[0]{$%s$} ' % ans

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
