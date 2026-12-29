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


def bt_dang10_p1_b2_c4_ds11(self):
            # Khai báo biến
            x = symbols('x')

            # Chọn x0 nguyên âm và k_sq > 0 sao cho x0^2 - d = k_sq^2 là số chính phương dương
            x0 = random.choice([-5, -4, -3, -2])
            k_sq = random.choice([k for k in [1, 2, 3, 4] if k < abs(x0)])
            d = x0**2 - k_sq**2

            a = random.randint(2, 5)
            b = random.randint(1, 3)
            c = random.randint(2, 6)
            e = random.randint(1, 3)
            f = random.choice([val for val in range(1, 11) if e * x0 + val != 0])

            # Tính giá trị giới hạn chính xác
            val_abs = abs(x0 + b)
            val_tu = a * val_abs - c * k_sq
            val_mau = e * x0 + f
            ket_qua = Rational(val_tu, val_mau)
            mau_expr = e * x + f

            # Tạo các phương án nhiễu phân biệt hoàn toàn với ket_qua
            candidates = [
                ket_qua + 1,
                ket_qua - 1,
                -ket_qua,
                ket_qua * 2,
                ket_qua + Rational(1, abs(val_mau)),
                ket_qua - Rational(1, abs(val_mau)),
                Rational(a * val_abs + c * k_sq, val_mau),
                ket_qua + 2,
            ]
            wrong_vals = []
            for v in candidates:
                if v != ket_qua and v not in wrong_vals:
                    wrong_vals.append(v)
            das1_val, das2_val, das3_val = random.sample(wrong_vals, 3)

            da = '$%s$' % latex(ket_qua)
            das1 = '$%s$' % latex(das1_val)
            das2 = '$%s$' % latex(das2_val)
            das3 = '$%s$' % latex(das3_val)

            # Nội dung câu hỏi
            noidungcauhoi = (
                'Giới hạn $\\lim\\limits_{x \\to %s} \\dfrac{%s|x + %s| - %s\\sqrt{x^2 - %s}}{%s}$ bằng \n'
                % (latex(x0), latex(a), latex(b), latex(c), latex(d), latex(mau_expr))
            )

            # Các đáp án
            da_d = '\\True ' + str(da)
            da_s1 = str(das1)
            da_s2 = str(das2)
            da_s3 = str(das3)

            # Đưa các đáp án vào 1 danh sách và xáo trộn ngẫu nhiên
            list_1 = [da_d, da_s1, da_s2, da_s3]
            random.shuffle(list_1)

            # Nội dung lời giải chi tiết
            loigiai = (
                'Hàm số xác định tại $x = %s$ nên thay $x = %s$ vào biểu thức, ta có:\\\\ \n'
                '$\\lim\\limits_{x \\to %s} \\dfrac{%s|x + %s| - %s\\sqrt{x^2 - %s}}{%s} = '
                '\\dfrac{%s \\cdot |%s + %s| - %s\\sqrt{(%s)^2 - %s}}{%s \\cdot (%s) + %s} = '
                '\\dfrac{%s - %s}{%s} = %s$.'
                % (
                    latex(x0), latex(x0),
                    latex(x0), latex(a), latex(b), latex(c), latex(d), latex(mau_expr),
                    latex(a), latex(x0), latex(b), latex(c), latex(x0), latex(d), latex(e), latex(x0), latex(f),
                    latex(a * val_abs), latex(c * k_sq), latex(val_mau), latex(ket_qua),
                )
            )

            # Xuất câu trắc nghiệm
            content = ('\\begin{minipage}{\\textwidth} \n'
                '\\begin{ex}\n'+ str(noidungcauhoi)+
                '\\choice \n'
                '{'+str(list_1[1])+'}\n'
                '{'+str(list_1[2])+'}\n'
                '{'+str(list_1[3])+'}\n'
                '{'+str(list_1[0])+'}\n'
                '\\loigiai{'+str(loigiai)+'}\n'
                '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
            return content

