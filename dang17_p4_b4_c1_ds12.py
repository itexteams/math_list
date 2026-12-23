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


def bt_dang17_p4_b4_c1_ds12(self):
    # Xây dựng hàm y = a_s*x + q + a_s*k^2 / (x - x0) để điểm cực trị (x0 - k; y1), (x0 + k; y2) luôn nguyên
    a_s = random.choice([1, 1, -1])
    x0 = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
    q = random.choice([-3, -2, -1, 0, 1, 2, 3])
    k = random.choice([1, 1, 2, 3])

    num_poly = sp.expand((a_s * x + q) * (x - x0) + a_s * (k ** 2))
    den_poly = x - x0
    deriv_num = sp.expand(a_s * (x - x0) ** 2 - a_s * (k ** 2))

    x1 = x0 - k
    x2 = x0 + k
    y1 = a_s * x1 + q - a_s * k
    y2 = a_s * x2 + q + a_s * k

    num_tex = latex(num_poly)
    den_tex = latex(den_poly)
    fn_tex = "\\dfrac{%s}{%s}" % (num_tex, den_tex)
    deriv_num_tex = latex(deriv_num)

    if a_s == 1:
        tab_line = "\\tkzTabLine{,+,0,-,d,-,0,+,}"
        tab_var = "\\tkzTabVar{-/$-\\infty$,+/$%s$,-D+/$-\\infty$/$+\\infty$,-/$%s$,+/$+\\infty$}" % (y1, y2)
        ketluan = (
            "Từ bảng biến thiên suy ra hàm số đạt cực đại tại $x = %s$, giá trị cực đại $y_{\\text{CĐ}} = %s$ "
            "và đạt cực tiểu tại $x = %s$, giá trị cực tiểu $y_{\\text{CT}} = %s$.\\\\ \n"
            "Vậy đồ thị hàm số đã cho có hai điểm cực trị là $(%s; %s)$ và $(%s; %s)$."
        ) % (x1, y1, x2, y2, x1, y1, x2, y2)
    else:
        tab_line = "\\tkzTabLine{,-,0,+,d,+,0,-,}"
        tab_var = "\\tkzTabVar{+/$+\\infty$,-/$%s$,+D-/$+\\infty$/$-\\infty$,+/$%s$,-/$-\\infty$}" % (y1, y2)
        ketluan = (
            "Từ bảng biến thiên suy ra hàm số đạt cực tiểu tại $x = %s$, giá trị cực tiểu $y_{\\text{CT}} = %s$ "
            "và đạt cực đại tại $x = %s$, giá trị cực đại $y_{\\text{CĐ}} = %s$.\\\\ \n"
            "Vậy đồ thị hàm số đã cho có hai điểm cực trị là $(%s; %s)$ và $(%s; %s)$."
        ) % (x1, y1, x2, y2, x1, y1, x2, y2)

    noidungcauhoi = "Cho hàm số $y = %s$. Tìm tọa độ các điểm cực trị của đồ thị hàm số.\n" % fn_tex

    loigiai = (
        "Tập xác định: $D = \\mathbb{R} \\setminus \\left\\{%s\\right\\}$.\\\\ \n"
        "Ta có đạo hàm: $y' = \\dfrac{%s}{(%s)^2}$.\\\\ \n"
        "Cho $y' = 0 \\Leftrightarrow %s = 0 \\Leftrightarrow x = %s$ hoặc $x = %s$.\\\\ \n"
        "Thay vào hàm số ta được $y(%s) = %s$ và $y(%s) = %s$.\\\\ \n"
        "Bảng biến thiên:\n"
        "\\begin{center}\n"
        "\\begin{tikzpicture}\n"
        "\\tkzTabInit[espcl=2.2,lgt=1.5]\n"
        "{$x$/1,$y'$/0.8,$y$/2.2}\n"
        "{$-\\infty$,$%s$,$%s$,$%s$,$+\\infty$}\n"
        "%s\n"
        "%s\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
        "%s"
    ) % (
        x0,
        deriv_num_tex, den_tex,
        deriv_num_tex, x1, x2,
        x1, y1, x2, y2,
        x1, x0, x2,
        tab_line, tab_var,
        ketluan,
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
