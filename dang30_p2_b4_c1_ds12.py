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


def bt_dang30_p2_b4_c1_ds12(self):
    def fmt_linear(coef, const):
        if coef == 1:
            part_x = 'x'
        elif coef == -1:
            part_x = '-x'
        else:
            part_x = '%sx' % str(coef)
        if const > 0:
            return '%s+%s' % (part_x, str(const))
        return '%s-%s' % (part_x, str(-const))

    # Random hàm phân thức (ax + b)/(x + d) với a in {1, 2}, d != 0, b != 0 và ad - b != 0
    while True:
        a_val = random.choice([1, 2])
        b_val = random.choice([i for i in range(-6, 7) if i != 0])
        d_val = random.choice([i for i in range(-6, 7) if i != 0])
        k_val = a_val * d_val - b_val
        if k_val != 0:
            break

    x0 = -d_val
    num_str = fmt_linear(a_val, b_val)
    den_str = fmt_linear(1, d_val)

    noidungcauhoi = (
        'Cho hàm số $y=f(x)=\\dfrac{%s}{%s}$.'
        % (num_str, den_str)
    )

    # Ý a: Tập xác định
    a_da_d = '\\True Tập xác định của hàm số $y=f(x)$ là $\\mathbb{R}\\setminus\\{%s\\}$' % str(x0)
    a_da_s = 'Tập xác định của hàm số $y=f(x)$ là $\\mathbb{R}\\setminus\\{%s\\}$' % str(-x0)
    list_a = [a_da_d, a_da_s]
    lg_a_base = 'Điều kiện xác định: $%s \\ne 0 \\Leftrightarrow x \\ne %s$, nên tập xác định là $D = \\mathbb{R}\\setminus\\{%s\\}$.' % (den_str, str(x0), str(x0))
    lg_a_d = lg_a_base + ' Mệnh đề đúng.'
    lg_a_s = lg_a_base + ' Do đó không phải $\\mathbb{R}\\setminus\\{%s\\}$. Mệnh đề sai.' % str(-x0)
    list_lg_a = [lg_a_d, lg_a_s]

    # Ý b: Đạo hàm y'
    b_da_d = '\\True Hàm số $y=f(x)$ có đạo hàm là $y\'=\\dfrac{%s}{(%s)^2}$' % (str(k_val), den_str)
    b_da_s = 'Hàm số $y=f(x)$ có đạo hàm là $y\'=\\dfrac{%s}{(%s)^2}$' % (str(-k_val), den_str)
    list_b = [b_da_d, b_da_s]
    lg_b_base = (
        'Ta có $y\' = \\dfrac{%s \\cdot %s - %s \\cdot 1}{(%s)^2} = \\dfrac{%s}{(%s)^2}$.'
        % (
            str(a_val),
            str(d_val) if d_val > 0 else '(%s)' % str(d_val),
            str(b_val) if b_val > 0 else '(%s)' % str(b_val),
            den_str,
            str(k_val),
            den_str,
        )
    )
    lg_b_d = lg_b_base + ' Mệnh đề đúng.'
    lg_b_s = lg_b_base + ' Do đó tử thức của đạo hàm bằng $%s$, không phải $%s$. Mệnh đề sai.' % (str(k_val), str(-k_val))
    list_lg_b = [lg_b_d, lg_b_s]

    # Ý c: Tính đơn điệu
    if k_val < 0:
        c_da_d = '\\True Hàm số $y=f(x)$ nghịch biến trên các khoảng $(-\\infty;%s)$ và $(%s;+\\infty)$' % (str(x0), str(x0))
        c_da_s = 'Hàm số $y=f(x)$ đồng biến trên khoảng $(-\\infty;+\\infty)$'
        lg_c_base = (
            'Vì $y\' = \\dfrac{%s}{(%s)^2} < 0$ với mọi $x \\ne %s$ nên hàm số nghịch biến trên từng khoảng xác định $(-\\infty;%s)$ và $(%s;+\\infty)$.'
            % (str(k_val), den_str, str(x0), str(x0), str(x0))
        )
    else:
        c_da_d = '\\True Hàm số $y=f(x)$ đồng biến trên các khoảng $(-\\infty;%s)$ và $(%s;+\\infty)$' % (str(x0), str(x0))
        c_da_s = 'Hàm số $y=f(x)$ nghịch biến trên các khoảng $(-\\infty;%s)$ và $(%s;+\\infty)$' % (str(x0), str(x0))
        lg_c_base = (
            'Vì $y\' = \\dfrac{%s}{(%s)^2} > 0$ với mọi $x \\ne %s$ nên hàm số đồng biến trên từng khoảng xác định $(-\\infty;%s)$ và $(%s;+\\infty)$.'
            % (str(k_val), den_str, str(x0), str(x0), str(x0))
        )
    list_c = [c_da_d, c_da_s]
    lg_c_d = lg_c_base + ' Mệnh đề đúng.'
    lg_c_s = lg_c_base + ' Mệnh đề sai.'
    list_lg_c = [lg_c_d, lg_c_s]

    # Ý d: Điểm cực trị
    d_da_d = '\\True Đồ thị của hàm số $y=f(x)$ không có điểm cực trị'
    d_da_s = 'Đồ thị của hàm số $y=f(x)$ có $2$ điểm cực trị'
    list_d = [d_da_d, d_da_s]
    lg_d_base = 'Vì đạo hàm $y\' = \\dfrac{%s}{(%s)^2} \\ne 0$ với mọi $x \\ne %s$ nên hàm số không có cực trị.' % (str(k_val), den_str, str(x0))
    lg_d_d = lg_d_base + ' Mệnh đề đúng.'
    lg_d_s = lg_d_base + ' Do đó đồ thị hàm số không có điểm cực trị. Mệnh đề sai.'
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
