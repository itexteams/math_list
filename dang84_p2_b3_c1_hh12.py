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


def bt_dang84_p2_b3_c1_hh12(self):
    # Chọn kích thước hình hộp (a, b, c) theo bộ ba Pytago a^2 + c^2 = b^2 để EB = b*sqrt(2) và góc (EA, EB) = 45 độ
    pyth_pool = [
        (4, 5, 3), (3, 5, 4),
        (6, 10, 8), (8, 10, 6),
        (5, 13, 12), (12, 13, 5),
        (9, 15, 12), (12, 15, 9),
        (8, 17, 15), (15, 17, 8),
    ]
    a, b, c = random.choice(pyth_pool)
    eb_sq = a * a + b * b + c * c
    eb_tex = '%s\\sqrt{2}' % b
    ea_sq = a * a + c * c

    # Random trạng thái đúng/sai cho 4 ý (đảm bảo 1 <= số ý đúng <= 3)
    valid_tf = [
        (tf_a, tf_b, tf_c, tf_d)
        for tf_a in (True, False)
        for tf_b in (True, False)
        for tf_c in (True, False)
        for tf_d in (True, False)
        if 1 <= (int(tf_a) + int(tf_b) + int(tf_c) + int(tf_d)) <= 3
    ]
    tf_a, tf_b, tf_c, tf_d = random.choice(valid_tf)

    # Ý a): Hai vectơ bằng nhau trên hình hộp OABC.EFGH
    true_vec_pairs = [
        ('\\overrightarrow{EH}', '\\overrightarrow{FG}'),
        ('\\overrightarrow{EF}', '\\overrightarrow{HG}'),
        ('\\overrightarrow{OA}', '\\overrightarrow{CB}'),
        ('\\overrightarrow{OE}', '\\overrightarrow{AF}'),
    ]
    false_vec_pairs = [
        ('\\overrightarrow{EH}', '\\overrightarrow{GF}'),
        ('\\overrightarrow{EF}', '\\overrightarrow{GH}'),
        ('\\overrightarrow{OA}', '\\overrightarrow{BC}'),
        ('\\overrightarrow{EH}', '\\overrightarrow{EF}'),
    ]
    if tf_a:
        v_left, v_right = random.choice(true_vec_pairs)
        lg_a = 'Từ hình vẽ ta thấy $%s = %s$ (cùng hướng và cùng độ dài). Vậy a) đúng.' % (v_left, v_right)
    else:
        v_left, v_right = random.choice(false_vec_pairs)
        lg_a = 'Từ hình vẽ ta thấy $%s \\neq %s$. Vậy a) sai.' % (v_left, v_right)
    stmt_a = '%s$%s = %s$' % ('\\True ' if tf_a else '  ', v_left, v_right)

    # Ý b): Quy tắc hình hộp
    if tf_b:
        rhs_b = '\\overrightarrow{OG}'
        lg_b = 'Áp dụng quy tắc hình hộp đối với hình hộp $OABC.EFGH$ ta có $\\overrightarrow{OA} + \\overrightarrow{OE} + \\overrightarrow{OC} = \\overrightarrow{OG}$. Vậy b) đúng.'
    else:
        rhs_b = random.choice(['\\overrightarrow{OF}', '\\overrightarrow{OH}', '\\overrightarrow{OB}'])
        lg_b = 'Áp dụng quy tắc hình hộp ta có $\\overrightarrow{OA} + \\overrightarrow{OE} + \\overrightarrow{OC} = \\overrightarrow{OG} \\neq %s$. Vậy b) sai.' % rhs_b
    stmt_b = '%s$\\overrightarrow{OA} + \\overrightarrow{OE} + \\overrightarrow{OC} = %s$' % (
        '\\True ' if tf_b else '  ', rhs_b
    )

    # Ý c): Độ dài đoạn thẳng EB
    if tf_c:
        eb_given_tex = eb_tex
    else:
        eb_given_tex = random.choice([
            str(eb_sq),
            str(b),
            '%s\\sqrt{3}' % b,
        ])
    stmt_c = '%sĐộ dài $EB$ bằng $%s$' % ('\\True ' if tf_c else '  ', eb_given_tex)

    # Ý d): Góc giữa hai vectơ EA và EB
    if tf_d:
        ang_given = 45
    else:
        ang_given = random.choice([30, 60])
    stmt_d = '%sGóc giữa hai vectơ $\\overrightarrow{EA}$ và $\\overrightarrow{EB}$ bằng $%s^\\circ$' % (
        '\\True ' if tf_d else '  ', ang_given
    )

    list_1 = [stmt_d, stmt_a, stmt_b, stmt_c]

    # Hình vẽ TikZ cố định tọa độ điểm, đồng bộ nhãn tọa độ B(a; b; 0) và E(0; 0; c)
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (3.4,0);\n'
        '\\coordinate (C) at (1.0,1.2);\n'
        '\\coordinate (B) at (4.4,1.2);\n'
        '\\coordinate (E) at (0,2.1);\n'
        '\\coordinate (F) at (3.4,2.1);\n'
        '\\coordinate (H) at (1.0,3.3);\n'
        '\\coordinate (G) at (4.4,3.3);\n'
        '\\draw[line width=1pt, ->] (A)--(4.6,0) node[below] {$x$};\n'
        '\\draw[line width=1pt, ->] (E)--(0,3.1) node[left] {$z$};\n'
        '\\draw[line width=1pt, dashed] (O)--(C);\n'
        '\\draw[line width=1pt, dashed, ->] (C)--(1.45,1.74) node[right] {$y$};\n'
        '\\draw[line width=1pt, dashed] (C)--(B) (C)--(H);\n'
        '\\draw[line width=1pt] (O)--(A)--(B)--(G)--(F)--(E)--(O);\n'
        '\\draw[line width=1pt] (E)--(H)--(G) (F)--(A) (F)--(G);\n'
        '\\fill (O) circle (1pt) node[below=2pt] {$O(0;0;0)$};\n'
        '\\fill (A) circle (1pt) node[below] {$A$};\n'
        '\\fill (B) circle (1pt) node[right] {$B(%s;%s;0)$};\n'
        '\\fill (C) circle (1pt) node[left] {$C$};\n'
        '\\fill (E) circle (1pt) node[left] {$E(0;0;%s)$};\n'
        '\\fill (F) circle (1pt) node[below right] {$F$};\n'
        '\\fill (H) circle (1pt) node[above left] {$H$};\n'
        '\\fill (G) circle (1pt) node[above right] {$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a, b, c)
    )

    noidungcauhoi = (
        'Trong hệ trục tọa độ $Oxyz$, cho hình hộp chữ nhật $OABC.EFGH$ (xem hình vẽ). '
        'Biết $O(0;0;0)$, $B(%s;%s;0)$ và $E(0;0;%s)$. Khi đó:\n'
        '%s\n'
        % (a, b, c, hinh_ve)
    )

    loigiai = (
        'a) %s\\\\\n'
        'b) %s\\\\\n'
        'c) Ta có $\\overrightarrow{EB} = (%s; %s; -%s)$, suy ra $EB = \\sqrt{(%s - 0)^2 + (%s - 0)^2 + (0 - %s)^2} = \\sqrt{%s} = %s$. Vậy c) %s.\\\\\n'
        'd) Vì $A$ là hình chiếu của $B(%s;%s;0)$ lên $Ox$ nên $A(%s;0;0)$, suy ra $\\overrightarrow{EA} = (%s; 0; -%s)$ và $\\overrightarrow{EB} = (%s; %s; -%s)$.\\\\\n'
        'Ta có:\n'
        '$$\\cos\\left(\\overrightarrow{EA}, \\overrightarrow{EB}\\right) = \\dfrac{%s \\cdot %s + 0 \\cdot %s + (-%s) \\cdot (-%s)}{\\sqrt{%s^2 + 0^2 + (-%s)^2}\\cdot\\sqrt{%s^2 + %s^2 + (-%s)^2}} '
        '= \\dfrac{%s}{%s \\cdot %s} = \\dfrac{\\sqrt{2}}{2}.$$\n'
        'Suy ra $\\left(\\overrightarrow{EA}, \\overrightarrow{EB}\\right) = 45^\\circ$. Vậy d) %s.'
    ) % (
        lg_a,
        lg_b,
        a, b, c, a, b, c, eb_sq, eb_tex, 'đúng' if tf_c else 'sai',
        a, b, a, a, c, a, b, c,
        a, a, b, c, c, a, c, a, b, c,
        ea_sq, b, eb_tex,
        'đúng' if tf_d else 'sai'
    )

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
