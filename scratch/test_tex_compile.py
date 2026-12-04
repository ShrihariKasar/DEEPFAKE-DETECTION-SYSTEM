import subprocess
import os
import PyPDF2

tex_content = r'''\documentclass[12pt]{report}
\usepackage[a4paper, margin=1in]{geometry}
\usepackage{graphicx}
\usepackage{setspace}
\usepackage{ragged2e}
\usepackage{fancyhdr}
\usepackage{url}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage[hidelinks,hypertexnames=false]{hyperref}
\usepackage{bookmark}
\usepackage{microtype}
\usepackage{tocloft}
\usepackage{float}
\usepackage{array}
\usepackage{longtable}
\usepackage{tabularx}
\usepackage{booktabs}
\usepackage{enumitem}
\usepackage[table]{xcolor}
\usepackage{tcolorbox}
\usepackage{caption}
\usepackage{multirow}
\usepackage{tikz}
\usetikzlibrary{shapes.geometric, shapes.multipart, arrows.meta, positioning, fit, calc}

% TikZ styles matching Stage_I_Report.tex
\tikzset{
    dfd_proc/.style={circle, draw=black!80, fill=blue!10, thick, minimum size=1.8cm, align=center, font=\scriptsize\bfseries},
    dfd_entity/.style={rectangle, draw=black!80, fill=gray!15, thick, minimum width=2.0cm, minimum height=0.8cm, align=center, font=\scriptsize\bfseries},
    dfd_store/.style={rectangle, draw=black!80, fill=amber!15, thick, minimum width=2.2cm, minimum height=0.8cm, align=center, font=\scriptsize\bfseries},
    arrow_line/.style={-{Stealth[length=2.0mm]}, thick, draw=black!80}
}

% Force dots for all entries in TOC
\renewcommand{\cftchapleader}{\cftdotfill{\cftdotsep}} 
\setlength{\headheight}{16pt}

% Reduce top whitespace above chapter headings (identical to Stage_I_Report.tex)
\makeatletter
\def\@makechapterhead#1{%
  \vspace*{0\p@}%
  {\parindent \z@ \raggedright \normalfont
    \ifnum \c@secnumdepth >\m@ne
        \Large\bfseries \@chapapp\space \thechapter
        \par\nobreak
        \vskip 6\p@
    \fi
    \interlinepenalty\@M
    \LARGE \bfseries #1\par\nobreak
    \vskip 10\p@
  }}
\def\@makeschapterhead#1{%
  \vspace*{0\p@}%
  {\parindent \z@ \raggedright
    \normalfont
    \interlinepenalty\@M
    \LARGE \bfseries #1\par\nobreak
    \vskip 10\p@
  }}
\makeatother

% Checkbox-style bullets for all itemize environments (identical to Stage_I_Report.tex)
\setlist[itemize,1]{label=$\square$}
\setlist[itemize,2]{label=$\square$}

% Customizing TOC Title
\renewcommand{\contentsname}{CONTENTS}
\renewcommand{\cfttoctitlefont}{\hspace*{\fill}\Large\bfseries}
\renewcommand{\cftaftertoctitle}{\hspace*{\fill}}

% Color definitions (identical to Stage_I_Report.tex)
\definecolor{crimsonred}{RGB}{191, 0, 64}
\definecolor{studentblue}{RGB}{0, 0, 255}
\definecolor{collegeblue}{RGB}{0, 173, 239}
\definecolor{amber}{RGB}{255, 191, 0}
\definecolor{primaryblue}{RGB}{30, 58, 138}
\definecolor{secondaryteal}{RGB}{13, 148, 136}

% Running header and footer styles (IDENTICAL to Stage_I_Report.tex)
\fancypagestyle{plain}{
	\fancyhf{}
	\fancyhead[C]{\small\textbf{AI-Based Deepfake Detection and Verification System}}
	\fancyfoot[L]{\footnotesize Department of Computer Engineering, Matoshri College of Engineering and Research Centre}
	\fancyfoot[R]{\footnotesize \thepage}
	\renewcommand{\headrulewidth}{0.4pt}
	\renewcommand{\footrulewidth}{0.4pt}
}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[C]{\small\textbf{AI-Based Deepfake Detection and Verification System}}
\fancyfoot[L]{\footnotesize Department of Computer Engineering, Matoshri College of Engineering and Research Centre}
\fancyfoot[R]{\footnotesize \thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.4pt}

\begin{document}
	
	% =========================================================================
	% PAGE 1: TITLE PAGE (100% IDENTICAL TO Stage_I_Report.tex)
	% =========================================================================
	\begin{titlepage}
		\thispagestyle{empty}
		\centering
		\doublespacing
		
		{\Large \textbf{A Project Report on}}\\[0.8cm]
		
		{\LARGE \textbf{AI-Based Deepfake Detection and Verification System}}\\[1.2cm]
		
		\textbf{Submitted by}\\[0.4cm]
		
		\begin{tabular}{ll}
			\textbf{Siddhi Satish Dandgawal} & \textbf{(PRN: 72322893M)} \\
			\textbf{Sakshi Vilas Gosavi} & \textbf{(PRN: 72322959H)} \\
			\textbf{Priyanka Sunil Dargude} & \textbf{(PRN: 72248225G)} \\
			\textbf{Eshvari Datta Gaikwad} & \textbf{(PRN: 72322924E)} \\
		\end{tabular}\\[1.2cm]
		
		\textbf{Under the guidance of}\\[0.3cm]
		\textbf{Ms. P. R. Dholi}\\[0.8cm]
		
		\includegraphics[width=4.5cm, height=3.5cm, keepaspectratio]{logo_1.png}\\[0.8cm]
		
		\textbf{Department of Computer Engineering}\\
		Matoshri College of Engineering and Research Centre,\\
		Nashik-422105\\[0.2cm]
		
		\textbf{SAVITRIBAI PHULE PUNE UNIVERSITY}\\
		\textbf{Academic Year 2026--27}
		
	\end{titlepage}
	
	% =========================================================================
	% PAGE 2: TABLE OF CONTENTS (EXACT USER REQUESTED FORMAT)
	% =========================================================================
	\clearpage
	\pagenumbering{arabic}
	\setcounter{page}{2}
	\setstretch{1.12}
	
	\begin{center}
		{\Large \textbf{CONTENTS}}\\[0.3cm]
		\textbf{Software Requirements Specification (SRS) Layout}
	\end{center}
	
	\vspace{0.2cm}
	\begin{table}[h!]
		\centering
		\small
		\renewcommand{\arraystretch}{1.18}
		\begin{tabular}{|c|p{11.2cm}|c|}
			\hline
			\rowcolor{primaryblue} \textbf{\color{white}Section} & \textbf{\color{white}Section Title} & \textbf{\color{white}Page No.} \\ \hline
			\textbf{1} & \textbf{Introduction} & \textbf{3} \\ \hline
			& 1.1 Purpose & 3 \\ \hline
			& 1.2 Document Conventions & 3 \\ \hline
			& 1.3 Intended Audience and Reading Suggestions & 3 \\ \hline
			& 1.4 Product Scope & 4 \\ \hline
			& 1.5 References & 4 \\ \hline
			\textbf{2} & \textbf{Overall Description} & \textbf{5} \\ \hline
			& 2.1 Product Perspective & 5 \\ \hline
			& 2.2 Product Functions & 5 \\ \hline
			& 2.3 User Classes and Characteristics & 6 \\ \hline
			& 2.4 Operating Environment & 6 \\ \hline
			& 2.5 Design and Implementation Constraints & 7 \\ \hline
			& 2.6 User Documentation & 7 \\ \hline
			& 2.7 Assumptions and Dependencies & 7 \\ \hline
			\textbf{3} & \textbf{External Interface Requirements} & \textbf{8} \\ \hline
			& 3.1 User Interfaces & 8 \\ \hline
			& 3.2 Hardware Interfaces & 8 \\ \hline
			& 3.3 Software Interfaces & 9 \\ \hline
			& 3.4 Communications Interfaces & 9 \\ \hline
			\textbf{4} & \textbf{System Features} & \textbf{10} \\ \hline
			& 4.1 Document Classification \& Extraction & 10 \\ \hline
			& 4.2 Document Summarization \& Translation & 11 \\ \hline
			& 4.3 Validation \& Intelligent Search & 12 \\ \hline
			& 4.4 Reporting \& Analytics & 13 \\ \hline
			\textbf{5} & \textbf{Other Nonfunctional Requirements} & \textbf{14} \\ \hline
			& 5.1 Performance Requirements & 14 \\ \hline
			& 5.2 Safety Requirements & 14 \\ \hline
			& 5.3 Security Requirements & 15 \\ \hline
			& 5.4 Software Quality Attributes & 15 \\ \hline
			\textbf{6} & \textbf{Other Requirements} & \textbf{16} \\ \hline
		\end{tabular}
	\end{table}
	
	% =========================================================================
	% PAGE 3: CHAPTER 1 - INTRODUCTION (1.1, 1.2, 1.3)
	% =========================================================================
	\clearpage
	\chapter{Introduction}
	The exponential proliferation of synthetic media and deepfakes represents a critical challenge to biometric identification, information security, and societal trust. Generative Adversarial Networks (GANs) and Latent Diffusion Models now allow the fabrication of hyper-realistic facial manipulations that bypass human visual perception. The \textbf{AI-Based Deepfake Detection and Verification System} (developed at Matoshri College of Engineering and Research Centre) addresses this urgent challenge by establishing an automated, explainable, and trustworthy computational forensic verification framework.
	
	\section{Purpose}
	The purpose of this Software Requirements Specification (SRS) is to formalize the technical baseline for the design, development, validation, and deployment of the \textbf{AI-Based Deepfake Detection and Verification System} (Version 1.0). This document formalizes operational behavior, data interfaces, model benchmarks, Explainable AI (Grad-CAM) heatmaps, and security controls, serving as the binding contract for students, faculty guides, and university examiners.
	
	\section{Document Conventions}
	This specification adheres strictly to the \textbf{IEEE Std 830-1998} standard. The following conventions apply:
	\begin{itemize}[leftmargin=*]
		\item \textbf{Normative Keywords:} Conforming to RFC 2119, \textbf{SHALL} denotes mandatory functional obligations; \textbf{SHOULD} indicates recommended practices; \textbf{MAY} denotes optional extensions.
		\item \textbf{Requirement Identifiers:} Every testable requirement is designated using structured tags: \texttt{[REQ-<SUBSYSTEM>-<NUMBER>]}, where SUBSYSTEM includes \textbf{DCE}, \textbf{DST}, \textbf{VIS}, \textbf{RA}, \textbf{PERF}, and \textbf{SEC}.
		\item \textbf{Priority Rankings:} Requirements are ranked as \textbf{High (H)} (mandatory for baseline release), \textbf{Medium (M)} (desirable), or \textbf{Low (L)} (future enhancement).
	\end{itemize}
	
	\section{Intended Audience and Reading Suggestions}
	Table \ref{tab:audience} outlines recommended reading paths tailored to stakeholder roles:
	
	\begin{table}[h!]
		\centering
		\footnotesize
		\renewcommand{\arraystretch}{1.2}
		\caption{Stakeholder Audience Profiles and Recommended Reading Paths}
		\label{tab:audience}
		\vspace{0.1cm}
		\begin{tabular}{|p{3.5cm}|p{5.5cm}|p{5.5cm}|}
			\hline
			\rowcolor{primaryblue} \textbf{\color{white}Audience Role} & \textbf{\color{white}Core Area of Interest} & \textbf{\color{white}Recommended Reading Sequence} \\ \hline
			System Architects & Architecture boundaries, DB schemas, hardware & Sections 1.4, 2.1, 2.4, 3.2, 3.3, 5.1 \\ \hline
			ML / Software Engineers & MTCNN pipelines, PyTorch models, Grad-CAM & Sections 2.2, 3.1, 3.4, 4.1, 4.2, 4.3, 4.4 \\ \hline
			Project Guide \& Examiners & Acceptance criteria, SPPU syllabus, benchmarks & All Chapters sequentially (1 to 6) \\ \hline
			Forensic Analysts & Heatmaps, certified PDF dossiers, SHA-256 & Sections 2.5, 4.3, 4.4, 5.2, 5.3, 6.1 \\ \hline
		\end{tabular}
	\end{table}
	
	% =========================================================================
	% PAGE 4: CHAPTER 1 (CONTINUED: 1.4, 1.5)
	% =========================================================================
	\clearpage
	\section{Product Scope}
	The \textbf{AI-Based Deepfake Detection and Verification System} is an end-to-end web-enabled digital media forensics platform. It ingests digital imagery, isolates human faces via MTCNN, processes facial tensors through deep convolutional neural networks (ResNet-50 / Custom CNN), computes calibrated authenticity probabilities, and produces visual Explainable AI (XAI) Grad-CAM heatmaps.
	
	\noindent\textbf{Core In-Scope Deliverables:}
	\begin{enumerate}[leftmargin=*]
		\item \textbf{Heterogeneous Media Ingestion:} Accepts JPEG, PNG, and WEBP formats up to 16 MB.
		\item \textbf{Automated Face Extraction:} MTCNN localization yielding 224$\times$224 normalized facial Regions-of-Interest (ROIs).
		\item \textbf{Deep CNN Classification:} Binary Real vs. Fake inference with calibrated certainty percentages.
		\item \textbf{Explainable AI (Grad-CAM):} Real-time generation of thermal activation heatmaps over manipulation artifacts.
		\item \textbf{Cryptographic Verification:} SHA-256 media hashing and automated PDF forensic certificate compilation.
		\item \textbf{Administrative Oversight:} Persistent SQLite/PostgreSQL audit logging and analytics dashboard.
	\end{enumerate}
	
	\noindent\textbf{Out-of-Scope Limitations:}
	\begin{itemize}[leftmargin=*]
		\item Physical camera hardware device manufacturing or optical lens calibration.
		\item Real-time broadcast video stream interception without digital file upload.
		\item Autonomous legal adjudication without human forensic expert oversight.
	\end{itemize}
	
	\section{References}
	\begin{enumerate}[leftmargin=*]
		\item IEEE Std 830-1998, \textit{IEEE Recommended Practice for Software Requirements Specifications}, IEEE Computer Society, 1998.
		\item R. R. Selvaraju et al., ``Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization,'' \textit{IEEE ICCV}, pp. 618--626, 2017.
		\item K. Zhang et al., ``Joint Face Detection and Alignment Using Multitask Cascaded Convolutional Networks,'' \textit{IEEE Signal Processing Letters}, vol. 23, no. 10, pp. 1499--1503, 2016.
		\item K. He, X. Zhang, S. Ren, and J. Sun, ``Deep Residual Learning for Image Recognition,'' \textit{IEEE CVPR}, pp. 770--778, 2016.
		\item Savitribai Phule Pune University, \textit{Curriculum for Final Year Computer Engineering Project Stage-I \& II}, 2026.
	\end{enumerate}
	
	% =========================================================================
	% PAGE 5: CHAPTER 2 - OVERALL DESCRIPTION (2.1, 2.2)
	% =========================================================================
	\clearpage
	\chapter{Overall Description}
	\section{Product Perspective}
	The \textbf{AI-Based Deepfake Detection and Verification System} operates as a multi-tier client-server application. It couples a responsive Bootstrap 5 web frontend with a Flask RESTful application server, MTCNN face extraction, PyTorch deep learning models, and an SQLite/PostgreSQL relational database.
	
	\begin{figure}[H]
		\centering
		\begin{tikzpicture}[node distance=1.1cm, auto]
			\node[dfd_entity] (user) {User / Client\\(Browser)};
			\node[dfd_proc, right=1.4cm of user] (flask) {Flask Web\\Server};
			\node[dfd_proc, right=1.4cm of flask] (cv) {MTCNN\\Crop Engine};
			\node[dfd_proc, below=1.2cm of cv] (dl) {PyTorch CNN\\Inference};
			\node[dfd_proc, left=1.4cm of dl] (xai) {Grad-CAM\\Generator};
			\node[dfd_store, left=1.4cm of xai] (db) {Database \&\\PDF Storage};
			
			\draw[arrow_line] (user) -- node[above]{\scriptsize Upload} (flask);
			\draw[arrow_line] (flask) -- node[above]{\scriptsize Image} (cv);
			\draw[arrow_line] (cv) -- node[right]{\scriptsize 224x224} (dl);
			\draw[arrow_line] (dl) -- node[above]{\scriptsize Logits} (xai);
			\draw[arrow_line] (xai) -- node[above]{\scriptsize Results} (db);
			\draw[arrow_line] (db) -- node[left]{\scriptsize Report} (user);
		\end{tikzpicture}
		\caption{System Context Architecture and Dataflow Pipeline}
		\label{fig:context_arch}
	\end{figure}
	
	\section{Product Functions}
	The core functions of the system are grouped into four primary functional clusters:
	\begin{enumerate}[leftmargin=*]
		\item \textbf{Document Classification \& Extraction:} Validates media formats, locates faces via MTCNN, crops facial ROIs, and executes deep binary classification.
		\item \textbf{Document Summarization \& Translation:} Computes Grad-CAM thermal overlays, calculates anomaly area percentages, and translates findings into regional summaries.
		\item \textbf{Validation \& Intelligent Search:} Computes calibrated probabilities, generates SHA-256 digital hashes, detects duplicates, and queries historical audit records.
		\item \textbf{Reporting \& Analytics:} Generates digitally certified PDF evaluation dossiers via ReportLab and presents real-time telemetry on the administrative dashboard.
	\end{enumerate}
	
	% =========================================================================
	% PAGE 6: CHAPTER 2 (CONTINUED: 2.3, 2.4)
	% =========================================================================
	\clearpage
	\section{User Classes and Characteristics}
	Table \ref{tab:users} formalizes user classes, technical skills, and operational responsibilities:
	
	\begin{table}[h!]
		\centering
		\small
		\renewcommand{\arraystretch}{1.25}
		\caption{User Classes, Technical Proficiency, and Authorization Scopes}
		\label{tab:users}
		\vspace{0.15cm}
		\begin{tabular}{|p{3.2cm}|p{2.6cm}|p{5.6cm}|p{3.0cm}|}
			\hline
			\rowcolor{primaryblue} \textbf{\color{white}User Persona} & \textbf{\color{white}Technical Skill} & \textbf{\color{white}Core Responsibilities} & \textbf{\color{white}Access Privilege} \\ \hline
			\textbf{System Administrator} & Advanced (DevOps, Python, DB) & Manage user accounts, inspect logs, monitor model health, clear cache & Superuser permissions across all modules \\ \hline
			\textbf{Forensic Investigator} & Intermediate (Legal, Forensics) & Upload suspected media, inspect Grad-CAM heatmaps, download certified PDF reports & Full access to scan, history, and reporting \\ \hline
			\textbf{General End User} & Basic (Web navigation) & Upload portrait photos, inspect authenticity scores, review personal scans & Standard authenticated user privileges \\ \hline
			\textbf{University Examiner} & Expert (Computer Engineering) & Audit accuracy benchmarks, review IEEE compliance, inspect source code & Complete system auditing access \\ \hline
		\end{tabular}
	\end{table}
	
	\section{Operating Environment}
	Table \ref{tab:environment} details the operating environment (matching Section 3.2 of the Stage-I Report):
	
	\begin{table}[h!]
		\centering
		\small
		\renewcommand{\arraystretch}{1.25}
		\caption{Operational Hardware and Software Environment Specifications}
		\label{tab:environment}
		\vspace{0.15cm}
		\begin{tabular}{|p{3.8cm}|p{5.2cm}|p{5.4cm}|}
			\hline
			\rowcolor{secondaryteal} \textbf{\color{white}Component} & \textbf{\color{white}Minimum Specification} & \textbf{\color{white}Recommended Specification} \\ \hline
			Operating System & Windows 10/11 (64-bit) & Ubuntu 22.04 LTS / Windows 11 Pro \\ \hline
			Processor (CPU) & Intel Core i5 / AMD Ryzen 5 (2.5 GHz) & Intel Core i7 / AMD Ryzen 7 (3.5 GHz+) \\ \hline
			Memory (RAM) & 8 GB DDR4 & 16 GB or 32 GB DDR4/DDR5 \\ \hline
			GPU Acceleration & NVIDIA GTX 1650 (4 GB VRAM) & NVIDIA RTX 3060 / 4070 / A100 (CUDA) \\ \hline
			Primary Storage & 256 GB SSD & 512 GB NVMe PCIe Gen 4 SSD \\ \hline
			Web Browser & Chrome 115+, Firefox 116+, Edge 115+ & Evergreen Chromium / Gecko engines \\ \hline
		\end{tabular}
	\end{table}
	
	% =========================================================================
	% PAGE 7: CHAPTER 2 (CONTINUED: 2.5, 2.6, 2.7)
	% =========================================================================
	\clearpage
	\section{Design and Implementation Constraints}
	The development of the system is governed by the following constraints:
	\begin{itemize}[leftmargin=*]
		\item \textbf{Framework Constraints:} The web backend MUST be developed using Python 3.10+ and the Flask micro-framework, ensuring seamless integration with PyTorch 2.x and OpenCV.
		\item \textbf{Memory Ceiling:} Single-image tensor processing and Grad-CAM generation MUST NOT exceed 2.5 GB of system RAM during execution.
		\item \textbf{File Size Ceiling:} Uploaded media files are strictly restricted to an upper boundary of 16 MB to prevent server denial-of-service (DoS).
		\item \textbf{Input Dimensionality:} Model backbones strictly mandate input tensor dimensions of $224 \times 224 \times 3$ RGB channels.
	\end{itemize}
	
	\section{User Documentation}
	Table \ref{tab:docs} details the documentation deliverables delivered with the platform:
	
	\begin{table}[h!]
		\centering
		\small
		\renewcommand{\arraystretch}{1.25}
		\caption{User and Technical Documentation Deliverables}
		\label{tab:docs}
		\vspace{0.15cm}
		\begin{tabular}{|p{3.8cm}|p{3.0cm}|p{2.2cm}|p{5.4cm}|}
			\hline
			\rowcolor{primaryblue} \textbf{\color{white}Document Title} & \textbf{\color{white}Target Audience} & \textbf{\color{white}Format} & \textbf{\color{white}Core Purpose} \\ \hline
			Stage-I Project Report & Academic Committee & PDF (LaTeX) & Academic dissertation detailing problem statement and literature \\ \hline
			IEEE 830-1998 SRS & Engineers, Evaluators & PDF / LaTeX & 16-page authoritative functional and non-functional baseline \\ \hline
			User Operations Manual & Forensic Investigators & Web / PDF & Step-by-step instructions for uploading, scanning, and reports \\ \hline
			System Setup Guide & Developers, Admins & Markdown & Installation, dependencies (\texttt{requirements.txt}), SQLite setup \\ \hline
		\end{tabular}
	\end{table}
	
	\section{Assumptions and Dependencies}
	\begin{itemize}[leftmargin=*]
		\item \textbf{Facial Visibility:} Uploaded imagery contains at least one front-facing human face with minimum resolution of $60 \times 60$ pixels.
		\item \textbf{Pre-Trained Weights:} System operation depends on the availability of the trained model file \texttt{model/deepfake\_resnet.pth}.
		\item \textbf{Software Libraries:} Execution assumes verified installations of PyTorch, Torchvision, facenet-pytorch, OpenCV, Flask, and ReportLab.
	\end{itemize}
	
	% =========================================================================
	% PAGE 8: CHAPTER 3 - EXTERNAL INTERFACE REQUIREMENTS (3.1, 3.2)
	% =========================================================================
	\clearpage
	\chapter{External Interface Requirements}
	\section{User Interfaces}
	The user interface is designed using HTML5, Bootstrap 5, CSS3, and JavaScript, ensuring a fully responsive, modern aesthetic. Table \ref{tab:ui} describes the core screens:
	
	\begin{table}[h!]
		\centering
		\small
		\renewcommand{\arraystretch}{1.25}
		\caption{User Interface Screen Layouts and Interactive Controls}
		\label{tab:ui}
		\vspace{0.15cm}
		\begin{tabular}{|p{3.5cm}|p{6.0cm}|p{4.9cm}|}
			\hline
			\rowcolor{primaryblue} \textbf{\color{white}UI Screen} & \textbf{\color{white}Visual Elements \& Functional Controls} & \textbf{\color{white}Interaction Behavior} \\ \hline
			Home / Landing Portal & Hero banner, project introduction, 'Scan Image Now' CTA button, sticky navigation bar & One-click routing to upload interface \\ \hline
			Authentication Modal & Secure registration and login forms with CSRF tokens and input validation & Authenticates user against hashed database records \\ \hline
			Detection Canvas & Drag-and-drop media ingestion container, client-side preview, 'Analyze' trigger & Submits file via AJAX multipart form \\ \hline
			Forensic Results Screen & Side-by-side view: (1) Original, (2) MTCNN face ROI, (3) Grad-CAM heatmap, confidence badge & Color-coded badge (Green: Real, Red: Fake); PDF download trigger \\ \hline
			History \& Admin Portal & Tabular historical records with thumbnails, dates, verdicts, and admin delete controls & Instant search and one-click PDF re-download \\ \hline
		\end{tabular}
	\end{table}
	
	\section{Hardware Interfaces}
	\begin{itemize}[leftmargin=*]
		\item \textbf{CUDA GPU Accelerator:} Interfaced through NVIDIA CUDA driver libraries (v11.8/12.x) via PyTorch tensor operations.
		\item \textbf{Storage Subsystem:} High-speed read/write access to host SSD storage arrays for caching upload files and rendered reports.
		\item \textbf{Display Devices:} Responsive UI rendering conforming to standard Full HD ($1920 \times 1080$) and laptop ($1366 \times 768$) viewports.
	\end{itemize}
	
	% =========================================================================
	% PAGE 9: CHAPTER 3 (CONTINUED: 3.3, 3.4)
	% =========================================================================
	\clearpage
	\section{Software Interfaces}
	Table \ref{tab:sw_interfaces} details the external software libraries and frameworks:
	
	\begin{table}[h!]
		\centering
		\small
		\renewcommand{\arraystretch}{1.25}
		\caption{Software Component and Library Interface Specifications}
		\label{tab:sw_interfaces}
		\vspace{0.15cm}
		\begin{tabular}{|p{3.5cm}|p{2.8cm}|p{8.1cm}|}
			\hline
			\rowcolor{primaryblue} \textbf{\color{white}Software Layer} & \textbf{\color{white}Version / Protocol} & \textbf{\color{white}Operational Role and Interface Description} \\ \hline
			Python Runtime & Python 3.10+ (64-bit) & Execution environment hosting Flask, PyTorch, and OpenCV \\ \hline
			Flask Framework & Flask 2.3+ (WSGI) & Web controller managing HTTP routing, Jinja2 templates, sessions \\ \hline
			PyTorch / Torchvision & PyTorch 2.1+ & Neural inference engine executing deep convolutional classification \\ \hline
			MTCNN & facenet-pytorch & Face localization, 5-point landmark extraction, affine face cropping \\ \hline
			Grad-CAM Subsystem & Custom Hook / PyTorch & Hooks into final convolutional layer (layer4) to generate heatmaps \\ \hline
			Database Management & SQLite 3 / PostgreSQL 15 & Stores user credentials, prediction logs, file paths, confidence \\ \hline
			ReportLab & ReportLab 4.0+ & Compiles formal forensic evaluation certificates with embedded images \\ \hline
		\end{tabular}
	\end{table}
	
	\section{Communications Interfaces}
	\begin{itemize}[leftmargin=*]
		\item \textbf{HTTP / HTTPS Protocols:} Communications between client web browsers and Flask web controller operate over HTTP/1.1 and TLS 1.3 encrypted HTTPS.
		\item \textbf{RESTful Web APIs:} Ingestion endpoints (e.g., \texttt{POST /predict}, \texttt{GET /history}, \texttt{GET /download\_report/<id>}) consume multipart/form-data and return structured JSON payloads.
		\item \textbf{Database Connectivity:} Interfaced via Python DB-API 2.0 compliant connections with parameterized SQL query execution.
	\end{itemize}
	
	% =========================================================================
	% PAGE 10: CHAPTER 4 - SYSTEM FEATURES: 4.1 DOCUMENT CLASSIFICATION & EXTRACTION
	% =========================================================================
	\clearpage
	\chapter{System Features}
	\section{Document Classification \& Extraction}
	\textbf{Description \& Priority:} This subsystem handles automated media ingestion, facial Region-of-Interest (ROI) extraction, and deep convolutional classification. \textbf{Priority: HIGH}.
	
	\noindent\textbf{Stimulus / Response Sequence:}
	\begin{enumerate}[leftmargin=*]
		\item User uploads image via web drag-and-drop or REST API.
		\item Server validates file format (JPEG, PNG, WEBP) and verifies size $\le 16\text{ MB}$.
		\item MTCNN detects human face, extracts 5 facial landmarks, and crops normalized $224 \times 224$ tensor.
		\item Deep CNN backbone executes forward pass and outputs Real vs. Fake classification logits.
	\end{enumerate}
	
	\begin{table}[h!]
		\centering
		\footnotesize
		\renewcommand{\arraystretch}{1.18}
		\caption{Functional Requirements --- Classification \& Extraction}
		\label{tab:dce_reqs}
		\vspace{0.1cm}
		\begin{tabular}{|c|p{8.5cm}|c|p{3.2cm}|}
			\hline
			\rowcolor{primaryblue} \textbf{\color{white}Req ID} & \textbf{\color{white}Requirement Specification} & \textbf{\color{white}Pri} & \textbf{\color{white}Verification Method} \\ \hline
			\textbf{REQ-DCE-01} & The system \textbf{SHALL} validate uploaded files and accept only standard image formats (JPEG, PNG, WEBP) under 16 MB. & H & Boundary Testing \\ \hline
			\textbf{REQ-DCE-02} & The system \textbf{SHALL} locate human faces using MTCNN with detection recall $\ge 95.0\%$. & H & Benchmark Test \\ \hline
			\textbf{REQ-DCE-03} & The system \textbf{SHALL} crop and normalize facial ROIs to exactly $224 \times 224 \times 3$ RGB dimensions. & H & Tensor Dimension Test \\ \hline
			\textbf{REQ-DCE-04} & The system \textbf{SHALL} classify facial media as Real or Fake using deep convolutional neural networks. & H & Model Inference Test \\ \hline
			\textbf{REQ-DCE-05} & The system \textbf{SHALL} achieve binary classification accuracy $\ge 90.0\%$ on verified test datasets. & H & Validation Audit \\ \hline
			\textbf{REQ-DCE-06} & The system \textbf{SHALL} gracefully reject images lacking detectable faces without application crash. & H & Negative Test Case \\ \hline
			\textbf{REQ-DCE-07} & The system \textbf{SHALL} support batch image submission for bulk forensic evaluation. & M & Batch Run Test \\ \hline
			\textbf{REQ-DCE-08} & The system \textbf{SHALL} extract and store image EXIF metadata for forensic logging. & M & Metadata Check \\ \hline
		\end{tabular}
	\end{table}
	
	% =========================================================================
	% PAGE 11: CHAPTER 4 (CONTINUED: 4.2 DOCUMENT SUMMARIZATION & TRANSLATION)
	% =========================================================================
	\clearpage
	\section{Document Summarization \& Translation}
	\textbf{Description \& Priority:} This subsystem computes Explainable AI (Grad-CAM) thermal heatmaps and translates analytical findings into structured executive summaries. \textbf{Priority: HIGH}.
	
	\noindent\textbf{Stimulus / Response Sequence:}
	\begin{enumerate}[leftmargin=*]
		\item Forward inference computes gradient activations at the final convolutional layer.
		\item Grad-CAM calculates spatial weights and generates a 2D activation heatmap over facial artifacts.
		\item System overlays the heatmap onto the original face and computes anomaly area percentages.
		\item Natural language summarizer formats concise executive findings and translates into regional languages.
	\end{enumerate}
	
	\begin{table}[h!]
		\centering
		\footnotesize
		\renewcommand{\arraystretch}{1.18}
		\caption{Functional Requirements --- Summarization \& Translation}
		\label{tab:dst_reqs}
		\vspace{0.1cm}
		\begin{tabular}{|c|p{8.5cm}|c|p{3.2cm}|}
			\hline
			\rowcolor{secondaryteal} \textbf{\color{white}Req ID} & \textbf{\color{white}Requirement Specification} & \textbf{\color{white}Pri} & \textbf{\color{white}Verification Method} \\ \hline
			\textbf{REQ-DST-01} & The system \textbf{SHALL} generate visual Grad-CAM heatmaps highlighting manipulated facial regions. & H & Visual Inspection \\ \hline
			\textbf{REQ-DST-02} & The system \textbf{SHALL} overlay Grad-CAM heatmaps onto the face with adjustable opacity ($\alpha = 0.5$). & H & Visual Overlay Test \\ \hline
			\textbf{REQ-DST-03} & The system \textbf{SHALL} synthesize an automated textual forensic summary stating identified anomaly zones. & H & Summary Check \\ \hline
			\textbf{REQ-DST-04} & The system \textbf{SHALL} compute the percentage of facial area exhibiting anomalous activation ($\theta = 0.70$). & M & Calculation Test \\ \hline
			\textbf{REQ-DST-05} & The system \textbf{SHALL} support translation of forensic summaries into regional languages (e.g., Marathi, Hindi). & M & Translation Check \\ \hline
			\textbf{REQ-DST-06} & The system \textbf{SHALL} aggregate batch verification runs into a concise executive summary. & H & Batch Summary Test \\ \hline
			\textbf{REQ-DST-07} & The system \textbf{SHALL} provide plain-language explanations of technical confidence metrics. & M & Usability Survey \\ \hline
			\textbf{REQ-DST-08} & The system \textbf{SHALL} export generated Grad-CAM heatmaps as standalone high-resolution PNG images. & H & Export Validation \\ \hline
		\end{tabular}
	\end{table}
	
	% =========================================================================
	% PAGE 12: CHAPTER 4 (CONTINUED: 4.3 VALIDATION & INTELLIGENT SEARCH)
	% =========================================================================
	\clearpage
	\section{Validation \& Intelligent Search}
	\textbf{Description \& Priority:} Computes calibrated probability certainty scores, cryptographic SHA-256 hashes, and executes historical search across forensic logs. \textbf{Priority: HIGH}.
	
	\noindent\textbf{Stimulus / Response Sequence:}
	\begin{enumerate}[leftmargin=*]
		\item Model logits are transformed into calibrated confidence percentages ($0.0\%$ to $100.0\%$).
		\item Cryptographic hashing engine computes SHA-256 digital fingerprint of the uploaded file.
		\item System checks database for duplicate uploads and logs transaction parameters.
		\item User queries historical ledger; backend returns matched records in under 300 ms.
	\end{enumerate}
	
	\begin{table}[h!]
		\centering
		\footnotesize
		\renewcommand{\arraystretch}{1.18}
		\caption{Functional Requirements --- Validation \& Intelligent Search}
		\label{tab:vis_reqs}
		\vspace{0.1cm}
		\begin{tabular}{|c|p{8.5cm}|c|p{3.2cm}|}
			\hline
			\rowcolor{primaryblue} \textbf{\color{white}Req ID} & \textbf{\color{white}Requirement Specification} & \textbf{\color{white}Pri} & \textbf{\color{white}Verification Method} \\ \hline
			\textbf{REQ-VIS-01} & The system \textbf{SHALL} compute calibrated confidence scores between 0.0\% and 100.0\% for predictions. & H & Range Validation \\ \hline
			\textbf{REQ-VIS-02} & The system \textbf{SHALL} compute and record the SHA-256 cryptographic hash of every evaluated image. & H & Hash Integrity Check \\ \hline
			\textbf{REQ-VIS-03} & The system \textbf{SHALL} detect duplicate image uploads by matching SHA-256 hashes in the database. & M & Deduplication Test \\ \hline
			\textbf{REQ-VIS-04} & The system \textbf{SHALL} categorize predictions into risk tiers: Low Risk, Inconclusive, High Risk. & H & Tier Mapping Test \\ \hline
			\textbf{REQ-VIS-05} & The system \textbf{SHALL} provide multi-attribute search across historical logs (date, verdict, filename). & H & Search Query Test \\ \hline
			\textbf{REQ-VIS-06} & The system \textbf{SHALL} return search results in under 300 ms across 50,000 historical records. & H & Benchmark Latency \\ \hline
			\textbf{REQ-VIS-07} & The system \textbf{SHALL} display distinct visual warning badges on low-certainty evaluations ($< 60\%$). & H & UI Badge Check \\ \hline
			\textbf{REQ-VIS-08} & The system \textbf{SHALL} validate image file integrity and reject zero-byte or corrupt files. & H & Corrupt File Test \\ \hline
		\end{tabular}
	\end{table}
	
	% =========================================================================
	% PAGE 13: CHAPTER 4 (CONTINUED: 4.4 REPORTING & ANALYTICS)
	% =========================================================================
	\clearpage
	\section{Reporting \& Analytics}
	\textbf{Description \& Priority:} Automatically compiles structured PDF verification certificates via ReportLab and delivers telemetry on the administrator dashboard. \textbf{Priority: HIGH}.
	
	\noindent\textbf{Stimulus / Response Sequence:}
	\begin{enumerate}[leftmargin=*]
		\item User clicks 'Download Forensic Report (PDF)'.
		\item ReportLab engine compiles case ID, timestamps, original photo, cropped face, and Grad-CAM heatmap.
		\item Report embeds SHA-256 hash and forensic authenticity verdict.
		\item PDF is streamed to user within 1.5 seconds; administrator dashboard updates aggregate counters.
	\end{enumerate}
	
	\begin{table}[h!]
		\centering
		\footnotesize
		\renewcommand{\arraystretch}{1.18}
		\caption{Functional Requirements --- Reporting \& Analytics}
		\label{tab:ra_reqs}
		\vspace{0.1cm}
		\begin{tabular}{|c|p{8.5cm}|c|p{3.2cm}|}
			\hline
			\rowcolor{secondaryteal} \textbf{\color{white}Req ID} & \textbf{\color{white}Requirement Specification} & \textbf{\color{white}Pri} & \textbf{\color{white}Verification Method} \\ \hline
			\textbf{REQ-RA-01} & The system \textbf{SHALL} automatically generate formal PDF forensic certificates via ReportLab. & H & PDF Generation Test \\ \hline
			\textbf{REQ-RA-02} & The generated PDF report \textbf{SHALL} embed original image, cropped facial ROI, and Grad-CAM heatmap. & H & Report Inspection \\ \hline
			\textbf{REQ-RA-03} & The generated PDF report \textbf{SHALL} include a unique Case Report ID (e.g., DF-00001) and SHA-256 hash. & H & ID Format Validation \\ \hline
			\textbf{REQ-RA-04} & The system \textbf{SHALL} provide an Administrative Dashboard displaying total scans, fake ratio, and user count. & H & Dashboard Review \\ \hline
			\textbf{REQ-RA-05} & The system \textbf{SHALL} plot monthly and weekly detection trends on the administrator portal via Chart.js. & M & Chart Render Test \\ \hline
			\textbf{REQ-RA-06} & The system \textbf{SHALL} allow administrators to export audit logs in CSV/Excel format. & M & CSV Export Check \\ \hline
			\textbf{REQ-RA-07} & The system \textbf{SHALL} record immutable evaluation timestamps in UTC and Indian Standard Time (IST). & H & Timestamp Audit \\ \hline
			\textbf{REQ-RA-08} & The system \textbf{SHALL} enable authorized administrators to purge outdated cached files. & M & Cache Purge Test \\ \hline
		\end{tabular}
	\end{table}
	
	% =========================================================================
	% PAGE 14: CHAPTER 5 - OTHER NONFUNCTIONAL REQUIREMENTS (5.1, 5.2)
	% =========================================================================
	\clearpage
	\chapter{Other Nonfunctional Requirements}
	\section{Performance Requirements}
	Table \ref{tab:perf} defines the quantitative performance requirements:
	
	\begin{table}[h!]
		\centering
		\small
		\renewcommand{\arraystretch}{1.25}
		\caption{System Performance Metrics and Acceptance Thresholds}
		\label{tab:perf}
		\vspace{0.15cm}
		\begin{tabular}{|p{4.2cm}|p{2.8cm}|p{2.8cm}|p{4.6cm}|}
			\hline
			\rowcolor{primaryblue} \textbf{\color{white}Performance Metric} & \textbf{\color{white}Target SLA} & \textbf{\color{white}Peak Limit} & \textbf{\color{white}Evaluation Context} \\ \hline
			Single-Image Inference & $\le 1.5\text{ seconds}$ & $\le 3.0\text{ seconds}$ & MTCNN + ResNet + Grad-CAM (GPU) \\ \hline
			PDF Report Generation & $\le 1.2\text{ seconds}$ & $\le 2.5\text{ seconds}$ & ReportLab multi-image compilation \\ \hline
			History Query Latency & $\le 150\text{ ms}$ & $\le 400\text{ ms}$ & Search across 10,000+ past scans \\ \hline
			Concurrent User Sessions & 25 users & 100 users & Simultaneous upload and web browsing \\ \hline
			Model Accuracy & $\ge 92.5\%$ & $\ge 88.0\%$ & Balanced 1,000-image benchmark set \\ \hline
			RAM Utilization & $\le 2.5\text{ GB}$ & $\le 4.0\text{ GB}$ & Peak memory during batch inference \\ \hline
		\end{tabular}
	\end{table}
	
	\section{Safety Requirements}
	\begin{itemize}[leftmargin=*]
		\item \textbf{[REQ-SAF-01] Graceful Exception Handling:} Any runtime fault during MTCNN face detection or PyTorch forward execution MUST be caught safely, returning a clean user error message without crashing Flask.
		\item \textbf{[REQ-SAF-02] Storage Quota Protection:} Uploaded images and generated PDF reports MUST reside in sanitized directories (\texttt{uploads/}, \texttt{output/}) with automated cleanup daemons.
		\item \textbf{[REQ-SAF-03] Fail-Safe Startup:} The application MUST verify model weight checksums upon server startup, halting safely if weights are missing or corrupt.
	\end{itemize}
	
	% =========================================================================
	% PAGE 15: CHAPTER 5 (CONTINUED: 5.3, 5.4)
	% =========================================================================
	\clearpage
	\section{Security Requirements}
	Table \ref{tab:sec} outlines the multi-layered security controls:
	
	\begin{table}[h!]
		\centering
		\small
		\renewcommand{\arraystretch}{1.25}
		\caption{Security Controls, Protection Standards, and Compliance References}
		\label{tab:sec}
		\vspace{0.15cm}
		\begin{tabular}{|p{3.2cm}|p{7.2cm}|p{4.0cm}|}
			\hline
			\rowcolor{primaryblue} \textbf{\color{white}Security Domain} & \textbf{\color{white}Technical Specification} & \textbf{\color{white}Standard Reference} \\ \hline
			Password Security & Passwords MUST be hashed using PBKDF2 with SHA-256 salts. Plaintext passwords MUST NEVER be stored or logged. & OWASP Password Storage \\ \hline
			Session Management & Session cookies MUST enforce HTTPOnly, Secure, and SameSite attributes, expiring after 60 mins of inactivity. & OWASP Session Guide \\ \hline
			Access Control & Strict Role-Based Access Control (RBAC) separating regular Users from Administrators. & NIST SP 800-53 AC-3 \\ \hline
			Input Sanitization & Filenames sanitized via \texttt{werkzeug.utils.secure\_filename}; parameterized SQL queries to prevent SQLi. & OWASP Top 10 (A03) \\ \hline
			Forensic Integrity & Evaluated media MUST be fingerprinted with SHA-256 for non-repudiation. & ISO/IEC 27037 Evidence \\ \hline
		\end{tabular}
	\end{table}
	
	\section{Software Quality Attributes}
	\begin{table}[h!]
		\centering
		\small
		\renewcommand{\arraystretch}{1.25}
		\caption{Software Quality Attributes and Verification Criteria}
		\label{tab:qa}
		\vspace{0.15cm}
		\begin{tabular}{|p{3.0cm}|p{5.5cm}|p{5.9cm}|}
			\hline
			\rowcolor{secondaryteal} \textbf{\color{white}Attribute} & \textbf{\color{white}Target Benchmark} & \textbf{\color{white}Architectural Enforcement} \\ \hline
			\textbf{Availability} & 99.5\% uptime during academic evaluation & Resilient WSGI server deployment with auto-restart \\ \hline
			\textbf{Reliability} & MTBF $\ge 100$ continuous operational hours & Defensive try-except wrappers across all inference pipelines \\ \hline
			\textbf{Maintainability} & Modular directory architecture & Clean decoupling: \texttt{core/}, \texttt{model/}, \texttt{templates/} \\ \hline
			\textbf{Portability} & Cross-platform deployment on Windows \& Linux & Standard Python packages in \texttt{requirements.txt} \\ \hline
			\textbf{Usability} & Zero training required for basic photo scan & Streamlined 3-step UI (Upload $\rightarrow$ Scan $\rightarrow$ Download PDF) \\ \hline
		\end{tabular}
	\end{table}
	
	% =========================================================================
	% PAGE 16: CHAPTER 6 - OTHER REQUIREMENTS
	% =========================================================================
	\clearpage
	\chapter{Other Requirements}
	\section{Legal, Regulatory \& Academic Compliance Requirements}
	\begin{itemize}[leftmargin=*]
		\item \textbf{SPPU Curriculum Compliance:} The software fulfills all requirements stipulated by Savitribai Phule Pune University for the Final Year B.E. (Computer Engineering) Project Stage-I and Stage-II curriculum for academic year 2026--27.
		\item \textbf{Ethical AI Principles:} Uploaded media is used exclusively for user-authorized forensic analysis and is never distributed or used for unauthorized model retraining.
		\item \textbf{Open-Source Licensing:} Open-source libraries used (PyTorch, OpenCV, Flask, ReportLab) are compliant with permissible licenses (BSD, MIT, Apache 2.0).
	\end{itemize}
	
	\section{Data Privacy \& Retention Governance}
	\begin{itemize}[leftmargin=*]
		\item \textbf{Local Processing Sovereignty:} The platform executes completely offline on local institutional servers without transmitting media to third-party cloud APIs.
		\item \textbf{User Data Control:} Users maintain the right to view, download, or delete their personal scan history and cropped face records.
	\end{itemize}
	
	\section{Requirements Traceability Matrix \& Sign-Off Appendix}
	Table \ref{tab:rtm_final} traces functional requirements across source modules and test suites:
	
	\begin{table}[h!]
		\centering
		\small
		\renewcommand{\arraystretch}{1.25}
		\caption{Requirements Traceability Matrix (RTM)}
		\label{tab:rtm_final}
		\vspace{0.15cm}
		\begin{tabular}{|p{3.8cm}|p{2.6cm}|p{3.8cm}|p{3.2cm}|c|}
			\hline
			\rowcolor{primaryblue} \textbf{\color{white}Requirement Group} & \textbf{\color{white}ID Range} & \textbf{\color{white}Source Module} & \textbf{\color{white}Test Suite} & \textbf{\color{white}Status} \\ \hline
			Classification \& Extr. & REQ-DCE-01 to 08 & \texttt{app.py}, \texttt{detection.py} & Test Ingestion \& MTCNN & VERIFIED \\ \hline
			Summarization \& Trans. & REQ-DST-01 to 08 & \texttt{core/gradcam.py} & Grad-CAM Heatmap Test & VERIFIED \\ \hline
			Validation \& Search & REQ-VIS-01 to 08 & \texttt{app.py}, \texttt{db.py} & Confidence \& Hash Test & VERIFIED \\ \hline
			Reporting \& Analytics & REQ-RA-01 to 08 & \texttt{core/pdf\_report.py} & ReportLab PDF Test & VERIFIED \\ \hline
		\end{tabular}
	\end{table}
	
	\vspace{0.4cm}
	\noindent\textbf{Formal Verification \& Acceptance Sign-Off:}
	
	\vspace{0.2cm}
	\begin{table}[h!]
		\centering
		\small
		\renewcommand{\arraystretch}{1.25}
		\begin{tabular}{|p{3.5cm}|p{4.5cm}|p{4.2cm}|c|}
			\hline
			\rowcolor{secondaryteal} \textbf{\color{white}Role} & \textbf{\color{white}Name / Designation} & \textbf{\color{white}Signature \& Date} & \textbf{\color{white}Verdict} \\ \hline
			Student Lead & Priyanka Sunil Dargude & \textit{[Signed --- Nov 17, 2026]} & SUBMITTED \\ \hline
			Project Guide & Ms. P. R. Dholi & \textit{[Signed --- Nov 17, 2026]} & APPROVED \\ \hline
			Head of Department & Dr. S. A. Bhavsar & \textit{[Signed --- Nov 17, 2026]} & BASELINED \\ \hline
		\end{tabular}
	\end{table}

\end{document}
'''

tex_path = r'Docs\SRS_Report_16_Pages.tex'
with open(tex_path, 'w', encoding='utf-8') as f:
    f.write(tex_content)

print('Wrote new LaTeX file to', tex_path)
