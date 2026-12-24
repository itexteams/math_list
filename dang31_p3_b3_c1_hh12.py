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


def bt_dang31_p3_b3_c1_hh12(self):
    # Random tọa độ 3 điểm A, B, C trong Oxyz sao cho A, B, C không thẳng hàng và độ dài u làm tròn hàng phần mười gọn đẹp (<= 4 ký tự)
    while True:
        A = (randint(-5, 5), randint(-5, 5), randint(-5, 5))
        B = (randint(-5, 5), randint(-5, 5), randint(-5, 5))
        C = (randint(-5, 5), randint(-5, 5), randint(-5, 5))

        AB = (B[0] - A[0], B[1] - A[1], B[2] - A[2])
        AC = (C[0] - A[0], C[1] - A[1], C[2] - A[2])
        if AB == (0, 0, 0) or AC == (0, 0, 0):
            continue

        # Kiểm tra không thẳng hàng
        cross = (
            AB[1] * AC[2] - AB[2] * AC[1],
            AB[2] * AC[0] - AB[0] * AC[2],
            AB[0] * AC[1] - AB[1] * AC[0],
        )
        if cross == (0, 0, 0):
            continue

        op = random.choice(['+', '+', '-'])
        if op == '+':
            u = (AB[0] + AC[0], AB[1] + AC[1], AB[2] + AC[2])
        else:
            u = (AB[0] - AC[0], AB[1] - AC[1], AB[2] - AC[2])

        u_sq = u[0] ** 2 + u[1] ** 2 + u[2] ** 2
        if u_sq < 5:
            continue

        # Bỏ qua số chính phương để đảm bảo câu "làm tròn kết quả đến hàng phần mười" tự nhiên, có đúng 1 chữ số thập phân khác 0
        r_int = math.isqrt(u_sq)
        if r_int * r_int == u_sq:
            continue

        # Dùng SymPy + Decimal ROUND_HALF_UP với độ chính xác cao
        u_len_exact = sp.N(sp.sqrt(u_sq), 25)
        u_dec = Decimal(str(u_len_exact)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

        # Tránh các trường hợp ngay sát biên làm tròn .x5 và đảm bảo chữ số phần mười != 0
        u_dec_3 = Decimal(str(u_len_exact)).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)
        frac_part_3 = int((u_dec_3 * 1000) % 100)
        if 48 <= frac_part_3 <= 52:
            continue
        if (u_dec * 10) % 10 == 0:
            continue

        ans_s = str(u_dec).replace('.', ',')
        if len(ans_s) <= 4:
            break

    vec_expr_tex = '\\overrightarrow{AB} %s \\overrightarrow{AC}' % op

    noidungcauhoi = (
        'Trong không gian $Oxyz$, cho ba điểm $A(%s; %s; %s)$, $B(%s; %s; %s)$, $C(%s; %s; %s)$. '
        'Độ dài của vectơ $\\vec{u} = %s$ bằng bao nhiêu? (làm tròn kết quả đến hàng phần mười).\n'
        % (A[0], A[1], A[2], B[0], B[1], B[2], C[0], C[1], C[2], vec_expr_tex)
    )

    loigiai = (
        'Ta có $\\overrightarrow{AB} = (%s; %s; %s)$, $\\overrightarrow{AC} = (%s; %s; %s)$.\\\\\n'
        'Suy ra $\\vec{u} = %s = (%s; %s; %s)$.\\\\\n'
        'Do đó $|\\vec{u}| = \\sqrt{(%s)^2 + (%s)^2 + (%s)^2} = \\sqrt{%s + %s + %s} = \\sqrt{%s} \\approx %s$.'
    ) % (
        AB[0], AB[1], AB[2], AC[0], AC[1], AC[2],
        vec_expr_tex, u[0], u[1], u[2],
        u[0], u[1], u[2], u[0] ** 2, u[1] ** 2, u[2] ** 2, u_sq, ans_s
    )

    dapan = ' \\shortans[0]{$%s$} ' % ans_s

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
