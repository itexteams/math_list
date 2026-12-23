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


def bt_dang84_p3_b2_c1_ds12(self):
    # Random hệ số chi phí C(x) = c0 + c1*x và giá bán p(x) = p0 - k*x sao cho x0 và L_max là số nguyên đẹp
    k_choices = [
        (Rational(1, 10), "0,1", "0,2"),
        (Rational(1, 5), "0,2", "0,4"),
        (Rational(1, 2), "0,5", "1"),
        (Rational(1, 20), "0,05", "0,1"),
    ]
    k_rat, k_tex, two_k_tex = random.choice(k_choices)

    while True:
        x0 = random.choice([150, 200, 250, 300, 350, 400, 450, 500, 600, 750, 800])
        c1 = random.choice([30, 40, 50, 60, 70, 80, 90, 100])
        c0 = random.choice([500, 800, 1000, 1200, 1500, 2000])
        dp = int(2 * k_rat * x0)
        p0 = c1 + dp
        L_max_rat = k_rat * (x0 ** 2) - c0
        if p0 <= 700 and L_max_rat.is_Integer and L_max_rat > 0:
            break

    L_max = int(L_max_rat)
    two_k_x_tex = "%sx" % two_k_tex if two_k_tex != "1" else "x"

    noidungcauhoi = (
        "Một hộ kinh doanh sản xuất một loại sản phẩm, khi sản xuất $x$ sản phẩm thì tổng chi phí sản xuất "
        "là $C(x) = %s + %sx$ (nghìn đồng) và giá bán mỗi sản phẩm là $p(x) = %s - %sx$ (nghìn đồng). "
        "Giả sử toàn bộ sản phẩm sản xuất ra đều được bán hết. "
        "Hỏi hộ kinh doanh đó cần sản xuất bao nhiêu sản phẩm để lợi nhuận thu được là lớn nhất?\n"
    ) % (c0, c1, p0, k_tex)

    loigiai = (
        "Tổng doanh thu khi bán hết $x$ sản phẩm là:\\\\ \n"
        "$R(x) = x \\cdot p(x) = x(%s - %sx) = -%sx^2 + %sx$ (nghìn đồng).\\\\ \n"
        "Hàm lợi nhuận thu được khi sản xuất và bán hết $x$ sản phẩm là:\\\\ \n"
        "$L(x) = R(x) - C(x) = (-%sx^2 + %sx) - (%s + %sx) = -%sx^2 + %sx - %s$ (nghìn đồng), với $x > 0$.\\\\ \n"
        "Xét hàm số $L(x) = -%sx^2 + %sx - %s$ trên khoảng $(0; +\\infty)$, ta có:\\\\ \n"
        "$L'(x) = -%s + %s$.\\\\ \n"
        "Cho $L'(x) = 0 \\Leftrightarrow -%s + %s = 0 \\Leftrightarrow x = %s$.\\\\ \n"
        "Bảng biến thiên của hàm số $L(x)$ trên khoảng $(0; +\\infty)$:\\\\ \n"
        "\\begin{center}\n"
        "\\begin{tikzpicture}\n"
        "\\tkzTabInit[espcl=2.8,lgt=1.5]\n"
        "{$x$/1,$L'(x)$/0.8,$L(x)$/2.2}\n"
        "{$0$,$%s$,$+\\infty$}\n"
        "\\tkzTabLine{,+,0,-,}\n"
        "\\tkzTabVar{-/$-%s$,+/$%s$,-/$-\\infty$}\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
        "Từ bảng biến thiên ta thấy hàm số $L(x)$ đạt giá trị lớn nhất trên khoảng $(0; +\\infty)$ tại $x = %s$ (với $L(%s) = %s$ nghìn đồng).\\\\ \n"
        "Vậy hộ kinh doanh cần sản xuất $%s$ sản phẩm để lợi nhuận thu được là lớn nhất."
    ) % (
        p0, k_tex, k_tex, p0,
        k_tex, p0, c0, c1, k_tex, dp, c0,
        k_tex, dp, c0,
        two_k_x_tex, dp,
        two_k_x_tex, dp, x0,
        x0, c0, L_max,
        x0, x0, L_max, x0,
    )

    dapan = ' \\shortans[0]{$%s$} ' % x0

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
