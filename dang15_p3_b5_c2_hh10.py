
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


def bt_dang15_p3_b5_c2_hh10(self):
    def fix_signs(s):
        return s.replace('+ -', '- ').replace('- -', '+ ').replace('+-', '-').replace('--', '+')
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(1, 15)
        bc_val = Integer(2 * k)
        kq = Integer(k * k)
    else:
        k = randint(1, 5)
        c = random.choice([2, 3, 5, 6, 7])
        bc_val = Integer(2 * k) * sqrt(c)
        kq = Integer(c * k * k)
    bc_latex = latex(bc_val)
    kq_latex = latex(kq)
    tikz_code = (
        r'\begin{center}' + '\n'
        r'\begin{tikzpicture}[line width=1pt, >=stealth, scale=1]' + '\n'
        r'\coordinate (B) at (0,0);' + '\n'
        r'\coordinate (C) at (5,0);' + '\n'
        r'\coordinate (M) at (2.5,0);' + '\n'
        r'\coordinate (N) at (1.25,0);' + '\n'
        r'\coordinate (A) at (1.25,3.75);' + '\n'
        r'\coordinate (H) at (1.25,1.25);' + '\n'
        r'\coordinate (K) at (2.5,2.5);' + '\n'
        r'\draw (A) -- (B) -- (C) -- cycle;' + '\n'
        r'\draw (A) -- (N);' + '\n'
        r'\draw (A) -- (M);' + '\n'
        r'\draw (B) -- (K);' + '\n'
        r'\foreach \p/\pos in {A/above, B/left, C/right, M/below, N/below, H/left, K/above right}{' + '\n'
        r'    \fill (\p) circle (1.5pt);' + '\n'
        r'    \node[\pos] at (\p) {$\p$};' + '\n'
        r'}' + '\n'
        r'\end{tikzpicture}' + '\n'
        r'\end{center}'
    )
    noidungcauhoi = fix_signs(
        r'Cho đoạn thẳng $BC$ cố định có độ dài bằng $%s$. Gọi $M, N$ lần lượt là trung điểm của các đoạn thẳng $BC, BM$. Trên đường thẳng vuông góc với $BC$ tại $N$ lấy điểm $A$ bất kì. Gọi $H$ là trực tâm tam giác $ABC$ và $BH \cap AC = K$. Giá trị biểu thức $P = MH \cdot BK$ bằng bao nhiêu?' % (bc_latex)
    ) + '\n'
    loigiai_text = fix_signs(
        r'''Theo giả thiết tam giác $AMB$ cân tại $A$ nên $AB = AM$ và $\widehat{AMH} = \widehat{ABH}$.\\
    Ta có: $\overrightarrow{MH}\cdot\overrightarrow{MA} = \overrightarrow{MA}\cdot(\overrightarrow{MA} + \overrightarrow{AH}) = \overrightarrow{MA}^2 + \overrightarrow{MA}\cdot\overrightarrow{AH}$\\
    $= (\overrightarrow{MB} + \overrightarrow{BA})^2 + (\overrightarrow{MB} + \overrightarrow{BA})\cdot\overrightarrow{AH} = \overrightarrow{MB}^2 + 2\overrightarrow{MB}\cdot\overrightarrow{BA} + \overrightarrow{BA}^2 + \overrightarrow{BA}\cdot\overrightarrow{AH}$ (vì $\overrightarrow{MB} \perp \overrightarrow{AH}$ nên $\overrightarrow{MB}\cdot\overrightarrow{AH} = 0$)\\
    $= \overrightarrow{MB}^2 + \overrightarrow{BA}\cdot(2\overrightarrow{MB} + \overrightarrow{BA} + \overrightarrow{AH}) = \overrightarrow{MB}^2 + \overrightarrow{BA}\cdot(\overrightarrow{CB} + \overrightarrow{BH})$\\
    $= \overrightarrow{MB}^2 + \overrightarrow{BA}\cdot\overrightarrow{CH} = \dfrac{1}{4}BC^2 = %s \quad (1)$ (vì $CH \perp AB$ nên $\overrightarrow{BA}\cdot\overrightarrow{CH} = 0$).\\
    Mặt khác: $\overrightarrow{MH}\cdot\overrightarrow{MA} = MH \cdot MA \cdot \cos\widehat{AMH} = MH \cdot AB \cdot \cos\widehat{ABH} = MH \cdot AB \cdot \dfrac{BK}{AB} = MH \cdot BK \quad (2)$.\\
    Từ $(1)$ và $(2)$ suy ra $P = MH \cdot BK = %s$.''' % (kq_latex, kq_latex)
    )
    loigiai = tikz_code + '\n' + loigiai_text
    dapan='\\shortans[0]{$%s$}\n'%(latex(kq))
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+str(dapan)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac','\\dfrac')
    return content
