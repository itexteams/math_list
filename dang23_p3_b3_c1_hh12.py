import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem,
    QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton,
    QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
)
from PyQt5.QtGui import QTextCursor, QFont
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac
from random import randint
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP


def bt_dang23_p3_b3_c1_hh12(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ba = [(12, 5, 13), (5, 12, 13), (3, 4, 5), (4, 3, 5), (8, 15, 17), (15, 8, 17)]
        ux, uy, r = random.choice(bo_ba)
        k = randint(12, 25)
        xQ = k * ux
        yQ = k * uy
        tA = randint(18, 28)
        tB = tA + randint(14, 24)
        dA = randint(5, 12)
        dB = randint(4, 10)
        zA = randint(12, 28)
        zB = randint(8, 22)
        xA = tA * ux + dA * uy
        yA = tA * uy - dA * ux
        xB = tB * ux - dB * uy
        yB = tB * uy + dB * ux
        r2 = r ** 2
        linA = -2 * r2 * tA
        constA = xA ** 2 + yA ** 2 + zA ** 2
        remA = constA - r2 * (tA ** 2)
        linB = -2 * r2 * tB
        constB = xB ** 2 + yB ** 2 + zB ** 2
        remB = constB - r2 * (tB ** 2)
        rtA = r * tA
        rtB = r * tB
        dx = rtB - rtA
        min_val = math.sqrt(dx ** 2 + (math.sqrt(remA) + math.sqrt(remB)) ** 2)
        number = Decimal(str(min_val))
        kq = int(number.quantize(Decimal('1'), rounding=ROUND_HALF_UP))
        tikz_code = r'''\begin{center}
    \begin{tikzpicture}[
        >=Latex,
        scale=0.8,
        font=\sffamily,
        labelbox/.style={
            rounded corners=3pt,
            fill=black!85!blue,
            fill opacity=0.88,
            text opacity=1,
            line width=1.1pt,
            inner xsep=5pt,
            inner ysep=3.5pt,
            font=\Large\itshape
        }
    ]
        \definecolor{seaTop}{RGB}{10, 56, 70}
        \definecolor{seaMid}{RGB}{12, 82, 98}
        \definecolor{seaBot}{RGB}{6, 48, 60}
        \definecolor{shallowWater}{RGB}{24, 155, 165}
        \definecolor{sandLight}{RGB}{238, 212, 152}
        \definecolor{sandDark}{RGB}{204, 172, 114}
        \definecolor{grassMid}{RGB}{98, 138, 72}
        \definecolor{grassDark}{RGB}{64, 98, 48}
        \definecolor{rockHill}{RGB}{134, 128, 108}
        \definecolor{axisColor}{RGB}{192, 238, 240}
        \definecolor{goldLine}{RGB}{228, 174, 86}
        \definecolor{greenLine}{RGB}{112, 206, 124}
        \definecolor{goldFrame}{RGB}{216, 186, 106}
        \definecolor{greenFrame}{RGB}{112, 206, 138}
        \definecolor{shipHull}{RGB}{40, 54, 88}
        \definecolor{shipDeck}{RGB}{88, 92, 82}
        \pgfmathsetseed{108}
        \clip (0,0) rectangle (12.4, 8.8);
        \shade[top color=seaTop, middle color=seaMid, bottom color=seaBot] (0,0) rectangle (12.4, 8.8);
        \foreach \i in {1,...,35}{
            \pgfmathsetmacro{\bx}{12.4*rnd}
            \pgfmathsetmacro{\by}{8.8*rnd}
            \pgfmathsetmacro{\bw}{0.8+2.2*rnd}
            \pgfmathsetmacro{\bh}{0.15+0.35*rnd}
            \fill[cyan!40!teal, opacity=0.06] (\bx,\by) ellipse (\bw cm and \bh cm);
        }
        \foreach \i in {1,...,260}{
            \pgfmathsetmacro{\wx}{12.4*rnd}
            \pgfmathsetmacro{\wy}{8.8*rnd}
            \pgfmathsetmacro{\wl}{0.18+0.55*rnd}
            \pgfmathsetmacro{\wo}{0.04+0.12*rnd}
            \draw[cyan!20!white, opacity=\wo, line width=0.45pt, line cap=round]
                (\wx,\wy) .. controls (\wx+\wl*0.3,\wy+0.025) and (\wx+\wl*0.7,\wy-0.02) .. (\wx+\wl,\wy+0.01);
            \draw[seaBot!80!black, opacity=\wo*0.9, line width=0.4pt, line cap=round]
                (\wx,\wy-0.035) .. controls (\wx+\wl*0.3,\wy-0.015) and (\wx+\wl*0.7,\wy-0.05) .. (\wx+\wl,\wy-0.025);
        }
        \coordinate (O)  at (3.92, 5.82);
        \coordinate (zT) at (3.80, 8.20);
        \coordinate (yT) at (9.80, 4.58);
        \coordinate (xT) at (0.65, 2.02);
        \coordinate (A)  at (2.10, 4.86);
        \coordinate (Q)  at (6.78, 3.24);
        \coordinate (M)  at (7.68, 2.48);
        \coordinate (B)  at (10.55, 3.06);
        \coordinate (L1) at (3.38, 6.26);
        \coordinate (L2) at (10.02, 0.56);
        \draw[->, axisColor, line width=1.25pt] (O) -- (zT);
        \draw[->, axisColor, line width=1.25pt] (O) -- (yT);
        \draw[->, axisColor, line width=1.25pt] (O) -- (xT);
        \fill[shallowWater, opacity=0.22] (2.15, 3.85) ellipse (2.15 and 1.25);
        \fill[shallowWater, opacity=0.28] (2.15, 3.72) ellipse (1.82 and 1.02);
        \fill[white, opacity=0.20] (2.15, 3.68) ellipse (1.68 and 0.90);
        \path[fill=sandDark]
            plot[smooth cycle] coordinates {
                (0.62, 3.65) (0.78, 3.18) (1.28, 2.86) (1.98, 2.74)
                (2.82, 2.88) (3.52, 3.18) (3.76, 3.68) (3.55, 4.18)
                (2.95, 4.50) (2.12, 4.65) (1.35, 4.42) (0.82, 4.05)
            };
        \path[fill=sandLight]
            plot[smooth cycle] coordinates {
                (0.72, 3.62) (0.88, 3.24) (1.34, 2.94) (2.00, 2.82)
                (2.78, 2.95) (3.44, 3.24) (3.65, 3.68) (3.45, 4.14)
                (2.88, 4.44) (2.12, 4.58) (1.40, 4.36) (0.90, 4.00)
            };
        \def\hillpath{
            plot[smooth cycle] coordinates {
                (0.95, 3.55) (1.25, 3.18) (1.95, 3.05) (2.82, 3.18) (3.42, 3.58)
                (3.15, 4.12) (2.55, 4.68) (2.12, 4.88) (1.72, 4.62) (1.18, 4.08)
            }
        }
        \fill[grassDark] \hillpath;
        \begin{scope}
            \clip \hillpath;
            \foreach \i in {1,...,18}{
                \pgfmathsetmacro{\rx}{1.0+2.3*rnd}
                \pgfmathsetmacro{\ry}{3.1+1.6*rnd}
                \fill[rockHill, opacity=0.45] (\rx,\ry) -- (\rx+0.12,\ry-0.45) -- (\rx-0.15,\ry-0.38) -- cycle;
            }
            \foreach \i in {1,...,55}{
                \pgfmathsetmacro{\tx}{0.95+2.4*rnd}
                \pgfmathsetmacro{\ty}{3.1+1.65*rnd}
                \pgfmathsetmacro{\tr}{0.08+0.11*rnd}
                \fill[grassMid!85!yellow, opacity=0.6] (\tx,\ty) circle (\tr cm);
            }
            \foreach \px/\py in {1.38/3.55, 1.85/3.42, 2.65/3.48, 3.05/3.78, 1.65/4.08, 2.48/4.12, 2.95/4.10}{
                \draw[brown!60!black, line width=0.8pt] (\px,\py) -- (\px+0.03,\py+0.18);
                \foreach \ang in {20, 75, 130, 185, 250, 320}{
                    \draw[grassDark!70!black, line width=0.7pt] (\px+0.03,\py+0.18) -- ++(\ang:0.14);
                }
            }
        \end{scope}
        \begin{scope}[shift={(2.12, 4.76)}]
            \fill[gray!15, draw=gray!50, line width=0.3pt] (-0.18,-0.10) rectangle (0.04, 0.04);
            \fill[white, draw=gray!45, line width=0.3pt] (0.04,-0.10) -- (0.20,-0.02) -- (0.20, 0.12) -- (0.04, 0.04) -- cycle;
            \fill[orange!65!brown] (-0.22, 0.04) -- (0.06, 0.04) -- (0.24, 0.12) -- (-0.04, 0.12) -- cycle;
        \end{scope}
        \draw[white, line width=2.1pt, line cap=round] (L1) -- (L2);
        \foreach \t in {0.04, 0.12, 0.19, 0.27, 0.34, 0.41, 0.48, 0.56, 0.64, 0.72, 0.80, 0.89, 0.96}{
            \coordinate (Bpt) at ($(L1)!\t!(L2)$);
            \fill[white!92!orange, draw=orange!60!black, line width=0.3pt] (Bpt) ellipse (0.095cm and 0.065cm);
            \draw[white!85!gray, line width=0.45pt] (Bpt) -- ++(0, 0.22);
            \fill[red!75!orange] ($(Bpt)+(0, 0.22)$) -- ++(0.11, -0.04) -- ++(-0.11, -0.06) -- cycle;
        }
        \begin{scope}[shift={(10.22, 2.86)}, rotate=-25]
            \fill[shallowWater, opacity=0.25] (0.0,-0.15) ellipse (1.15 and 0.45);
            \draw[white, opacity=0.45, line width=0.6pt] (-0.95, 0.12) .. controls (-0.2, -0.25) and (0.5, -0.28) .. (1.05, 0.02);
            \fill[black, opacity=0.35] (0.05, -0.18) ellipse (0.98 and 0.32);
            \fill[shipHull, draw=black!80, line width=0.4pt]
                (-0.98, 0.10) -- (-0.82, -0.22) -- (0.68, -0.22) -- (0.98, 0.02) -- (0.72, 0.36) -- (-0.75, 0.36) -- cycle;
            \fill[shipDeck] (0.12, -0.12) -- (0.65, -0.12) -- (0.86, 0.04) -- (0.66, 0.28) -- (0.12, 0.28) -- cycle;
            \draw[yellow!80!white, opacity=0.7, line width=0.6pt] (0.48, 0.08) circle (0.18);
            \fill[white!92!gray, draw=gray!50, line width=0.3pt] (-0.68, -0.05) rectangle (0.18, 0.34);
            \fill[sandLight!65!white] (-0.52, 0.08) rectangle (0.05, 0.42);
            \fill[shipHull!90!black] (-0.58, 0.20) rectangle (-0.36, 0.28);
            \draw[goldLine, line width=0.8pt] (-0.96, 0.08) -- (-0.80, -0.18) -- (0.66, -0.18) -- (0.95, 0.02);
        \end{scope}
        \draw[goldLine, line width=2.8pt, line cap=round] (A) -- (M);
        \draw[greenLine, line width=2.8pt, line cap=round] (M) -- (B);
        \fill[white, draw=black, line width=1.1pt] (O) circle (0.085);
        \fill[white, draw=black, line width=1.1pt] (Q) circle (0.085);
        \fill[orange!90!yellow, draw=black, line width=1.2pt] (A) circle (0.115);
        \fill[white, draw=black, line width=1.3pt] (M) circle (0.135);
        \fill[greenLine!90!white, draw=black, line width=1.2pt] (B) circle (0.115);
        \node[text=axisColor, font=\Large\itshape] at (4.10, 8.15) {$z$};
        \node[text=axisColor, font=\Large\itshape] at (10.15, 4.55) {$y$};
        \node[text=axisColor, font=\Large\itshape] at (0.85, 1.72) {$x$};
        \node[text=white, font=\Large\itshape] at (3.76, 5.42) {$O$};
        \node[labelbox, draw=goldFrame, text=goldFrame] at (2.06, 5.48) {$A$};
        \node[labelbox, draw=goldFrame, text=goldFrame] at (7.38, 3.68) {$Q$};
        \node[labelbox, draw=greenFrame, text=greenFrame] at (10.58, 3.82) {$B$};
        \node[labelbox, draw=white!85!gray, text=white] at (7.68, 1.98) {$M$};
    \end{tikzpicture}
\end{center}'''
        text_cauhoi = ('''Trong không gian với hệ trục tọa độ $Oxyz$ (đơn vị trên mỗi trục là mét), mặt phẳng $(Oxy)$ là mặt nước biển, trục $Oz$ hướng thẳng đứng lên trên. Một tuyến phao quan trắc môi trường là đường thẳng $\\Delta$ nằm trên mặt nước, đi qua gốc tọa độ $O$ và điểm $Q(%s; %s; 0)$. Một thiết bị bay không người lái (drone) xuất phát từ trạm $A(%s; %s; %s)$ trên một hòn đảo, bay thẳng xuống lấy mẫu nước biển tại một điểm $M$ trên tuyến phao $\\Delta$, rồi bay thẳng đến điểm $B(%s; %s; %s)$ trên boong một tàu nghiên cứu đang neo đậu để giao mẫu (hình dưới). Coi drone và các vị trí trên như các điểm. Quãng đường bay $AM+MB$ ngắn nhất của drone là bao nhiêu mét (kết quả làm tròn đến hàng đơn vị)?''' % (xQ, yQ, xA, yA, zA, xB, yB, zB)).replace('- -', '+').replace('+ -', '-')
        noidungcauhoi = text_cauhoi + tikz_code
        loigiai = ('''Ta có $\\overrightarrow{OQ} = (%s; %s; 0)$ cùng phương với vectơ $\\vec{u} = (%s; %s; 0)$. \\\\
        Vì điểm $M$ thuộc đường thẳng $\\Delta$ đi qua $O$ và $Q$ nên $\\overrightarrow{OM}$ cùng phương với $\\vec{u}$, suy ra tồn tại số thực $t$ sao cho $\\overrightarrow{OM} = t\\vec{u}$, hay $M(%st; %st; 0)$. \\\\
        Khi đó, bình phương độ dài các đoạn thẳng $AM$ và $MB$ là: \\\\
        $AM^2 = (%st - %s)^2 + (%st - %s)^2 + (0 - %s)^2 = %st^2 - %st + %s = %s(t - %s)^2 + %s$. \\\\
        $MB^2 = (%st - %s)^2 + (%st - %s)^2 + (0 - %s)^2 = %st^2 - %st + %s = %s(t - %s)^2 + %s$. \\\\
        Suy ra: \\\\
        $AM = \\sqrt{\\left(%st - %s\\right)^2 + \\left(\\sqrt{%s}\\right)^2}$ và $MB = \\sqrt{\\left(%st - %s\\right)^2 + \\left(\\sqrt{%s}\\right)^2}$. \\\\
        Xét trong mặt phẳng tọa độ $Oxy$, điểm $P(%st; 0)$ nằm trên trục hoành, cùng với hai điểm $C(%s; \\sqrt{%s})$ và $D(%s; -\\sqrt{%s})$. \\\\
        Khi đó: \\\\
        $AM + MB = PC + PD \\ge CD$. \\\\
        Dấu bằng xảy ra khi ba điểm $C, P, D$ thẳng hàng (tức là $P$ là giao điểm của đoạn thẳng $CD$ với trục hoành, luôn tồn tại vì $C$ và $D$ nằm ở hai phía khác nhau của trục hoành). \\\\
        Do đó giá trị nhỏ nhất của $AM + MB$ là: \\\\
        $CD = \\sqrt{(%s - %s)^2 + \\left(\\sqrt{%s} + \\sqrt{%s}\\right)^2} = \\sqrt{%s^2 + \\left(\\sqrt{%s} + \\sqrt{%s}\\right)^2} \\approx %s$ (m). \\\\
        Vậy quãng đường bay ngắn nhất của drone xấp xỉ $%s$ m.''' % (
            xQ, yQ, ux, uy, ux, uy,
            ux, xA, uy, yA, zA, r2, -linA, constA, r2, tA, remA,
            ux, xB, uy, yB, zB, r2, -linB, constB, r2, tB, remB,
            r, rtA, remA, r, rtB, remB,
            r, rtA, remA, rtB, remB,
            rtB, rtA, remA, remB, dx, remA, remB, kq, kq
        )).replace('- -', '+').replace('+ -', '-')
        dapan = '\\shortans[0]{$%s$}\n' % (latex(kq))
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'
        + str(noidungcauhoi)
        + str(dapan)
        + '\\loigiai{ \n'
        + str(loigiai)
        + '}\n'
        '\\end{ex}\n'
        '\\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
