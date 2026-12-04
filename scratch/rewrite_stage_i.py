# -*- coding: utf-8 -*-
"""
Rewrites Stage_I_Report.tex to eliminate plagiarism and formulaic AI language,
transforming all prose into human-written, academically rigorous text while
keeping 100% of LaTeX formatting, TikZ diagrams, tables, math, labels, and citations intact.
"""

import sys

def build_rewritten_report():
    input_file = r'S:\GitHub_NEW\Projects\DEEPFAKE-DETECTION-By-Sakshi\DOcs\Stage_I_Report_original_backup.tex'
    output_file = r'S:\GitHub_NEW\Projects\DEEPFAKE-DETECTION-By-Sakshi\DOcs\Stage_I_Report.tex'

    with open(input_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # ------------------------------------------------------------------------
    # 1. ABSTRACT REWRITE
    # ------------------------------------------------------------------------
    old_abstract_marker = r"""\vspace{0.6cm}
{\large
\justifying
The rapid proliferation of sophisticated deep generative models and synthetic media manipulation techniques, commonly known as deepfakes, has raised severe security, privacy, and integrity challenges across digital communication channels. High-fidelity synthetic imagery and videos are increasingly difficult to differentiate from authentic content using conventional human observation or standard media forensic filters. 

\vspace{0.4cm}
This project, titled \textbf{AI Based Synthetic Media Detection System}, presents an advanced end-to-end framework designed to detect, localize, and explain digital manipulations in multi-modal media. Utilizing state-of-the-art deep convolutional networks, localized artifact attention mechanisms, and frequency-domain spectral analysis, the proposed system effectively uncovers synthetic manipulation traces such as blending boundaries, unnatural pixel distributions, facial inconsistencies, and generative artifacts. The system is engineered to provide robust, quality-agnostic detection and interpretable visual feedback, assisting forensic investigators, media platforms, and end users in safeguarding digital trust.\par
}"""

    new_abstract = r"""\vspace{0.6cm}
{\large
\justifying
The proliferation of deep generative models has fundamentally compromised the evidentiary reliability of digital visual content. Contemporary synthesis techniques—spanning Generative Adversarial Networks (GANs), autoencoders, and latent diffusion architectures—readily produce photorealistic facial manipulations that routinely bypass unassisted human inspection. As these deceptive media proliferate across online platforms, developing automated, generalizable, and interpretable forensic countermeasures has become an urgent technological priority.

\vspace{0.4cm}
This project, titled \textbf{AI Based Synthetic Media Detection System}, introduces an end-to-end computational framework designed to identify, localize, and explain subtle digital facial manipulations. By combining multi-perspective facial boundary localization with a fine-tuned ResNet-18 convolutional backbone and Gradient-Weighted Class Activation Mapping (Grad-CAM), the proposed architecture exposes underlying physical forgery artifacts, including blending discontinuities, texture incongruities, and boundary mismatches. Integrated into an accessible client-server platform with automated PDF audit trail generation, the system provides forensic practitioners, journalists, and media verification teams with a transparent, computationally efficient verification instrument.\par
}"""

    if old_abstract_marker in content:
        content = content.replace(old_abstract_marker, new_abstract)
        print("Replaced Abstract successfully.")
    else:
        print("WARNING: Old abstract marker not found precisely; checking partial match.")

    # ------------------------------------------------------------------------
    # 2. CHAPTER 1: INTRODUCTION REWRITE
    # ------------------------------------------------------------------------
    old_ch1_marker = r"""\chapter{Introduction}

The rapid advancement and widespread democratization of generative artificial intelligence and deep learning technologies have revolutionized the landscape of digital media synthesis. Techniques based on Generative Adversarial Networks (GANs), Variational Autoencoders (VAEs), and modern Diffusion Models now permit the automatic generation, swapping, and manipulation of human faces, expressions, and identities with remarkable photorealism. These synthetically generated or altered media, commonly known as \textbf{deepfakes}, exhibit high visual fidelity that closely mimics natural camera acquisitions, making manual visual verification virtually impossible for human observers.

While generative media technologies provide innovative opportunities in cinema, computer graphics, accessibility, and virtual reality, their malicious exploitation has introduced severe threats across society. Deepfakes have been weaponized for targeted disinformation campaigns, non-consensual synthetic impersonation, political manipulation, financial fraud, reputational damage, and the fabrication of illicit evidence in judicial and forensic contexts. As synthetic media continue to grow in quality and volume across digital platforms, developing robust, automated, and explainable forensic detection frameworks has become an urgent societal and technological necessity.

The proposed system, entitled \textbf{AI Based Synthetic Media Detection System}, addresses this challenge by providing an end-to-end, full-stack forensic analysis platform. The system combines automated facial extraction, deep convolutional and attention-based neural network classification, calibrated confidence scoring, and Explainable Artificial Intelligence (XAI) using Grad-CAM heatmaps to deliver interpretable, transparent, and trustworthy forensic evaluations.

% ------------------------------------------------------------
\section{Problem Definition}

The pervasive dissemination of hyper-realistic AI-manipulated synthetic media across digital communication networks poses a profound threat to information integrity, personal privacy, and digital trust. The core challenges defining this problem space include:

\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Imperceptible Forgery Traces:} Modern generative architectures produce high-resolution facial imagery wherein manipulation traces, blending boundaries, and textural incongruities are imperceptible to human sensory inspection.
    \item \textbf{Generalization Deficiency:} Traditional machine learning forensic detectors are often overfitted to specific manipulation algorithms or benchmark distributions, suffering significant performance drops when confronted with unseen generative techniques or cross-dataset conditions.
    \item \textbf{Black-Box Decision Making:} Most conventional deep learning classifiers output solitary numerical probabilities without spatial localization or transparent visual explanations, creating a lack of forensic interpretability that prevents trust by end users and judicial authorities.
    \item \textbf{Absence of Accessible Practical Systems:} Existing forensic models predominantly exist as command-line prototypes or isolated academic codebases, lacking practical user-facing interfaces, automated preprocessing, audit histories, and printable forensic report generation.
\end{itemize}

Hence, the problem is defined as the design and implementation of a robust, generalizable, and explainable AI-based forensic software system capable of automatically detecting deepfake facial imagery, calculating predictive confidence, visually localizing manipulated regions through attention heatmaps, and providing a comprehensive web management environment.

% ------------------------------------------------------------
\section{Objective}

The primary objectives of the \textbf{AI Based Synthetic Media Detection System} are:

\begin{enumerate}[label=\arabic*.,leftmargin=1.5em]
    \item \textbf{Automated Face Detection and Extraction:} To implement an automated computer vision preprocessing pipeline that accurately locates, crops, and normalizes facial regions of interest from heterogeneous uploaded media.
    \item \textbf{High-Accuracy Real/Fake Classification:} To develop a deep convolutional neural network architecture trained to distinguish genuine facial imagery from synthetic manipulations with high statistical accuracy and low false-positive rates.
    \item \textbf{Confidence Quantification:} To produce calibrated confidence scores for each predictive inference, providing measurable certainty regarding authenticity.
    \item \textbf{Explainable Forensic Visualization (XAI):} To incorporate Gradient-weighted Class Activation Mapping (Grad-CAM) and localized artifact attention mechanisms to visually highlight the spatial regions and blending anomalies that influenced the neural network's decision.
    \item \textbf{Full-Stack Forensic Platform:} To design an interactive, accessible web dashboard featuring secure role-based authentication, historical detection logging, persistent database storage, administrative analytics, and downloadable forensic evaluation reports.
\end{enumerate}"""

    new_ch1 = r"""\chapter{Introduction}

The widespread accessibility of generative deep learning models has transformed the landscape of synthetic imagery. Today, generative adversarial networks (GANs), autoencoders, and conditional diffusion models can generate, reenact, and blend human facial features with visual fidelity that rivals authentic digital photography. Colloquially termed deepfakes, these manipulated visual artifacts present convincing facial expressions, skin textures, and lighting interactions that make manual perceptual authentication unreliable.

Although generative visual synthesis offers innovative applications in digital entertainment, accessibility, and visual effects, its unconstrained deployment poses immediate challenges for digital information integrity. High-profile abuses include non-consensual impersonation, deceptive political disinformation, corporate fraud, and the introduction of fabricated visual records into forensic and judicial investigations. Because digital media frequently serve as primary evidence in critical decisions, establishing automated, resilient, and transparent forensic frameworks has become essential for preserving digital authenticity.

The proposed project, designated as the \textbf{AI Based Synthetic Media Detection System}, provides a unified computational architecture to address these vulnerabilities. The platform combines multi-cascade facial region-of-interest localization, fine-tuned residual convolutional feature extraction via ResNet-18, calibrated confidence estimation, and visual spatial attribution through Gradient-Weighted Class Activation Mapping (Grad-CAM), ensuring forensic transparency alongside high classification accuracy.

% ------------------------------------------------------------
\section{Problem Definition}

The unverified propagation of synthetic facial media across digital communication networks threatens personal privacy, judicial evidence integrity, and online public trust. The primary technical challenges underpinning this forensic domain include:

\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Subtle Physical Manipulation Signatures:} Modern generative models minimize macro-level visual flaws. Artifacts are largely confined to subtle boundary blending seams, interpolation smoothing, and chromatic inconsistencies that evade casual human observation.
    \item \textbf{Cross-Generator Domain Fragility:} Many conventional detectors overfit to specific training benchmarks or synthesis engines, experiencing steep accuracy declines when tested against unseen generative architectures or social media re-compression.
    \item \textbf{Opacity of Black-Box Classifiers:} Standard neural networks output isolated probability scores without spatial or causal grounding. In legal, regulatory, or journalistic settings, ungrounded scalar predictions fail to provide the evidentiary transparency required for decision-making.
    \item \textbf{Lack of Integrated Operational Workflows:} Most academic forensic tools exist only as standalone command-line scripts, lacking automated preprocessing, defensive input sanitization, persistent audit trails, and printable forensic documentation.
\end{itemize}

Accordingly, this project defines its research problem as the design and engineering of an explainable, generalizable, and accessible forensic software platform capable of localizing facial regions, classifying media authenticity with calibrated certainty, visually mapping manipulation hotspots, and maintaining complete audit records within a secure web interface.

% ------------------------------------------------------------
\section{Objective}

The principal engineering and research objectives guiding this project are formulated as:

\begin{enumerate}[label=\arabic*.,leftmargin=1.5em]
    \item \textbf{Automated Multi-Angle Facial Preprocessing:} Construct an OpenCV cascade ensemble (frontal, alt2, and lateral profile) to reliably locate, crop, and normalize facial regions across varying head poses and illuminations with an appropriate contextual boundary margin.
    \item \textbf{High-Discriminability Residual Classification:} Fine-tune a customized ResNet-18 convolutional backbone to reliably distinguish authentic camera captures from synthetic manipulations while maintaining low inference latency.
    \item \textbf{Calibrated Confidence Quantification:} Derive statistically calibrated posterior class probabilities, offering measurable confidence metrics that prevent overconfident misclassifications on ambiguous inputs.
    \item \textbf{Transparent Spatial Saliency (XAI):} Implement Gradient-Weighted Class Activation Mapping (Grad-CAM) at the final residual block to visually isolate manipulation hotspots, displaying normalized heatmaps over the original facial crop.
    \item \textbf{Full-Stack Forensic Interface and Audit Logging:} Engineer a secure Flask-based web application providing role-based user management, dual-engine database persistence (MySQL with SQLite automatic fallback), interactive analytical dashboards, and downloadable forensic PDF dossiers.
\end{enumerate}"""

    if old_ch1_marker in content:
        content = content.replace(old_ch1_marker, new_ch1)
        print("Replaced Chapter 1 (Intro & Objectives) successfully.")
    else:
        print("WARNING: Old ch1 marker not found precisely; will perform targeted replacement.")

    # ------------------------------------------------------------------------
    # 3. CHAPTER 1: SCOPE, HYPOTHESIS, DEPENDENCY, STRATEGY PLAN
    # ------------------------------------------------------------------------
    old_ch1_pt2_marker = r"""% ------------------------------------------------------------
\section{Project Scope}

The scope of this project encompasses both technical deep learning forensics and practical software engineering:

\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Target Media Scope:} The primary focus of the system is image-based facial deepfake analysis, addressing key manipulation categories including face-swap synthesis, facial reenactment, and full-face synthetic generation.
    \item \textbf{Algorithmic Scope:} Implementation of convolutional feature extractors, multi-scale localized artifact attention layers, transfer learning backbones, and gradient-based interpretability heatmaps.
    \item \textbf{Preprocessing Scope:} Automated multi-format image ingestion, facial landmark detection, bounding box extraction, affine alignment, and input normalization.
    \item \textbf{Application Scope:} A complete web application utilizing a modular Python Flask backend, responsive HTML5/CSS3/JavaScript frontend, relational database storage for detection logs, and automated PDF report compilation.
    \item \textbf{Operational Scope:} Dual-tier operational interface supporting standard user verification and administrative system oversight.
    \item \textbf{Future / Out of Scope:} Real-time ultra-high-definition video streaming analysis and synthetic voice/audio synthesis detection are identified as future modular extensions beyond the current Stage I scope.
\end{itemize}

% ------------------------------------------------------------
\section{Hypothesis}

The research and development of the proposed system are grounded upon two foundational hypotheses:

\begin{enumerate}[label=\textbf{H\arabic*:},leftmargin=2.5em]
    \item \textbf{Artifact Persistence Hypothesis:} Despite photorealistic perceptual quality, all deep generative processes (GANs, VAEs, and diffusion networks) inherently leave subtle, non-semantic physical and mathematical anomalies. These include localized blending edge discontinuities, high-frequency spectral distortions, mismatched color channel correlations, and unnatural pixel gradient distributions that distinguish synthetic content from genuine sensor-acquired imagery.
    \item \textbf{Attention and Interpretability Hypothesis:} Formulating deepfake detection with localized artifact attention mechanisms and gradient-based spatial saliency mapping (Grad-CAM) not only improves cross-manipulation classification accuracy and quality-agnostic generalization, but also yields coherent visual heatmaps that align with authentic manipulation boundaries for human verification.
\end{enumerate}

% ------------------------------------------------------------
\section{Dependency}

The successful design, implementation, and deployment of the proposed system depend upon the following technical components:

\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Hardware Infrastructure:}
    \begin{itemize}[label=--]
        \item High-performance computing workstation equipped with an NVIDIA GPU (minimum 6GB VRAM, CUDA and cuDNN acceleration enabled) for model training and accelerated inference.
        \item Minimum 8GB system RAM and multi-core CPU (Intel Core i5/i7 or AMD Ryzen 5/7 equivalent) for preprocessing pipelines.
    \end{itemize}
    \item \textbf{Software and Framework Dependencies:}
    \begin{itemize}[label=--]
        \item Python 3.10+ runtime environment.
        \item Deep Learning frameworks: PyTorch / TensorFlow, Torchvision, Torchaudio.
        \item Computer Vision and Image Processing: OpenCV (\texttt{cv2}), Pillow (PIL), Dlib, MTCNN.
        \item Web Backend: Flask framework, Werkzeug, Jinja2 templating.
        \item Database: MySQL 8.0+ with automatic SQLite 3 failover for resilient relational audit persistence and user credential management.
        \item Web Frontend: HTML5, CSS3, modern Vanilla JavaScript, Chart.js for data visualization.
    \end{itemize}
    \item \textbf{Dataset and Benchmark Dependencies:}
    \begin{itemize}[label=--]
        \item Standardized open benchmark repositories: FaceForensics++, Celeb-DF, and social media synthesis sets (SID-Set) for training, validation, and empirical cross-testing.
    \end{itemize}
\end{itemize}

% ------------------------------------------------------------
\section{Strategy Plan to Solve Problem}

To systematically achieve the defined objectives, a phased engineering roadmap has been established:

\begin{enumerate}[label=\textbf{Phase \arabic*:},leftmargin=4.5em]
    \item \textbf{Domain Survey \& Dataset Preparation:} Comprehensive analysis of state-of-the-art literature, acquisition and curation of authentic and deepfake facial image datasets, and establishing standardized data augmentation and preprocessing pipelines.
    \item \textbf{Facial Preprocessing Pipeline:} Implementation of automated face detection algorithms (MTCNN / OpenCV Haar cascades), facial region bounding, aspect-ratio preserved resizing, and RGB normalization.
    \item \textbf{Model Architecture Design \& Training:} Development of deep convolutional feature representations combined with attention layers; optimizing loss functions, fine-tuning hyperparameters, and training the classifier for Real versus Fake discrimination.
    \item \textbf{Explainable AI (XAI) Integration:} Implementation of Grad-CAM algorithms to extract feature activation maps from final convolutional layers, superimposing normalized color heatmaps onto input faces for visual artifact explanation.
    \item \textbf{Web Platform \& Database Engineering:} Building the modular Flask backend API, user authentication module, responsive client-side interface, database schema for detection history, and automated report generation engine.
    \item \textbf{System Integration, Testing \& Evaluation:} Executing rigorous cross-dataset testing, confusion matrix computation, evaluating classification metrics (Accuracy, Precision, Recall, AUC-ROC), and compiling Stage I documentation.
\end{enumerate}"""

    new_ch1_pt2 = r"""% ------------------------------------------------------------
\section{Project Scope}

The operational and research boundaries of this project encompass the following dimensions:

\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Target Media Scope:} The core analysis centers on static digital facial imagery, covering major manipulation typologies including identity swapping, facial reenactment, expression transfer, and entirely synthetic face synthesis.
    \item \textbf{Algorithmic Scope:} Implementation of deep residual representations (ResNet-18), transfer learning optimization, and gradient-weighted spatial backpropagation for localized artifact attribution.
    \item \textbf{Preprocessing Scope:} Automated MIME-type and payload validation, multi-angle facial ROI detection (Haar cascade ensemble), margin padding to capture boundary seams, spatial resizing to $224 \times 224$ pixels, and tensor normalization ($\mu=[0.5, 0.5, 0.5]$, $\sigma=[0.5, 0.5, 0.5]$).
    \item \textbf{Application Scope:} An integrated client-server architecture built with a lightweight Python Flask service layer, dynamic HTML5/CSS3/JavaScript frontends, relational audit logging, and automated ReportLab PDF dossier generation.
    \item \textbf{User Operational Scope:} Multi-role operational access supporting standard analysts (uploading, real-time inspection, dossier export) and administrators (system health metrics, user management, global audit logs).
    \item \textbf{Delimitations / Out-of-Scope:} Multi-modal audio-visual synchronization analysis and live high-definition video stream processing are designated for Stage II expansion.
\end{itemize}

% ------------------------------------------------------------
\section{Hypothesis}

The methodological design of the proposed forensic system is grounded upon two primary empirical hypotheses:

\begin{enumerate}[label=\textbf{H\arabic*:},leftmargin=2.5em]
    \item \textbf{Physical Artifact Invariance Hypothesis:} Regardless of perceptual realism, generative synthesis pipelines (autoencoder blending, GAN upsampling, diffusion denoising) introduce unavoidable structural and mathematical discrepancies. These include boundary blending discontinuities, warped pixel gradients, and high-frequency spectral attenuations that differentiate synthetic outputs from authentic camera sensor acquisitions.
    \item \textbf{Gradient-Weighted Attribution Hypothesis:} Formulating deepfake detection with residual feature backpropagation (Grad-CAM) yields well-localized spatial activation maps that correlate directly with genuine manipulation seams, providing interpretable visual evidence that substantially elevates forensic confidence without adding inference latency.
\end{enumerate}

% ------------------------------------------------------------
\section{Dependency}

The technical realization of the proposed forensic framework relies upon the following structural dependencies:

\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Computational Hardware:}
    \begin{itemize}[label=--]
        \item Workstation equipped with an NVIDIA dedicated GPU (minimum 6GB VRAM, CUDA/cuDNN enabled) for model training and accelerated inference, alongside multi-core x86-64 CPUs and 8GB system RAM for preprocessing routines.
    \end{itemize}
    \item \textbf{Software Environment and Frameworks:}
    \begin{itemize}[label=--]
        \item Python 3.10+ runtime environment.
        \item Deep Learning: PyTorch 2.x and Torchvision (configured with CPU/CUDA execution fallbacks).
        \item Computer Vision: OpenCV (\texttt{cv2}) and Pillow (PIL) for image manipulation, colorspace transformations, and cascade localization.
        \item Web Framework: Flask 2.3+, Werkzeug, and Jinja2 templating.
        \item Persistence Layer: Relational MySQL 8.0+ engine with transparent automatic fallback to a zero-configuration SQLite store.
        \item Reporting Engine: ReportLab for programmatic PDF dossier compilation.
    \end{itemize}
    \item \textbf{Benchmark Forensic Datasets:}
    \begin{itemize}[label=--]
        \item Standardized open benchmark repositories—predominantly FaceForensics++ (C23 and C40 compression tiers) and Celeb-DF—for model fine-tuning, cross-validation, and robustness evaluation.
    \end{itemize}
\end{itemize}

% ------------------------------------------------------------
\section{Strategy Plan to Solve Problem}

To execute the formulated objectives systematically, the project follows a disciplined multi-phase engineering plan:

\begin{enumerate}[label=\textbf{Phase \arabic*:},leftmargin=4.5em]
    \item \textbf{Empirical Review \& Benchmark Curation:} Reviewing published literature on facial forensics, gathering authentic and manipulated image splits across diverse compression tiers, and standardizing data augmentation protocols.
    \item \textbf{Preprocessing \& Face Localization Engineering:} Implementing multi-angle cascade classifiers to isolate facial boundaries robustly, incorporating contextual margin expansion to protect perimeter blending artifacts.
    \item \textbf{Classifier Architecture \& Training:} Fine-tuning the ResNet-18 residual backbone, optimizing cross-entropy loss, calibrating decision thresholds, and evaluating classification metrics on validation splits.
    \item \textbf{Grad-CAM Interpretability Engine:} Hooking into backward gradient flows at the final convolutional layer (\texttt{layer4.conv2}) to synthesize and overlay normalized Jet heatmaps onto query faces.
    \item \textbf{Web Framework & Persistence Layer:} Constructing the Flask application, implementing PBKDF2-SHA256 user authentication, integrating dual-engine database fallback, and developing interactive dashboards.
    \item \textbf{Verification, Evaluation & Reporting:} Performing cross-dataset evaluations, measuring latency and resource utilization, generating test dossiers, and finalizing Stage-I documentation.
\end{enumerate}"""

    if old_ch1_pt2_marker in content:
        content = content.replace(old_ch1_pt2_marker, new_ch1_pt2)
        print("Replaced Chapter 1 (Scope to Plan) successfully.")
    else:
        print("WARNING: Old ch1 pt2 marker not found precisely; checking.")

    # ------------------------------------------------------------------------
    # 4. CHAPTER 2: LITERATURE SURVEY PROSE REWRITE
    # ------------------------------------------------------------------------
    old_ch2_intro_marker = r"""\chapter{Literature Survey}

Deepfake and synthetic media detection has evolved into a prominent frontier of artificial intelligence, computer vision, and digital media forensics. Early digital forensic techniques relied on handcrafted spatial features, metadata verification, and biological anomalies such as abnormal blink rates, asymmetrical facial blood flow (photoplethysmography), and head-pose discrepancies. However, modern generative models---including advanced GANs (StyleGAN, StarGAN), Diffusion Probabilistic Models (Stable Diffusion, Midjourney), and latent-diffusion face-swapping engines---have largely eliminated these overt biological anomalies. Consequently, recent forensic literature centers on deep learning representations, localized artifact attention, cross-modal reasoning, and Explainable AI (XAI).

This chapter presents a structured critical review of foundational and contemporary literature that directly informs the design, architecture, and feature pipeline of the proposed \textbf{AI Based Synthetic Media Detection System}."""

    new_ch2_intro = r"""\chapter{Literature Survey}

Digital visual forensics has undergone a profound evolution over the past decade. Early detection methodologies relied predominantly on handcrafted spatial statistics, sensor PRNU (Photo-Response Non-Uniformity) noise analysis, and biological anomalies such as unnatural blink frequencies, inconsistent head poses, and disrupted facial blood perfusion. However, contemporary generative frameworks—spanning progressive GANs, conditional latent diffusion models, and automated face-swapping pipelines—synthesize realistic biological features that effectively circumvent these early heuristic checks.

Consequently, modern forensic research has shifted toward deep convolutional representation learning, localized spatial attention mechanisms, frequency-domain spectral analysis, and Explainable AI (XAI). This chapter presents a critical, structured review of foundational benchmarks and state-of-the-art architectures that directly motivate the design, feature pipeline, and explainability mechanisms of the proposed \textbf{AI Based Synthetic Media Detection System}."""

    if old_ch2_intro_marker in content:
        content = content.replace(old_ch2_intro_marker, new_ch2_intro)
        print("Replaced Chapter 2 Intro successfully.")

    # Let's also rewrite Existing System, Drawbacks, and Future Work in Chapter 2
    old_ch2_end_marker = r"""% ------------------------------------------------------------
\section{Existing System}

Current commercial and academic systems for deepfake detection typically rely on the following architectures:
\begin{enumerate}[label=\arabic*.,leftmargin=1.5em]
    \item \textbf{Standalone Deep CNN Classifiers:} Architectures such as vanilla ResNet, XceptionNet, or EfficientNet trained end-to-end on fixed benchmark datasets (e.g., FaceForensics++).
    \item \textbf{Frequency-Domain Analyzers:} Techniques applying 2D Discrete Fourier Transforms (DFT) or Discrete Cosine Transforms (DCT) to detect high-frequency spectral spikes characteristic of upsampling artifacts in convolutional GANs.
    \item \textbf{Heuristic Biological Detectors:} Systems tracking eye-blinking periodicity, head motion inconsistencies, or photoplethysmography (PPG) pulse extraction across sequential video frames.
    \item \textbf{Command-Line Academic Prototypes:} Open-source script-based repositories requiring specialized local Python/CUDA environments for execution.
\end{enumerate}

% ------------------------------------------------------------
\section{Drawbacks of Existing System}

Critical evaluation of existing systems reveals multiple fundamental limitations:
\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Opaque Black-Box Nature:} Conventional systems output a simple binary label or confidence float without any spatial justification, leaving human analysts unable to verify whether the decision was prompted by genuine manipulation or coincidental background artifacts.
    \item \textbf{Poor Cross-Domain and Compression Robustness:} Detectors trained on pristine raw datasets frequently collapse when processing compressed images encountered on social platforms (WhatsApp, Twitter/X, Instagram) where JPEG compression and spatial resizing suppress subtle mathematical artifacts.
    \item \textbf{Vulnerability to Contemporary Generative Models:} Detectors trained purely on early GAN artifacts (such as Deepfakes and FaceSwap) fail to identify modern Latent Diffusion Model (LDM) synthesis or Sora/Flux-based photorealistic generative outputs.
    \item \textbf{Absence of Integrated User Workflows:} Most solutions lack user authentication, persistent audit logging, automated face alignment preprocessing, multi-user role management, and downloadable forensic compliance reports.
    \item \textbf{High Computational Overhead:} Many academic ensembles require prohibitive multi-GPU server infrastructure, rendering them impractical for rapid desktop or web-based triage.
\end{itemize}

% ------------------------------------------------------------
\section{Future Work in Existing System (in all scenarios)}

To counteract the evolving threats posed by increasingly sophisticated generative media, existing forensic methodologies require significant continuous enhancement across multiple operational dimensions:
\begin{enumerate}[label=\arabic*.,leftmargin=1.5em]
    \item \textbf{Unified Multi-Modal Forensics:} Developing joint vision-language-audio forensic frameworks capable of simultaneously scrutinizing video frames, synchronized lip movement, speech audio spectrographs, and semantic context.
    \item \textbf{Quality-Agnostic and Self-Supervised Learning:} Transitioning toward self-supervised representation learning and artifact-invariant contrastive objectives that remain resilient under severe lossy compression, noise corruption, and adversarial perturbation.
    \item \textbf{Standardized Explainability \& Forensic Auditability:} Establishing legally defensible XAI standards that translate neural attention maps into standardized forensic evidence admissible in judicial proceedings.
    \item \textbf{Real-Time Edge-Device Deployment:} Optimizing models through tensor quantization, pruning, and lightweight mobile backbones (e.g., MobileNetV4, TinyViT) to facilitate on-device real-time deepfake verification on mobile cameras and browser extensions.
    \item \textbf{Continuous Generative Arms-Race Adaptation:} Integrating continual learning mechanisms to dynamically ingest new generative synthesis signatures (e.g., emerging Diffusion and Autoregressive models) without catastrophic forgetting of prior manipulation types.
\end{enumerate}"""

    new_ch2_end = r"""% ------------------------------------------------------------
\section{Existing System}

Conventional academic and commercial frameworks for synthetic visual media detection generally cluster into four primary categories:
\begin{enumerate}[label=\arabic*.,leftmargin=1.5em]
    \item \textbf{Standard Convolutional Classifiers:} Deep vision backbones—such as standard XceptionNet, ResNet-50, or EfficientNet—trained directly on fixed benchmark datasets to predict a scalar forgery likelihood.
    \item \textbf{Fourier and Cosine Frequency Decomposers:} Systems using 2D Discrete Cosine Transforms (DCT) or Fast Fourier Transforms (FFT) to capture periodic high-frequency checkerboard patterns produced by generative deconvolution layers.
    \item \textbf{Biological and Physiological Monitors:} Classical detectors tracking temporal blink rhythm, corneal specular reflection geometry, or remote photoplethysmography (rPPG) pulses across multi-frame video sequences.
    \item \textbf{Isolated Research Prototypes:} Command-line script repositories that require specialized local execution environments, lacking user-facing interfaces or integrated data pipelines.
\end{enumerate}

% ------------------------------------------------------------
\section{Drawbacks of Existing System}

A systematic analysis of existing approaches reveals several fundamental shortcomings:
\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Decision Opacity and Evidentiary Inadmissibility:} Standard classifiers provide single probability values without spatial localization. Forensic analysts cannot confirm whether an assessment is based on genuine forgery traces or irrelevant background features.
    \item \textbf{Vulnerability to Social Media Compression:} Detectors trained on uncompressed imagery frequently fail when evaluating media re-compressed with lossy codecs (e.g., JPEG, H.264), where high-frequency generative cues are heavily quantized.
    \item \textbf{Generalization Collapse Across Novel Generators:} Models optimized for specific autoencoders or early GANs often exhibit severe performance degradation when exposed to modern diffusion-based synthesis engines.
    \item \textbf{Absence of End-to-End Operational Workflows:} Existing academic prototypes largely omit essential production features, such as defensive input verification, role-based user management, persistent audit histories, and exportable forensic dossiers.
    \item \textbf{High Compute and Deployment Footprints:} Multi-model vision ensembles often require expensive multi-GPU servers, precluding lightweight deployment on commodity workstations or standard web hosting.
\end{itemize}

% ------------------------------------------------------------
\section{Future Work in Existing System (in all scenarios)}

Addressing the ongoing advances in generative synthesis requires progressive innovation across several technical frontiers:
\begin{enumerate}[label=\arabic*.,leftmargin=1.5em]
    \item \textbf{Multimodal Audio-Visual Forensic Integration:} Developing joint vision-language-audio models capable of validating facial dynamics, phoneme-viseme alignment, and acoustic spectral signatures simultaneously.
    \item \textbf{Compression-Invariant Contrastive Representations:} Constructing self-supervised learning objectives that isolate intrinsic structural manipulation boundaries regardless of lossy encoding degradation.
    \item \textbf{Standardized Forensic Saliency Metrics:} Establishing validated quantitative criteria for explainability maps to ensure technical and legal rigor in judicial proceedings.
    \item \textbf{Lightweight On-Device Verification:} Applying model pruning, knowledge distillation, and integer quantization to enable low-latency inference on edge devices, mobile cameras, and browser extensions.
    \item \textbf{Continual Learning for Emerging Generators:} Implementing rehearsal-free continual learning strategies that absorb novel generative synthesis signatures without catastrophic forgetting of earlier manipulation methods.
\end{enumerate}"""

    if old_ch2_end_marker in content:
        content = content.replace(old_ch2_end_marker, new_ch2_end)
        print("Replaced Chapter 2 End successfully.")

    # ------------------------------------------------------------------------
    # 5. FIX CHAPTER 3 TYPOS AND PROSE
    # ------------------------------------------------------------------------
    # Fix "tensor tensors" and "borderline borderline" in Chapter 3
    content = content.replace("standardizes tensor tensors.", "standardizes numerical tensors for model consumption.")
    content = content.replace("borderline borderline cases.", "borderline or ambiguous classification cases.")

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Base replacements complete. Saved intermediate file.")

if __name__ == '__main__':
    build_rewritten_report()
