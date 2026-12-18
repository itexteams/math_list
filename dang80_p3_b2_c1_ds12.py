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


def bt_dang80_p3_b2_c1_ds12(self):
    # Random độ dài cạnh đáy nhỏ tối ưu x_kq (nguyên) để L = 28 * x_kq chia hết cho 4 và cho nghiệm đẹp
    x_kq = randint(5, 25)
    L = 28 * x_kq
    S = Rational(L, 4)  # S = 7 * x_kq

    # Hệ số biểu thức h^2 = 14x^2 - 8Sx + S^2
    c_8S = 8 * S
    c_S2 = S ** 2
    # Hệ số biểu thức V'(x) = 26x(21x^2 - 10Sx + S^2) / (3*sqrt(14x^2 - 8Sx + S^2))
    c_10S = 10 * S
    x_other = Rational(S, 3)

    # Giá trị thể tích lớn nhất tại x = x_kq: V_max = (13 * x_kq^3 * sqrt(7)) / 3
    V_max_expr = Rational(13 * (x_kq ** 3), 3) * sp.sqrt(7)
    V_max_tex = latex(V_max_expr)

    # Hình vẽ TikZ cố định mô phỏng đúng hình chóp cụt tứ giác đều trong đề
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (3.3,0.25);\n'
        '\\coordinate (C) at (4.2,1.35);\n'
        '\\coordinate (D) at (0.9,1.1);\n'
        '\\coordinate (Ap) at (1.5,3.07);\n'
        '\\coordinate (Bp) at (2.6,3.15);\n'
        '\\coordinate (Cp) at (2.9,3.52);\n'
        '\\coordinate (Dp) at (1.8,3.43);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(Cp)--(Bp)--(Ap)--cycle;\n'
        '\\draw[line width=1pt] (B)--(Bp) (Ap)--(Dp)--(Cp);\n'
        '\\draw[line width=1pt, dashed] (A)--(D)--(C) (D)--(Dp);\n'
        '\\foreach \\p in {A,B,C,D,Ap,Bp,Cp,Dp} \\fill (\\p) circle (1pt);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
    )

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Từ đoạn dây thép thẳng dài $%s\\text{ cm}$, bạn Khuê dự định làm khung của một mô hình có dạng khối chóp cụt tứ giác đều với độ dài cạnh của đáy lớn gấp ba lần độ dài cạnh của đáy nhỏ. '
        'Đoạn dây thép này được sử dụng vừa đủ để làm tất cả $12$ cạnh của khung gồm: $4$ cạnh đáy lớn, $4$ cạnh đáy nhỏ và $4$ cạnh bên (tham khảo hình vẽ). '
        'Bạn Khuê cần chọn độ dài cạnh của đáy nhỏ bằng bao nhiêu xăng-ti-mét để thể tích mô hình khối chóp cụt đều lớn nhất (phần hao hụt ở các mối cắt và mối nối coi là không đáng kể)?\n'
        '%s'
        % (latex(L), tikz_code)
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % latex(x_kq)

    # Nội dung lời giải chi tiết (xét hàm và lập bảng biến thiên)
    loigiai = (
        'Gọi độ dài cạnh đáy nhỏ của khối chóp cụt tứ giác đều là $x\\text{ (cm)}$ ($x > 0$).\\\\\n'
        'Khi đó độ dài cạnh đáy lớn là $3x\\text{ (cm)}$. Gọi $y\\text{ (cm)}$ ($y > 0$) là độ dài mỗi cạnh bên của khung.\\\\\n'
        'Vì tổng độ dài $12$ cạnh bằng $%s\\text{ cm}$ nên ta có:\\\\\n'
        '$4x + 4 \\cdot 3x + 4y = %s \\Leftrightarrow 16x + 4y = %s \\Leftrightarrow y = %s - 4x$.\\\\\n'
        'Trong khối chóp cụt tứ giác đều, hình chiếu vuông góc của một cạnh bên lên mặt phẳng đáy lớn có độ dài bằng hiệu hai bán kính đường tròn ngoại tiếp hai đáy hình vuông, tức là $\\dfrac{3x\\sqrt{2} - x\\sqrt{2}}{2} = x\\sqrt{2}$.\\\\\n'
        'Để tồn tại chiều cao $h > 0$ của khối chóp cụt thì cạnh bên phải lớn hơn hình chiếu của nó lên mặt đáy:\\\\\n'
        '$y > x\\sqrt{2} \\Leftrightarrow %s - 4x > x\\sqrt{2} \\Leftrightarrow x < \\dfrac{%s}{4 + \\sqrt{2}}$.\\\\\n'
        'Do đó điều kiện của $x$ là $x \\in \\left(0; \\dfrac{%s}{4 + \\sqrt{2}}\\right)$.\\\\\n'
        'Chiều cao của khối chóp cụt tứ giác đều là:\\\\\n'
        '$h = \\sqrt{y^2 - (x\\sqrt{2})^2} = \\sqrt{(%s - 4x)^2 - 2x^2} = \\sqrt{14x^2 - %sx + %s}$.\\\\\n'
        'Diện tích đáy nhỏ là $B_1 = x^2$, diện tích đáy lớn là $B_2 = (3x)^2 = 9x^2$.\\\\\n'
        'Thể tích của khối chóp cụt tứ giác đều theo biến $x$ là:\\\\\n'
        '$V(x) = \\dfrac{1}{3}h\\left(B_1 + B_2 + \\sqrt{B_1 B_2}\\right) = \\dfrac{1}{3}\\left(x^2 + 9x^2 + \\sqrt{9x^4}\\right)\\sqrt{14x^2 - %sx + %s} = \\dfrac{13}{3}x^2\\sqrt{14x^2 - %sx + %s}$.\\\\\n'
        'Xét hàm số $V(x) = \\dfrac{13}{3}x^2\\sqrt{14x^2 - %sx + %s}$ trên khoảng $\\left(0; \\dfrac{%s}{4 + \\sqrt{2}}\\right)$.\\\\\n'
        'Ta có đạo hàm:\\\\\n'
        '$V\'(x) = \\dfrac{13}{3}\\left(2x\\sqrt{14x^2 - %sx + %s} + x^2 \\cdot \\dfrac{28x - %s}{2\\sqrt{14x^2 - %sx + %s}}\\right) = \\dfrac{13x\\left(42x^2 - %sx + %s\\right)}{3\\sqrt{14x^2 - %sx + %s}} = \\dfrac{26x\\left(21x^2 - %sx + %s\\right)}{3\\sqrt{14x^2 - %sx + %s}}$.\\\\\n'
        'Cho $V\'(x) = 0 \\Leftrightarrow 21x^2 - %sx + %s = 0$ (vì $x > 0$ và $14x^2 - %sx + %s > 0$) $\\Leftrightarrow \\left[\\begin{array}{l} x = %s \\\\ x = %s \\end{array}\\right.$.\\\\\n'
        'Vì $3 < 4 + \\sqrt{2} < 7$ nên $%s < \\dfrac{%s}{4 + \\sqrt{2}} < %s$, suy ra trên khoảng $\\left(0; \\dfrac{%s}{4 + \\sqrt{2}}\\right)$ phương trình $V\'(x) = 0$ có nghiệm duy nhất $x = %s$.\\\\\n'
        'Bảng biến thiên của hàm số $V(x)$ trên khoảng $\\left(0; \\dfrac{%s}{4 + \\sqrt{2}}\\right)$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[espcl=3,lgt=1.5]\n'
        '{$x$/1.3,$V\'(x)$/0.8,$V(x)$/2.4}\n'
        '{$0$,$%s$,$\\dfrac{%s}{4+\\sqrt{2}}$}\n'
        '\\tkzTabLine{,+,0,-,}\n'
        '\\tkzTabVar{-/$0$,+/$%s$,-/$0$}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        'Từ bảng biến thiên ta thấy hàm số $V(x)$ đạt giá trị lớn nhất tại $x = %s$.\\\\\n'
        'Vậy bạn Khuê cần chọn độ dài cạnh của đáy nhỏ bằng $%s\\text{ cm}$.'
        % (
            latex(L), latex(L), latex(L), latex(S),
            latex(S), latex(S), latex(S),
            latex(S), latex(c_8S), latex(c_S2),
            latex(c_8S), latex(c_S2), latex(c_8S), latex(c_S2),
            latex(c_8S), latex(c_S2), latex(S),
            latex(c_8S), latex(c_S2), latex(c_8S), latex(c_8S), latex(c_S2),
            latex(2 * c_10S), latex(2 * c_S2), latex(c_8S), latex(c_S2),
            latex(c_10S), latex(c_S2), latex(c_8S), latex(c_S2),
            latex(c_10S), latex(c_S2), latex(c_8S), latex(c_S2),
            latex(x_kq), latex(x_other),
            latex(x_kq), latex(S), latex(x_other), latex(S), latex(x_kq),
            latex(S),
            latex(x_kq), latex(S), V_max_tex,
            latex(x_kq), latex(x_kq),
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
