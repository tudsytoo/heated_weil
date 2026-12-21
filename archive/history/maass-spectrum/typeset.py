import subprocess,pathlib,re,shutil
P=pathlib.Path
base=P('build')
base.mkdir(exist_ok=True)
for p in ['signals','errors']:shutil.copy('checks/'+p+'.pdf',base)
front=r'''\documentclass[11pt]{article}
\usepackage[paperwidth=8.5in,paperheight=11.5in,top=.92in,bottom=.88in,left=.92in,right=.92in,headheight=16pt]{geometry}
\usepackage{amsmath,amssymb,graphicx,xcolor,fancyhdr,hyperref}
\definecolor{ink}{HTML}{142F47}
\definecolor{teal}{HTML}{04786F}
\definecolor{rust}{HTML}{A84925}
\definecolor{gray}{HTML}{536476}
\hypersetup{colorlinks=true,urlcolor=teal,linkcolor=teal,pdftitle={Arithmetic filtrations and the Maass spectrum},pdfauthor={JJSL working notes}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5.7pt plus 1pt minus 1pt}
\setlength{\emergencystretch}{3em}
\setcounter{secnumdepth}{0}
\renewcommand{\arraystretch}{1.18}
\newcommand\tightlist{\setlength{\itemsep}{1pt}\setlength{\parskip}{2pt}}
\newcommand\partnamehere{Research overview}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\color{teal}\sffamily\small\bfseries JJSL \quad / \quad RESEARCH NOTES}
\fancyhead[R]{\sffamily\small\color{gray}\partnamehere}
\fancyfoot[L]{\sffamily\footnotesize\color{gray}Working derivation \quad / \quad 17 December 2026}
\fancyfoot[R]{\sffamily\small\color{teal}\bfseries\thepage}
\renewcommand{\headrulewidth}{.25pt}
\newcommand{\marker}[1]{{\color{teal}\sffamily\bfseries\small #1}\par}
\newcommand{\heading}[1]{{\color{ink}\sffamily\bfseries\LARGE #1\par}}
\newcommand{\shead}[1]{\par\vspace{5pt}{\sffamily\bfseries\large\color{teal}#1\par}\nopagebreak}
\newsavebox{\myformula}
\newcommand{\fitmath}[1]{\sbox{\myformula}{$\displaystyle #1$}\ifdim\wd\myformula>.97\linewidth\typeout{FITMATH width=\the\wd\myformula}\resizebox{.97\linewidth}{!}{\usebox{\myformula}}\else\usebox{\myformula}\fi}
\renewcommand{\labelitemi}{$\bullet$}
\raggedbottom
\widowpenalty=5000\clubpenalty=5000
\begin{document}\color{ink}
\pdfbookmark[0]{Overview}{overview}
\marker{AUTOMORPHIC FORMS \quad / \quad 17 DECEMBER 2026}
\vspace{8pt}
{\sffamily\bfseries\fontsize{24.88}{30}\selectfont Arithmetic filtrations and\par the Maass spectrum\par}
\vspace{7pt}
{\large A geometric energy whose growth measures the rightmost zeros of level-one Hecke--Maass L-functions.\par}
\vspace{7pt}
{\color{teal}\rule{.24\linewidth}{2.4pt}}

\shead{The proposed growth law}
Write $\Theta$ for the supremum of the real parts of nontrivial zeros over the family. Part III defines a nonnegative energy from prime determinant shells on the modular surface. A Hecke--wave filter removes the continuous spectrum. For its integral $J(R)=\int_1^R\mathcal E(Y)\,dY$ the main derivation gives
\[
\boxed{\lim_{R\to\infty}\frac{\log(1+J(R))}{\log R}=2\Theta-1.}
\]
A single zero at $\beta+i\gamma$ with $\beta>1/2$ forces $J(R)\gg R^{2\beta-1}$ at every sufficiently large cutoff. Under GRH for the family, $J(R)\sim\mathfrak C\log R$ with an explicit positive constant involving squared zero multiplicities.

{\color{rust}\bfseries No new fixed zero-free strip is proved.} A new upper bound $J(R)\ll R^{1-\delta}$ for any fixed $\delta>0$ would exclude zeros with real part above $1-\delta/2$.

\shead{Reading guide}
\textbf{\hyperlink{partI}{I. Rank-one transfer.}} The coherent normalization gives an error of order $r^{-1}\log^2 r$ at fixed form. A secondary term recovers a logarithmic derivative on the one-line.

\textbf{\hyperlink{partII}{II. Spectral families.}} A harmonic mean and variance formula, a simultaneous bound over ranks, and a Gaussian limit in a shorter range. The family varies with the scale.

\textbf{\hyperlink{partIII}{III. Rank-two descent.}} Sections 6--8 give the positive averaging identity, the continuous-spectrum counterexample and the filtered energy. \textbf{\hyperlink{growth}{Sections 9--11}} derive the growth law and its discrete form.

\textbf{\hyperlink{partIV}{IV. Numerical evidence.}} Two independently computed examples and a description of the checks.

\shead{A shorter test}
For any fixed $\eta>0$, one may instead sum the energy over just the integer scales $R/(\log R)^{2+\eta}\le j\le R$. The exponent stays the same. Under GRH that sum is asymptotic to $(2+\eta)\mathfrak C\log\log R$.
\vfill
{\small\color{gray}Status. Research draft for independent audit. The explicit coefficient model is specified here. Its interpretation as selected Eisenstein terms uses the earlier corank unfolding. The middle projection ranks are outside the claim. No assertion of priority is made.}
'''
end=r'''
\clearpage
\hypertarget{partIV}{}\pdfbookmark[0]{IV. Numerical evidence}{numerics}
\renewcommand\partnamehere{IV. Numerical evidence}
\marker{IV \quad / \quad NUMERICAL EVIDENCE}
\heading{Do the prime sums see the zeros?}
The curves compare two ways of calculating $\sqrt X\,S_{b_f}(X)$. On one side we sum prime powers using numerically reconstructed Hecke eigenvalues. On the other we use residues of the Mellin transform, locating critical-line sign changes from a separate integral of the form. The points nearly coincide with the curves. The vertical scales differ between panels.

\begin{center}\includegraphics[width=.97\linewidth]{signals.pdf}\end{center}

\shead{What the two panels show}
The odd form has a central zero forced by its functional equation. A simple central zero contributes $-\Gamma(3/4)\zeta(3/2)/(2(2\pi)^{3/2})$, approximately $-0.10162945$. At $X=2^{22}$ the scaled sum is $-0.10146108$. The difference largely comes from the pole of the smoothing factor at zero.

The even form exhibits oscillations. The first positive sign changes found by the integral were near ordinates $2.89772$ and $5.59125$. They are visible here because the gamma factor damps higher ordinates. The plotted residues include additional small terms described on the next page.

\textbf{Scope.} These plots test the limiting Gaussian statistic, not the full automorphic series. They cannot certify a zero-free region, completeness of a zero list, or spectral multiplicities.
\clearpage
\heading{Independent checks and numerical limits}
\begin{center}\includegraphics[width=.98\linewidth]{errors.pdf}\end{center}
{\small Absolute differences on 221 scales, $2^{10}\le X\le 2^{21}$. The maximum is $6.7\times10^{-10}$ for the odd example and $7.6\times10^{-10}$ for the even example, rounded upward. These are numerical discrepancies, not rigorous error bounds.}

\shead{How the calculations were made}
We used the parity-adapted Fourier expansion at level one, collocation under $z\mapsto-1/z$ and a fast Fourier transform after reducing low horocycles to the modular domain. The computation follows the principle of \href{https://math.uni.lu/wiese/CMF/resources/StroembergPoster.pdf}{Hejhal's method}. No table of Hecke coefficients was supplied. The odd run generated $2^{23}$ positive coefficients and the even run $2^{22}$. Across the tested primes $2,3,5,7,11,13$, the largest absolute discrepancies in the Hecke recursion were $2.0\times10^{-8}$ and $5.0\times10^{-8}$ respectively.

For the odd form let $A(y)=\sum_{n\ge1} n\lambda_f(n)K_{it}(2\pi n y)$. Differentiation under inversion gives $A(y)=-y^{-3}A(1/y)$. For the even form omit the factor n and use $A(y)=y^{-1}A(1/y)$. Up to constants independent of s, the two completed L-functions are respectively
\[
\int_1^\infty A(y)(y^s-y^{1-s})\,dy,\qquad
\int_1^\infty A(y)(y^{s-1}+y^{-s})\,dy.
\]
We evaluated these integrals using the short, independently fitted Fourier expansion on $y\ge1$. We used sign changes up to height 24 for the odd form and 25 for the even form. The largest change on repeating quadrature for these ordinates was below $8\times10^{-7}$. The displayed reconstruction treats the detected zeros as simple, includes the forced central zero for the odd form, the multiplier poles at $0,-1$, and the first pair of trivial zeros at $-1\pm it$ or $\pm it$ respectively.

\shead{A separate boundary check}
At the odd form, $-L'(1,f)/(8\pi L(1,f))$ from the integral is $-0.06437680$. The scalar mixed-support statistic $M(2^{22})$ gives $-0.06418200$. The raw tests and scripts are in the accompanying archive. The positive convolution identity was checked independently at twelve parameter pairs. The corrected Hecke shell action was tested in 32 cases at four points each, with maximum absolute error below $5\times10^{-9}$.
\end{document}
'''
out=front
for fn,num,short in [('JJSL-Maass-transfer.md','I','Rank-one transfer'),('JJSL-Maass-family.md','II','Spectral families'),('JJSL-rank-two-descent.md','III','Rank-two descent')]:
    src=P(fn).read_text()
    title=src.splitlines()[0][2:]
    body='\n'.join(src.splitlines()[3:])
    out+='\n\\clearpage\n\\hypertarget{part'+num+'}{}\\pdfbookmark[0]{'+num+'. '+short+'}{p'+num+'}\n\\renewcommand\\partnamehere{'+num+'. '+short+'}\n\\marker{'+num+' \\quad / \\quad '+short.upper()+'}\n\\heading{'+title+'}\n'
    b=subprocess.run(['pandoc','-f','markdown+tex_math_dollars','-t','latex','--wrap=none'],input=body,text=True,capture_output=True,check=True).stdout
    def display(m):
        eq=m[1].strip()
        tags=re.findall(r'\\tag\{(.*?)\}',eq)
        eq=re.sub(r'\\tag\{.*?\}','',eq)
        if tags: eq+=r'\qquad ('+tags[0]+')'
        return r'\[\fitmath{'+eq+r'}\]'
    b=re.sub(r'\\\[\s*(.*?)\s*\\\]',display,b,flags=re.S)
    b=re.sub(r'\\subsection\{([^{}]+)\}\\label\{[^{}]+\}',r'\\shead{\1}',b)
    b=b.replace(r'\shead{9. An exact',r'\clearpage\hypertarget{growth}{}\pdfbookmark[1]{Growth law}{mainresult}\shead{9. An exact')
    out+=b+'\n'
(base/'study.tex').write_text((out+end).replace('§§','sections ').replace('§','section '))
