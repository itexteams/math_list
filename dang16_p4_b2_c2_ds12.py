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


def bt_dang16_p4_b2_c2_ds12(self):
    n_days = 30
    while True:
        a0 = random.choice([20, 30, 40, 50, 60])
        h = random.choice([20, 30, 40, 50, 60])
        f0 = randint(2, 8)
        f1 = randint(5, 12)
        f2 = randint(5, 12)
        f3 = randint(2, 7)
        f4 = n_days - (f0 + f1 + f2 + f3)
        if not (1 <= f4 <= 6):
            continue
        if f1 + f2 < 14:
            continue

        bounds = [a0 + i * h for i in range(6)]
        mids = [a0 + i * h + h // 2 for i in range(5)]
        freqs = [f0, f1, f2, f3, f4]

        sum_fx = sum(f * m for f, m in zip(freqs, mids))
        sum_fx2 = sum(f * (m ** 2) for f, m in zip(freqs, mids))
        if sum_fx % n_days == 0 and sum_fx2 % n_days == 0:
            x_bar = sum_fx // n_days
            x2_bar = sum_fx2 // n_days
            var = x2_bar - x_bar ** 2
            if var > 0:
                break

    s_exact = sp.sqrt(var)
    s_latex = sp.latex(s_exact)
    if s_latex == '\\sqrt{%s}' % var:
        s_step = '\\sqrt{%s}' % var
    else:
        s_step = '\\sqrt{%s} = %s' % (var, s_latex)

    noidungcauhoi = (
        'Một bác tài xế thống kê lại độ dài quãng đường (đơn vị: km) bác đã lái xe mỗi ngày trong một tháng ở bảng sau:\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|c|c|}\n'
        '\\hline\n'
        '\\begin{tabular}{@{}c@{}}Độ dài quãng\\\\ đường (km)\\end{tabular} & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ \\\\ \n'
        '\\hline\n'
        'Số ngày & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Tính phương sai và độ lệch chuẩn của mẫu số liệu ghép nhóm trên.'
    ) % (
        bounds[0], bounds[1], bounds[1], bounds[2], bounds[2], bounds[3], bounds[3], bounds[4], bounds[4], bounds[5],
        freqs[0], freqs[1], freqs[2], freqs[3], freqs[4]
    )

    loigiai = (
        'Cỡ mẫu của mẫu số liệu là $n = %s + %s + %s + %s + %s = %s$.\\\\ \n'
        'Chọn giá trị đại diện cho mỗi nhóm là trung điểm của nhóm đó, ta lần lượt được: $%s; %s; %s; %s; %s$.\\\\ \n'
        'Số trung bình của mẫu số liệu ghép nhóm là:\\\\ \n'
        '$$\\overline{x} = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = %s.$$ \n'
        'Trung bình cộng của bình phương các giá trị đại diện là:\\\\ \n'
        '$$\\overline{x^2} = \\dfrac{%s \\cdot %s^2 + %s \\cdot %s^2 + %s \\cdot %s^2 + %s \\cdot %s^2 + %s \\cdot %s^2}{%s} = %s.$$ \n'
        '- Phương sai của mẫu số liệu ghép nhóm là: $s^2 = \\overline{x^2} - (\\overline{x})^2 = %s - %s^2 = %s$.\\\\ \n'
        '- Độ lệch chuẩn của mẫu số liệu ghép nhóm là: $s = \\sqrt{s^2} = %s$.'
    ) % (
        freqs[0], freqs[1], freqs[2], freqs[3], freqs[4], n_days,
        mids[0], mids[1], mids[2], mids[3], mids[4],
        freqs[0], mids[0], freqs[1], mids[1], freqs[2], mids[2], freqs[3], mids[3], freqs[4], mids[4], n_days, x_bar,
        freqs[0], mids[0], freqs[1], mids[1], freqs[2], mids[2], freqs[3], mids[3], freqs[4], mids[4], n_days, x2_bar,
        x2_bar, x_bar, var,
        s_step
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
