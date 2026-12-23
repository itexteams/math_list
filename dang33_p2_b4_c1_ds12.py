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


def bt_dang33_p2_b4_c1_ds12(self):
    # Random hàm phân thức y = (ax + b)/(cx + d) với c > 0, ad - bc != 0, x_TCD != y_TCN, x_TCD != 0, y_TCN != 0
    while True:
        a = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
        b = random.choice([-7, -6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7])
        c = random.choice([1, 1, 1, 2])
        d = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
        if a * d - b * c == 0:
            continue
        x_tcd = Rational(-d, c)
        y_tcn = Rational(a, c)
        if x_tcd != y_tcn and x_tcd != 0 and y_tcn != 0:
            break

    num_tex = latex(a * x + b)
    den_tex = latex(c * x + d)
    fn_tex = "\\dfrac{%s}{%s}" % (num_tex, den_tex)
    x_tcd_tex = latex(x_tcd)
    y_tcn_tex = latex(y_tcn)

    # Giới hạn khi x -> x_tcd^+ và x -> x_tcd^- (do c > 0)
    num_at_root = Rational(b * c - a * d, c)
    if num_at_root > 0:
        lim_right = "+\\infty"
        lim_left = "-\\infty"
    else:
        lim_right = "-\\infty"
        lim_left = "+\\infty"

    # Chọn tổ hợp Đúng/Sai sao cho 1 <= count_true <= 3
    valid_patterns = [
        (t1, t2, t3, t4)
        for t1 in (True, False)
        for t2 in (True, False)
        for t3 in (True, False)
        for t4 in (True, False)
        if 1 <= (t1 + t2 + t3 + t4) <= 3
    ]
    is_a, is_b, is_c, is_d = random.choice(valid_patterns)

    # Ý a) Tập xác định
    if is_a:
        stmt_a = "\\True Tập xác định của hàm số là $D = \\mathbb{R} \\setminus \\left\\{%s\\right\\}$" % x_tcd_tex
        kl_a = "đúng"
    else:
        stmt_a = "Tập xác định của hàm số là $D = \\mathbb{R}$"
        kl_a = "sai"

    # Ý b) Đường tiệm cận đứng
    fake_tcd = y_tcn
    if is_b:
        stmt_b = "\\True $(C)$ có đường tiệm cận đứng là đường thẳng $x = %s$" % x_tcd_tex
        kl_b = "đúng"
    else:
        stmt_b = "$(C)$ có đường tiệm cận đứng là đường thẳng $x = %s$" % latex(fake_tcd)
        kl_b = "sai"

    # Ý c) Tiệm cận ngang cắt trục tung
    fake_tcn = x_tcd
    if is_c:
        stmt_c = "\\True Tiệm cận ngang của $(C)$ cắt trục tung tại điểm $(0; %s)$" % y_tcn_tex
        kl_c = "đúng"
    else:
        stmt_c = "Tiệm cận ngang của $(C)$ cắt trục tung tại điểm $(0; %s)$" % latex(fake_tcn)
        kl_c = "sai"

    # Ý d) Tâm đối xứng
    if is_d:
        stmt_d = "\\True Tâm đối xứng của $(C)$ là điểm $I(%s; %s)$" % (x_tcd_tex, y_tcn_tex)
        kl_d = "đúng"
    else:
        stmt_d = "Tâm đối xứng của $(C)$ là điểm $I(%s; %s)$" % (y_tcn_tex, x_tcd_tex)
        kl_d = "sai"

    noidungcauhoi = "Cho hàm số $y = %s$ có đồ thị là $(C)$.\n" % fn_tex

    loigiai = (
        "a) Điều kiện xác định: $%s \\neq 0 \\Leftrightarrow x \\neq %s$.\\\\ \n"
        "Do đó tập xác định của hàm số là $D = \\mathbb{R} \\setminus \\left\\{%s\\right\\}$. Vậy mệnh đề a) %s.\\\\ \n"
        "b) Ta có $\\lim\\limits_{x \\to %s^+} y = %s$ và $\\lim\\limits_{x \\to %s^-} y = %s$.\\\\ \n"
        "Do đó đồ thị $(C)$ có đường tiệm cận đứng là đường thẳng $x = %s$. Vậy mệnh đề b) %s.\\\\ \n"
        "c) Ta có $\\lim\\limits_{x \\to +\\infty} y = \\lim\\limits_{x \\to -\\infty} y = %s$.\\\\ \n"
        "Do đó đồ thị $(C)$ có đường tiệm cận ngang là đường thẳng $y = %s$.\\\\ \n"
        "Đường thẳng $y = %s$ cắt trục tung $Oy$ ($x = 0$) tại điểm $(0; %s)$. Vậy mệnh đề c) %s.\\\\ \n"
        "d) Giao điểm của hai đường tiệm cận $x = %s$ và $y = %s$ là $I(%s; %s)$.\\\\ \n"
        "Do đó tâm đối xứng của đồ thị $(C)$ là $I(%s; %s)$. Vậy mệnh đề d) %s."
    ) % (
        den_tex, x_tcd_tex,
        x_tcd_tex, kl_a,
        x_tcd_tex, lim_right, x_tcd_tex, lim_left,
        x_tcd_tex, kl_b,
        y_tcn_tex,
        y_tcn_tex,
        y_tcn_tex, y_tcn_tex, kl_c,
        x_tcd_tex, y_tcn_tex, x_tcd_tex, y_tcn_tex,
        x_tcd_tex, y_tcn_tex, kl_d,
    )

    # Giữ thứ tự a, b, c, d khớp 1, 2, 3, 0 trong khung \choiceTFn
    list_1 = [stmt_d, stmt_a, stmt_b, stmt_c]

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
