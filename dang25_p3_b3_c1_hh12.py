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


def bt_dang25_p3_b3_c1_hh12(self):
    def fmt_paren(n):
        if n < 0:
            return '(%s)' % str(n)
        return str(n)

    # Random thời gian bay t1, t2 và bước dịch chuyển nguyên sao cho C có tọa độ nguyên
    while True:
        t1 = random.choice([3, 4, 4, 5, 6])
        t2 = random.choice([1, 2, 2, 3, 4, 5])
        if t1 != t2:
            break

    g = math.gcd(t1, t2)
    p = t1 // g
    q = t2 // g

    nonzero = [-4, -3, -2, 2, 3, 4]
    ux = random.choice(nonzero)
    uy = random.choice(nonzero)
    uz = random.choice([1, 2, 3])

    ax = randint(-4, 5)
    ay = randint(-4, 5)
    az = 0

    abx, aby, abz = p * ux, p * uy, p * uz
    bx, by, bz = ax + abx, ay + aby, az + abz

    bcx, bcy, bcz = q * ux, q * uy, q * uz
    x0, y0, z0 = bx + bcx, by + bcy, bz + bcz

    kq = x0 + y0 + z0
    ratio_tex = latex(Rational(t2, t1))

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Trong không gian $Oxyz$ (đơn vị đo kilômét), một thiết bị bay không người lái (drone) '
        'cất cánh từ điểm $A(%s;%s;%s)$ và bay thẳng đều đến điểm $B(%s;%s;%s)$ trong vòng $%s$ phút. '
        'Giữ nguyên vận tốc và hướng bay, sau $%s$ phút tiếp theo drone sẽ đến vị trí điểm $C(x_0;y_0;z_0)$. '
        'Tính giá trị của biểu thức $x_0 + y_0 + z_0$.\n'
        % (
            str(ax), str(ay), str(az),
            str(bx), str(by), str(bz),
            str(t1), str(t2),
        )
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Ta có $\\overrightarrow{AB} = (%s - %s;%s - %s;%s - %s) = (%s;%s;%s)$ và $\\overrightarrow{BC} = (x_0 - %s; y_0 - %s; z_0 - %s)$.\\\\\n'
        'Vì drone giữ nguyên vận tốc và hướng bay nên hai vectơ $\\overrightarrow{BC}$ và $\\overrightarrow{AB}$ cùng hướng với tỉ số độ dài bằng tỉ số thời gian bay:\\\\\n'
        '$\\overrightarrow{BC} = \\dfrac{%s}{%s}\\overrightarrow{AB} = %s \\cdot (%s;%s;%s) = (%s;%s;%s)$.\\\\\n'
        'Suy ra $\\begin{cases} x_0 - %s = %s \\\\ y_0 - %s = %s \\\\ z_0 - %s = %s \\end{cases} '
        '\\Leftrightarrow \\begin{cases} x_0 = %s \\\\ y_0 = %s \\\\ z_0 = %s \\end{cases}$, tức là $C(%s;%s;%s)$.\\\\\n'
        'Do đó $x_0 + y_0 + z_0 = %s + %s + %s = %s$.\\\\\n'
        'Vậy $x_0 + y_0 + z_0 = %s$.'
        % (
            str(bx), fmt_paren(ax), str(by), fmt_paren(ay), str(bz), fmt_paren(az),
            str(abx), str(aby), str(abz),
            fmt_paren(bx), fmt_paren(by), fmt_paren(bz),
            str(t2), str(t1), ratio_tex, str(abx), str(aby), str(abz), str(bcx), str(bcy), str(bcz),
            fmt_paren(bx), str(bcx), fmt_paren(by), str(bcy), fmt_paren(bz), str(bcz),
            str(x0), str(y0), str(z0), str(x0), str(y0), str(z0),
            str(x0), fmt_paren(y0), fmt_paren(z0), str(kq),
            str(kq),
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
