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


def bt_dang82_p3_b2_c1_ds12(self):
    # Random bộ (tỉ số k = dài/rộng, mô tả lời văn, chiều rộng tối ưu x0 nguyên) sao cho V nguyên đẹp
    cases = [
        (2, 'gấp đôi', 3),
        (2, 'gấp đôi', 6),
        (2, 'gấp đôi', 9),
        (3, 'gấp ba', 2),
        (3, 'gấp ba', 4),
        (3, 'gấp ba', 6),
        (3, 'gấp ba', 8),
        (4, 'gấp $4$ lần', 5),
        (5, 'gấp $5$ lần', 6),
    ]
    k_ratio, ratio_text, x0 = random.choice(cases)
    V = (k_ratio ** 2) * (x0 ** 3) // (k_ratio + 1)

    # Các hệ số trong S(x) = k*x^2 + coef_inv/x và S'(x) = 2*k*x - coef_inv/x^2
    coef_inv = Rational(2 * (k_ratio + 1) * V, k_ratio)
    s_min = 3 * k_ratio * (x0 ** 2)
    h_expr = latex(Rational(V, k_ratio))
    coef_inv_tex = latex(coef_inv)

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Một bể chứa nước dạng hình hộp chữ nhật không nắp có thể tích bằng $%s\\text{ m}^3$. '
        'Đáy bể là hình chữ nhật có chiều dài %s chiều rộng. '
        'Tính chiều rộng của đáy bể (theo đơn vị mét) để diện tích bề mặt của bể (bao gồm diện tích xung quanh và diện tích đáy) đạt giá trị nhỏ nhất.\n'
        % (str(V), ratio_text)
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % str(x0)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Gọi chiều rộng đáy bể là $x\\text{ (m)}$ ($x > 0$).\\\\\n'
        'Vì chiều dài đáy bể %s chiều rộng nên chiều dài đáy bể là $%sx\\text{ (m)}$.\\\\\n'
        'Diện tích đáy bể là $S_{\\text{đáy}} = x \\cdot %sx = %sx^2\\text{ (m}^2\\text{)}$.\\\\\n'
        'Gọi $h\\text{ (m)}$ là chiều cao của bể. Vì thể tích bể bằng $%s\\text{ m}^3$ nên ta có:\\\\\n'
        '$V = %sx^2 \\cdot h = %s \\Rightarrow h = \\dfrac{%s}{x^2}$.\\\\\n'
        'Diện tích bề mặt của bể (không nắp) gồm diện tích đáy và diện tích xung quanh là:\\\\\n'
        '$S(x) = %sx^2 + 2(x + %sx)h = %sx^2 + 2 \\cdot %sx \\cdot \\dfrac{%s}{x^2} = %sx^2 + \\dfrac{%s}{x}$, với $x > 0$.\\\\\n'
        'Xét hàm số $S(x) = %sx^2 + \\dfrac{%s}{x}$ trên khoảng $(0; +\\infty)$.\\\\\n'
        'Ta có đạo hàm:\\\\\n'
        '$S\'(x) = %sx - \\dfrac{%s}{x^2} = \\dfrac{%sx^3 - %s}{x^2}$.\\\\\n'
        'Cho $S\'(x) = 0 \\Leftrightarrow %sx^3 - %s = 0 \\Leftrightarrow x^3 = %s \\Leftrightarrow x = %s$ (thỏa mãn $x > 0$).\\\\\n'
        'Bảng biến thiên của $S(x)$ trên khoảng $(0; +\\infty)$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[espcl=2.8,lgt=1.5]\n'
        '{$x$/1,$S\'(x)$/0.8,$S(x)$/2.2}\n'
        '{$0$,$%s$,$+\\infty$}\n'
        '\\tkzTabLine{,-,0,+,}\n'
        '\\tkzTabVar{+/$+\\infty$,-/$%s$,+/$+\\infty$}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        'Từ bảng biến thiên ta thấy $S(x)$ đạt giá trị nhỏ nhất tại $x = %s$.\\\\\n'
        'Vậy chiều rộng của đáy bể cần chọn bằng $%s\\text{ m}$.'
        % (
            ratio_text, str(k_ratio),
            str(k_ratio), str(k_ratio),
            str(V),
            str(k_ratio), str(V), h_expr,
            str(k_ratio), str(k_ratio), str(k_ratio), str(k_ratio + 1), h_expr, str(k_ratio), coef_inv_tex,
            str(k_ratio), coef_inv_tex,
            str(2 * k_ratio), coef_inv_tex, str(2 * k_ratio), coef_inv_tex,
            str(2 * k_ratio), coef_inv_tex, str(x0 ** 3), str(x0),
            str(x0), str(s_min),
            str(x0), str(x0),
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
