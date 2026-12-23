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


def bt_dang28_p3_b3_c1_hh12(self):
    # Random tham số sao cho 3 điểm neo A(0; 2k; z0), B(k*sqrt(3); -k; z0), C(-k*sqrt(3); -k; z0) đối xứng quanh Oz
    # và kết quả làm tròn hàng phần mười rõ ràng, không nằm sát ranh giới .x5
    while True:
        k = random.choice([1, 1, 2, 3])
        z_sq = random.choice([5, 6, 7, 10, 11, 13, 14, 15, 4, 9])
        W = random.choice([24, 30, 36, 42, 45, 48, 54, 60])

        z0_sym = sp.sqrt(z_sq)
        len_sym = sp.sqrt(4 * k * k + z_sq)
        F_sym = sp.simplify(Rational(W, 3) * len_sym / z0_sym)
        F_dec = Decimal(str(sp.N(F_sym, 25)))
        kq = F_dec.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

        frac_10x = abs(float(F_dec * 10 - int(F_dec * 10)))
        if kq != kq.quantize(Decimal('1')) and not (0.45 <= frac_10x <= 0.55):
            break

    yA = 2 * k
    Bx_tex = latex(k * sqrt(3))
    By_tex = -k
    Cx_tex = latex(-k * sqrt(3))
    Cy_tex = -k
    z0_tex = latex(z0_sym)
    len_tex = latex(len_sym)
    F_tex = latex(F_sym)
    c_tex = latex(sp.simplify(Rational(W, 3) / z0_sym))
    kq_str = str(kq).replace('.', ',')

    tikz_hinh = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (I) at (0,0);\n"
        "\\coordinate (A) at (1.85,2.92);\n"
        "\\coordinate (B) at (-1.0,2.55);\n"
        "\\coordinate (C) at (-1.75,2.98);\n"
        "\\filldraw[fill=black!12, draw=black, line width=1pt] (-3.6,2.2)--(2.6,2.2)--(3.8,3.6)--(-2.4,3.6)--cycle;\n"
        "\\draw[line width=0.9pt, dashed] (I)--(-1.8,-0.75) node[left] {$x$};\n"
        "\\draw[line width=0.9pt, dashed] (I)--(2.1,0) node[right] {$y$};\n"
        "\\draw[line width=0.9pt, dashed] (I)--(0,4.15) node[right] {$z$};\n"
        "\\draw[line width=1pt] (I)--(A);\n"
        "\\draw[line width=1pt] (I)--(B);\n"
        "\\draw[line width=1pt] (I)--(C);\n"
        "\\draw[line width=1.2pt, ->] (I)--(0.95,1.5) node[right=2pt] {$\\vec{F_1}$};\n"
        "\\draw[line width=1.2pt, ->] (I)--(-0.72,1.84) node[right=1pt] {$\\vec{F_2}$};\n"
        "\\draw[line width=1.2pt, ->] (I)--(-0.92,1.56) node[left=2pt] {$\\vec{F_3}$};\n"
        "\\draw[line width=0.8pt] (A) circle (0.08); \\fill (1.85,3.03) circle (1.5pt) node[above right] {$A$};\n"
        "\\draw[line width=0.8pt] (B) circle (0.08); \\fill (-1.0,2.66) circle (1.5pt) node[above left] {$B$};\n"
        "\\draw[line width=0.8pt] (C) circle (0.08); \\fill (-1.75,3.09) circle (1.5pt) node[above left] {$C$};\n"
        "\\draw[line width=0.9pt] (-0.04,-0.09)--(-0.04,-0.48) (0.04,-0.09)--(0.04,-0.48);\n"
        "\\draw[line width=0.9pt] (-0.45,-0.58)..controls(-0.15,-0.48) and (0.15,-0.48)..(0.45,-0.58);\n"
        "\\draw[line width=0.9pt] (-0.45,-0.58)--(-0.78,-1.08) (0.45,-0.58)--(0.78,-1.08);\n"
        "\\draw[line width=0.8pt] (-0.2,-0.5)--(-0.36,-0.97) (0.2,-0.5)--(0.36,-0.97);\n"
        "\\draw[line width=0.8pt] (-0.61,-0.83)--(0.61,-0.83);\n"
        "\\draw[line width=1pt] (0,-1.08) ellipse (0.78 and 0.14);\n"
        "\\draw[line width=0.8pt] (-0.18,-0.95)..controls(-0.2,-1.14) and (0.2,-1.14)..(0.18,-0.95);\n"
        "\\draw[line width=1.4pt, ->] (0,-0.55)--(0,-1.78) node[right=2pt] {$\\vec{P}$};\n"
        "\\filldraw[fill=black!20, draw=black, line width=1pt] (I) circle (0.09);\n"
        "\\node[above right=4pt] at (I) {$I$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    )

    noidungcauhoi = (
        "Trong không gian với hệ trục tọa độ $Oxyz$, một chiếc đèn trang trí có trọng lượng $%s\\text{ N}$ "
        "được treo cố định tại vị trí $I(0; 0; 0)$ bằng ba sợi dây cáp không dãn $IA, IB, IC$ có cùng chiều dài, "
        "với các điểm neo trên trần nhà lần lượt là $A(0; %s; %s)$, $B(%s; %s; %s)$ và $C(%s; %s; %s)$. "
        "Biết rằng các lực căng $\\vec{F_1}, \\vec{F_2}, \\vec{F_3}$ trên ba sợi dây cáp có độ lớn bằng nhau "
        "và hướng dọc theo các vectơ $\\overrightarrow{IA}, \\overrightarrow{IB}, \\overrightarrow{IC}$. "
        "Tính độ lớn lực căng (đơn vị: $\\text{N}$) của mỗi sợi dây cáp (làm tròn kết quả đến hàng phần mười).\n"
        "%s"
    ) % (W, yA, z0_tex, Bx_tex, By_tex, z0_tex, Cx_tex, Cy_tex, z0_tex, tikz_hinh)

    loigiai = (
        "Ta có $\\overrightarrow{IA} = (0; %s; %s)$, $\\overrightarrow{IB} = (%s; %s; %s)$ và "
        "$\\overrightarrow{IC} = (%s; %s; %s)$.\\\\ \n"
        "Chiều dài mỗi sợi dây cáp là: $IA = IB = IC = \\sqrt{0^2 + %s^2 + (%s)^2} = %s$.\\\\ \n"
        "Vì ba lực căng có độ lớn bằng nhau và hướng dọc theo các vectơ $\\overrightarrow{IA}, \\overrightarrow{IB}, \\overrightarrow{IC}$ nên:\\\\ \n"
        "$\\vec{F_1} = c\\overrightarrow{IA}$, $\\vec{F_2} = c\\overrightarrow{IB}$, $\\vec{F_3} = c\\overrightarrow{IC}$ (với $c > 0$).\\\\ \n"
        "Trọng lực tác dụng lên chiếc đèn là $\\vec{P} = (0; 0; -%s)$.\\\\ \n"
        "Khi đèn ở trạng thái cân bằng, ta có $\\vec{F_1} + \\vec{F_2} + \\vec{F_3} + \\vec{P} = \\vec{0}$, tức là:\\\\ \n"
        "$c(\\overrightarrow{IA} + \\overrightarrow{IB} + \\overrightarrow{IC}) = -\\vec{P}$.\\\\ \n"
        "Ta có $\\overrightarrow{IA} + \\overrightarrow{IB} + \\overrightarrow{IC} = (0; 0; 3 \\cdot %s)$, suy ra:\n"
        "$c(0; 0; 3 \\cdot %s) = (0; 0; %s) \\Rightarrow c = \\dfrac{%s}{3 \\cdot %s} = %s$.\\\\ \n"
        "Vậy độ lớn lực căng của mỗi sợi dây cáp là:\\\\ \n"
        "$|\\vec{F_1}| = |\\vec{F_2}| = |\\vec{F_3}| = c \\cdot IA = %s \\cdot %s = %s \\approx %s\\text{ (N)}$."
    ) % (
        yA, z0_tex, Bx_tex, By_tex, z0_tex, Cx_tex, Cy_tex, z0_tex,
        yA, z0_tex, len_tex,
        W,
        z0_tex,
        z0_tex, W, W, z0_tex, c_tex,
        c_tex, len_tex, F_tex, kq_str,
    )

    dapan = ' \\shortans[0]{$%s$} ' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
