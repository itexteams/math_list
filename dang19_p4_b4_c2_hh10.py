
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


def bt_dang19_p4_b4_c2_hh10(self):
    def fix_sign(s):
        return s.replace('zzzz', 'zzz')
    lisdang=['1']
    dang=random.choice(lisdang)
    if dang=='1':
        vals = [i for i in range(-8, 9) if i != 0]
        while True:
            xA = random.choice(vals)
            yA = random.choice(vals)
            xB = random.choice(vals)
            yB = random.choice(vals)
            xC = random.choice(vals)
            yC = random.choice(vals)
            if (xB - xA) * (yC - yA) - (yB - yA) * (xC - xA) != 0:
                break
        xD = xA + xC - xB
        yD = yA + yC - yB
        xI_tex = latex(Rational(xA + xC, 2))
        yI_tex = latex(Rational(yA + yC, 2))
        xN_tex = latex(Rational(xA + xB + xC, 3))
        yN_tex = latex(Rational(yA + yB + yC, 3))
        two_xI = xA + xC
        two_yI = yA + yC
        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[line width=1pt]\n"
            "\\coordinate (B) at (0,0);\n"
            "\\coordinate (C) at (4.4,0);\n"
            "\\coordinate (A) at (1.1,2.1);\n"
            "\\coordinate (D) at (5.5,2.1);\n"
            "\\coordinate (M) at (2.2,0);\n"
            "\\coordinate (I) at (2.75,1.05);\n"
            "\\coordinate (N) at (1.833,0.7);\n"
            "\\draw (A) -- (B) -- (C) -- (D) -- cycle;\n"
            "\\draw (A) -- (C);\n"
            "\\draw (B) -- (D);\n"
            "\\draw (A) -- (M);\n"
            "\\foreach \\P in {A,B,C,D,M,N,I} {\\fill (\\P) circle (1.5pt);}\n"
            "\\node[above] at (A) {$A$};\n"
            "\\node[left] at (B) {$B$};\n"
            "\\node[right] at (C) {$C$};\n"
            "\\node[above right] at (D) {$D$};\n"
            "\\node[below] at (M) {$M$};\n"
            "\\node[left] at (N) {$N$};\n"
            "\\node[above] at (I) {$I$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        noidungcauhoi = fix_sign(
            f"Trong mặt phẳng tọa độ $Oxy$, cho hình bình hành $ABCD$ có $A({xA};{yA})$, $C({xC};{yC})$. "
            f"Gọi $M$ là trung điểm của cạnh $BC$, $N$ là giao điểm của $BD$ và $AM$. "
            f"Xác định các đỉnh còn lại của hình bình hành $ABCD$, biết $N\\left({xN_tex};{yN_tex}\\right)$."
        )
        loigiai = fix_sign(
            f"Do $I$ là tâm của hình bình hành $ABCD$ ta có $I$ là trung điểm của đoạn thẳng $AC$ nên toạ độ của điểm $I\\left({xI_tex};{yI_tex}\\right)$.\n"
            f"{tikz_code}\n"
            "Xét tam giác $ABC$ thì $BI$, $AM$ là hai đường trung tuyến nên $N$ là trọng tâm tam giác $ABC$. \\\\ \n"
            f"Do đó $\\begin{{cases}} {xN_tex} = \\dfrac{{{xA} + x_B + {xC}}}{{3}} \\\\ {yN_tex} = \\dfrac{{{yA} + y_B + {yC}}}{{3}} \\end{{cases}} \\Leftrightarrow \\begin{{cases}} x_B = {xB} \\\\ y_B = {yB} \\end{{cases}} \\Rightarrow B({xB};{yB})$. \\\\ \n"
            f"Gọi $D(x_D;y_D)$. Do $I$ trung điểm của $BD$ nên $\\begin{{cases}} {xB} + x_D = {two_xI} \\\\ {yB} + y_D = {two_yI} \\end{{cases}} \\Leftrightarrow \\begin{{cases}} x_D = {xD} \\\\ y_D = {yD} \\end{{cases}}$ nên $D({xD};{yD})$. \\\\ \n"
            f"Vậy $B({xB};{yB})$, $D({xD};{yD})$."
        )
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+
        '\\loigiai{ \n'
        +str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n')
    return content
