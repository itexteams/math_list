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


def bt_dang26_p3_b3_c1_hh12(self):
    def fmt_pt(pt):
        return '(%s;%s;%s)' % (str(pt[0]), str(pt[1]), str(pt[2]))

    def fmt_paren(n):
        if n < 0:
            return '(%s)' % str(n)
        return str(n)

    # Random tỉ lệ diện tích S_MAB = p * S_MBC = q * S_MCA và điểm M nguyên trong tam giác ABC
    p, q = random.choice([(2, 3), (2, 3), (3, 4), (2, 5), (3, 5)])
    w_C = (p * q) // math.gcd(p, q)
    w_A = w_C // p
    w_B = w_C // q
    W = w_A + w_B + w_C

    a_m = randint(-5, 5)
    b_m = randint(-5, 5)
    c_m = randint(-5, 5)
    M = (a_m, b_m, c_m)

    # Sinh u, v không cùng phương để A = M + p*u, B = M + q*v, C = M - (u + v) luôn nguyên và M nằm trong ABC
    while True:
        ux, uy, uz = randint(-2, 2), randint(-2, 2), randint(-2, 2)
        vx, vy, vz = randint(-2, 2), randint(-2, 2), randint(-2, 2)
        cross = (uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx)
        if cross != (0, 0, 0):
            break

    A = (a_m + p * ux, b_m + p * uy, c_m + p * uz)
    B = (a_m + q * vx, b_m + q * vy, c_m + q * vz)
    C = (a_m - ux - vx, b_m - uy - vy, c_m - uz - vz)

    kq = a_m + b_m + c_m

    num_x = w_A * A[0] + w_B * B[0] + w_C * C[0]
    num_y = w_A * A[1] + w_B * B[1] + w_C * C[1]
    num_z = w_A * A[2] + w_B * B[2] + w_C * C[2]

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Trong không gian $Oxyz$, tam giác $ABC$ có các đỉnh $A%s$, $B%s$ và $C%s$. '
        'Điểm $M(a;b;c)$ thuộc miền trong tam giác $ABC$ sao cho tam giác $MAB$ có diện tích bằng $%s$ lần diện tích tam giác $MBC$ và bằng $%s$ lần diện tích tam giác $MCA$. '
        'Tính $a + b + c$.\n'
        % (fmt_pt(A), fmt_pt(B), fmt_pt(C), str(p), str(q))
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Vì $S_{\\triangle MAB} = %s S_{\\triangle MBC} = %s S_{\\triangle MCA}$ nên đặt $S_{\\triangle MAB} = %s S_0$ ($S_0 > 0$), suy ra $S_{\\triangle MBC} = %s S_0$ và $S_{\\triangle MCA} = %s S_0$.\\\\\n'
        'Gọi $D$ là giao điểm của $AM$ và $BC$. Do $M$ nằm trong tam giác $ABC$ nên:\\\\\n'
        '$\\dfrac{DB}{DC} = \\dfrac{S_{\\triangle MAB}}{S_{\\triangle MAC}} = \\dfrac{%s}{%s} \\Rightarrow %s\\overrightarrow{DB} + %s\\overrightarrow{DC} = \\vec{0}$, '
        'và $\\dfrac{MA}{MD} = \\dfrac{S_{\\triangle MAB} + S_{\\triangle MAC}}{S_{\\triangle MBC}} = \\dfrac{%s + %s}{%s} = \\dfrac{%s}{%s}$.\\\\\n'
        'Từ đó suy ra hệ thức tâm tỉ cự:\\\\\n'
        '$%s\\overrightarrow{MA} + %s\\overrightarrow{MB} + %s\\overrightarrow{MC} = \\vec{0}$.\\\\\n'
        'Do đó tọa độ điểm $M(a;b;c)$ là:\\\\\n'
        '$\\begin{cases} '
        'a = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = \\dfrac{%s}{%s} = %s \\\\ '
        'b = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = \\dfrac{%s}{%s} = %s \\\\ '
        'c = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = \\dfrac{%s}{%s} = %s '
        '\\end{cases}$.\\\\\n'
        'Suy ra $M%s$ hay $a = %s$, $b = %s$, $c = %s$.\\\\\n'
        'Vậy $a + b + c = %s + %s + %s = %s$.'
        % (
            str(p), str(q), str(w_C), str(w_A), str(w_B),
            str(w_C), str(w_B), str(w_B), str(w_C),
            str(w_C), str(w_B), str(w_A), str(w_C + w_B), str(w_A),
            str(w_A), str(w_B), str(w_C),
            str(w_A), fmt_paren(A[0]), str(w_B), fmt_paren(B[0]), str(w_C), fmt_paren(C[0]), str(W), str(num_x), str(W), str(a_m),
            str(w_A), fmt_paren(A[1]), str(w_B), fmt_paren(B[1]), str(w_C), fmt_paren(C[1]), str(W), str(num_y), str(W), str(b_m),
            str(w_A), fmt_paren(A[2]), str(w_B), fmt_paren(B[2]), str(w_C), fmt_paren(C[2]), str(W), str(num_z), str(W), str(c_m),
            fmt_pt(M), str(a_m), str(b_m), str(c_m),
            str(a_m), fmt_paren(b_m), fmt_paren(c_m), str(kq),
        )
    )

    # Xuất câu trắc nghiệm
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
