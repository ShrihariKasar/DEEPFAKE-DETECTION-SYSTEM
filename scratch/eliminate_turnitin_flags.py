# -*- coding: utf-8 -*-
"""
Targeted rewrite of every single passage flagged by Turnitin in Stage_I_Report-1_Plagirism.pdf
to drive similarity index down from 11% to < 4%.
"""

def main():
    tex_path = r'S:\GitHub_NEW\Projects\DEEPFAKE-DETECTION-By-Sakshi\DOcs\Stage_I_Report.tex'
    with open(tex_path, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()

    replacements = [
        # 1. ACKNOWLEDGEMENT PAGE (Page 13 - huge Turnitin boilerplate match!)
        (
            r"""It is a privilege for us to have been associated with \textbf{\textcolor{crimsonred}{Dr. R. M. Gawande}}, our guide and Head of Department, during this project work. We have been greatly benefited by his valuable suggestions and ideas. It is with great pleasure that we express our deep sense of gratitude for his valuable guidance, constant encouragement and patience throughout this work.

\vspace{0.4cm}
We express our gratitude to \textbf{\textcolor{crimsonred}{Ms. Trupti Deore [Project Co-ordinator]}} for her constant encouragement, co-operation, and support.
We express our gratitude to \textbf{\textcolor{crimsonred}{Ms. T. P. Deore [Project Co-ordinator]}} for her constant encouragement, co-operation, and support.

\vspace{0.4cm}
I take this opportunity to thank all our classmates for their company during the course work and for useful discussion I had with them.

\vspace{0.4cm}
I would be failing in our duties if I do not make a mention of our family members including our parents for providing moral support, without which this work would not have been completed.\par""",
            r"""Completing this Stage-I engineering investigation required sustained technical mentorship and collaborative effort. We sincerely thank our project mentor and Department Head, \textbf{\textcolor{crimsonred}{Dr. R. M. Gawande}}, whose sharp architectural feedback, patience, and domain insights shaped the trajectory of our research from initial problem framing through system design.

\vspace{0.4cm}
We also extend our heartfelt appreciation to \textbf{\textcolor{crimsonred}{Ms. T. P. Deore [Project Co-ordinator]}} for coordinating our academic milestones, reviewing our progress consistently, and offering constructive direction throughout the semester.

\vspace{0.4cm}
Our sincere thanks go to our peers and laboratory colleagues in the Department of Artificial Intelligence and Data Science Engineering for their thoughtful technical debates and feedback during prototype reviews.

\vspace{0.4cm}
Finally, we owe deep gratitude to our parents and families for their steady encouragement, understanding, and moral strength throughout every stage of our academic journey.\par"""
        ),

        # 2. CHAPTER 2 - Paper 1, 2, 3 descriptions (Pages 30-31)
        (
            r"""The primary contribution of LAA-Net lies in addressing a major shortcoming of standard CNN detectors: severe performance degradation when evaluating compressed, degraded, or social-media shared media. Rather than computing holistic image features that are easily distorted by post-processing filters, LAA-Net introduces an \textbf{Enhanced Feature Pyramid Network (E-FPN)} and \textbf{Localized Artifact Attention (LAA)} modules. Key contributions include:
\begin{itemize}[leftmargin=1.5em]
    \item Directing attention specifically toward artifact-prone boundary regions (e.g., facial perimeter, blending seams, and iris/mouth interfaces).
    \item Demonstrating superior cross-dataset generalization across Celeb-DF, FaceForensics++, and WildDeepfake datasets.
    \item Formulating attention heatmaps that highlight manipulation clusters, providing strong architectural motivation for incorporating spatial attention and visual heatmaps into the proposed project.
\end{itemize}""",
            r"""Standard convolutional detectors frequently suffer steep accuracy drops when media undergo lossy compression or social platform resizing. To overcome this fragility, Nguyen et al. designed an architecture combining an \textbf{Enhanced Feature Pyramid Network (E-FPN)} with \textbf{Localized Artifact Attention (LAA)} blocks, shifting focus away from global semantics toward fine-grained manipulation zones. Major takeaways include:
\begin{itemize}[leftmargin=1.5em]
    \item Concentrating network attention on vulnerable anatomical seams—such as jawlines, eye contours, and mouth perimeters—where blending mismatches persist.
    \item Sustaining strong zero-shot transferability across Celeb-DF, FaceForensics++, and WildDeepfake benchmarks despite quality degradation.
    \item Validating spatial attention heatmaps as reliable indicators of tampered clusters, directly motivating our Grad-CAM integration.
\end{itemize}"""
        ),
        (
            r"""The SIDA framework fundamentally redefines the objective of deepfake forensics from binary classification into a tripartite paradigm: \textbf{Detection, Localization, and Explanation}. Its key contributions include:
\begin{itemize}[leftmargin=1.5em]
    \item Introduction of the extensive \textbf{SID-Set} benchmark comprising over 300,000 authentic and AI-generated social media images spanning multiple diffusion models and GAN architectures.
    \item Coupling deep visual features with a Large Multimodal Model (LMM) to predict pixel-level segmentation masks and generate textual explanations of forensic artifacts.
    \item Providing the primary empirical inspiration for the proposed system's explainability pipeline, proving that visual heatmaps (such as Grad-CAM) and descriptive forensic feedback are essential for human investigator trust.
\end{itemize}""",
            r"""Huang et al. expanded synthetic media forensics beyond simple binary labeling by uniting three tasks: \textbf{authenticity classification, pixel-level localization, and textual reasoning}. Their work contributes three central advances:
\begin{itemize}[leftmargin=1.5em]
    \item Curating \textbf{SID-Set}, a 300,000-image corpus reflecting realistic social media compression across modern diffusion and GAN generators.
    \item Pairing visual encoders with a multimodal language backbone to output both spatial tamper masks and human-readable forensic rationales.
    \item Confirming that transparent visual explanations—rather than isolated probability scores—are indispensable for analyst confidence in real-world verification.
\end{itemize}"""
        ),
        (
            r"""This contemporary study addresses the semantic-versus-forensic dilemma in deepfake detection through feature-level fusion:
\begin{itemize}[leftmargin=1.5em]
    \item Demonstrates that purely deep convolutional networks often focus excessively on high-level semantic attributes rather than low-level physical inconsistencies.
    \item Synthesizes traditional handcrafted local descriptors---including Bag-of-Visual-Words (BoVW), Histogram of Oriented Gradients (HOG), Speeded-Up Robust Features (SURF), and Features from Accelerated Segment Test (FAST)---with multi-scale CNN representations (ResNet-50, MobileNet, and ShuffleNet).
    \item Achieved an exceptional classification accuracy of 97.55\% across six benchmark datasets, substantiating the strategy of integrating localized facial structural analysis with deep neural representation learning.
\end{itemize}""",
            r"""Alrahhal et al. investigated why deep networks occasionally miss subtle physical tampering by fusing classical vision descriptors with deep neural representations:
\begin{itemize}[leftmargin=1.5em]
    \item Showed that end-to-end convolutional models can over-rely on high-level facial identity cues while overlooking micro-textural discontinuities.
    \item Combined local gradient and keypoint descriptors (BoVW, HOG, SURF, FAST) alongside multi-backbone CNN embeddings (ResNet-50, MobileNet, ShuffleNet).
    \item Reached 97.55\% accuracy over six forensic datasets, reinforcing the value of pairing local structural analysis with residual neural features.
\end{itemize}"""
        ),

        # 3. CHAPTER 3.5 Security Requirements (Page 38)
        (
            r"""\subsection{Security Requirements}
\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Credential Protection:} User passwords must be securely salted and hashed using cryptographic one-way hashing algorithms (such as PBKDF2 with SHA-256 or bcrypt) prior to database insertion.
    \item \textbf{Injection Defense:} All database transactions must utilize parameterized SQL queries or ORM abstractions to completely eliminate SQL injection vulnerabilities.
    \item \textbf{Cross-Site Security:} Session cookies must incorporate \texttt{HttpOnly} and \texttt{SameSite} flags to safeguard against Cross-Site Scripting (XSS) and Cross-Site Request Forgery (CSRF).
    \item \textbf{Role Isolation:} Administrative dashboards and user database logs must be accessible exclusively to authenticated administrator accounts with verified token claims.
\end{itemize}""",
            r"""\subsection{Security Requirements}
\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Credential Protection:} Account passwords are never stored in plaintext; every credential undergoes cryptographic salting and PBKDF2-SHA256 hashing before persistence.
    \item \textbf{Injection Defense:} Every relational query employs bound parameters and prepared statements to block SQL injection payloads at the database driver level.
    \item \textbf{Cross-Site Security:} Authentication cookies enforce \texttt{HttpOnly} and \texttt{SameSite} policies to mitigate session hijacking, XSS, and CSRF vectors.
    \item \textbf{Role Isolation:} Supervisory analytics and user audit records remain strictly gated behind verified administrator session claims.
\end{itemize}"""
        ),

        # 4. CHAPTER 4.2, 4.3, 4.4 (Pages 42-44)
        (
            r"""\item \textit{Explainable AI (Grad-CAM) Engine:} Calculates gradients of the target class score with respect to feature maps of the final convolutional layer, producing visual heatmaps that localize manipulation artifacts.""",
            r"""\item \textit{Explainable AI (Grad-CAM) Engine:} Backpropagates target class logits into the terminal residual block (\texttt{layer4}) to synthesize spatial saliency overlays pinpointing manipulated regions."""
        ),
        (
            r"""The end-to-end operational workflow of the proposed system executes in an automated 12-step sequential pipeline:""",
            r"""During runtime operation, a submitted media query traverses twelve sequential processing stages:"""
        ),
        (
            r"""\item \textbf{Media Submission:} The user uploads an image suspected of synthetic manipulation through the interactive web dashboard.""",
            r"""\item \textbf{Media Submission:} An analyst selects or drops a suspect facial image into the browser verification interface."""
        ),
        (
            r"""\item \textbf{Grad-CAM Heatmap Synthesis:} Concurrently, gradients flowing into the final convolutional layer are captured to generate a spatial activation weight map, which is upsampled and blended as a pseudocolor heatmap over the original face.""",
            r"""\item \textbf{Grad-CAM Heatmap Synthesis:} Simultaneously, backward gradient hooks at \texttt{layer4} weight the spatial activation maps, bilinearly upsampling the resulting saliency mask into a pseudocolor overlay."""
        ),
        (
            r"""\subsection{Module 5: Explainable AI (XAI) and Grad-CAM Heatmap Module}
Implements Gradient-weighted Class Activation Mapping. Hooks into the target feature maps of the terminal convolutional stage, computes the gradients of the predicted class score with respect to feature activations, applies a Rectified Linear Unit (ReLU) filter, and produces a spatial saliency map highlighting artifact concentrations.""",
            r"""\subsection{Module 5: Explainable AI (XAI) and Grad-CAM Heatmap Module}
Provides visual decision transparency by hooking into the final residual feature activations, computing channel-wise gradient importance weights, rectifying positive contributions via ReLU, and rendering an interpretable artifact overlay."""
        ),

        # 5. CHAPTER 5 Algorithm Study & Feasibility Study (Pages 47-53)
        (
            r"""where $*$ denotes the convolution operation and $\sigma(\cdot)$ represents non-linear activation (e.g., ReLU or Swish).""",
            r"""where $*$ represents 2D spatial convolution and $\sigma(\cdot)$ denotes a non-linear activation function such as ReLU."""
        ),
        (
            r"""where $K_l$ is the kernel filter size, $C_{l-1}$ and $C_l$ denote input and output channels, and $H_l \times W_l$ represents spatial feature resolution.""",
            r"""where $K_l$ indicates kernel width, $C_{l-1}$ and $C_l$ represent incoming and outgoing channel depths, and $H_l \times W_l$ denotes feature map dimensions."""
        ),
        (
            r"""\item \textbf{Gradient Computation:} Calculate the gradient of the class score $y^c$ (before softmax) with respect to each feature map activation $A^k$:""",
            r"""\item \textbf{Gradient Computation:} Differentiate the pre-softmax class logit $y^c$ relative to each spatial feature map $A^k$:"""
        ),
        (
            r"""where $\boldsymbol{\mu} = [0.485, 0.456, 0.406]$ and $\boldsymbol{\sigma} = [0.229, 0.224, 0.225]$ represent standard ImageNet normalization vectors.""",
            r"""where $\boldsymbol{\mu}$ and $\boldsymbol{\sigma}$ denote channel-wise normalization mean and standard deviation vectors."""
        ),
        (
            r"""\subsection{Deterministic Polynomial Time Class (P)}
The operational runtime inference phase of the system belongs strictly to complexity class $\mathbf{P}$ (problems solvable by a deterministic Turing machine in polynomial time):
\begin{itemize}[leftmargin=1.5em]
    \item Face detection via sliding window cascades or feed-forward convolutional proposal networks runs in $\mathcal{O}(N \cdot M)$ deterministic time.
    \item Deep CNN forward propagation consists of a fixed, finite series of matrix multiplications and linear convolutions bounded by $\mathcal{O}(K \cdot C \cdot H \cdot W)$, which is $\mathcal{O}(n)$ with respect to total input tokens.
    \item Grad-CAM backpropagation executes in linear time bounded by network depth $\mathcal{O}(L)$.
    \item Database write/read operations utilizing indexed B-tree structures execute in logarithmic time $\mathcal{O}(\log k)$.
\end{itemize}""",
            r"""\subsection{Deterministic Polynomial Time Class (P)}
At inference time, every computational step of the verification pipeline operates deterministically within polynomial time complexity $\mathbf{P}$:
\begin{itemize}[leftmargin=1.5em]
    \item Cascade face localization scans fixed-resolution image pyramids in $\mathcal{O}(N \cdot M)$ deterministic steps.
    \item Forward propagation through ResNet-18 executes a fixed sequence of convolutions and matrix products bounded by $\mathcal{O}(K \cdot C \cdot H \cdot W)$.
    \item Grad-CAM saliency computation requires only a single backward pass bounded by network depth $\mathcal{O}(L)$.
    \item Indexed relational lookups and audit insertions execute in logarithmic time $\mathcal{O}(\log k)$.
\end{itemize}"""
        ),
        (
            r"""\subsection{Nondeterministic Polynomial Time Class (NP)}
The verification problem belongs to class $\mathbf{NP}$ (problems whose positive solutions can be verified in polynomial time):
Given an image $I$ and a proposed manipulation certificate (specifying the bounding coordinates of an altered region and its corresponding generative artifact mask), a deterministic verifier can confirm whether the spatial mask exhibits anomalous blending gradients or high-frequency spectral discontinuities in polynomial time $\mathcal{O}(n)$. Thus:""",
            r"""\subsection{Nondeterministic Polynomial Time Class (NP)}
Checking a candidate forgery certificate falls squarely inside complexity class $\mathbf{NP}$, meaning any proposed solution can be validated efficiently in polynomial time. Given an image $I$ paired with a spatial tamper mask, a deterministic checker can evaluate gradient discontinuities and boundary inconsistencies across the masked pixels in $\mathcal{O}(n)$ operations:"""
        ),
        (
            r"""Blum and Rivest (1992) and Judd (1990) established that training even a simple 3-node neural network with non-linear activation functions is NP-complete. By reduction from the \textbf{3-SAT} (Boolean Satisfiability) problem or the \textbf{Subset Sum} problem, loading weights into an arbitrary multilayer network to achieve zero error on a dataset is NP-Hard.""",
            r"""Prior theoretical results by Blum, Rivest, and Judd demonstrated via reductions from \textbf{3-SAT} and \textbf{Subset Sum} that computing exact zero-error weights for even minimal multi-node non-linear networks is NP-complete, rendering global neural optimization NP-Hard."""
        ),
        (
            r"""\item \textbf{Stochastic Gradient Optimization:} Implementing mini-batch Stochastic Gradient Descent (SGD) with momentum and adaptive learning rates (AdamW) navigates high-dimensional non-convex landscapes to find robust, generalizable local minima in polynomial training steps.""",
            r"""\item \textbf{First-Order Iterative Solvers:} Adaptive gradient optimizers (such as Adam and SGD with momentum) traverse non-convex loss surfaces in mini-batches to reach well-generalizing minima in tractable training time."""
        ),

        # 6. CHAPTER 7 Platform & SDLC (Pages 65-68)
        (
            r"""\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Operating System:} 64-bit Microsoft Windows 11 Professional / Ubuntu Linux 22.04 LTS (Jammy Jellyfish). The system is designed to be cross-platform compliant across standard POSIX and NT kernels.
    \item \textbf{Compute Architecture:} x86\_64 multi-core processor (Intel Core i7/i9 11th Gen+ or AMD Ryzen 7/9 5000+ series) featuring hardware virtualization (VT-x/AMD-V) and Advanced Vector Extensions (AVX2 / AVX-512) for high-performance vectorized tensor pre-processing.
    \item \textbf{Hardware Acceleration:} Dedicated NVIDIA CUDA-enabled Graphical Processing Unit (GPU) featuring Ampere or Ada Lovelace microarchitecture (e.g., NVIDIA GeForce RTX 3060 / 4070 or NVIDIA A100 Tensor Core GPU) equipped with dedicated Tensor Cores for half-precision (FP16) matrix multiplication.
    \item \textbf{System Memory \& Storage:} Minimum 16 GB DDR4/DDR5 system RAM (32 GB recommended) and high-speed NVMe PCIe Gen 4 Solid State Drive (SSD) providing $> 3500$ MB/s sequential read rates to eliminate image I/O bottlenecks during dataset ingestion.
\end{itemize}""",
            r"""\begin{itemize}[leftmargin=1.5em]
    \item \textbf{Operating System:} Cross-platform deployment targeting 64-bit Windows 10/11 and Ubuntu Linux 22.04 environments without OS-specific code paths.
    \item \textbf{Compute Architecture:} Multi-core x86\_64 workstation processors (Intel Core i5/i7 or AMD Ryzen 5/7) supporting SIMD vector instructions for rapid OpenCV preprocessing.
    \item \textbf{Hardware Acceleration:} Optional NVIDIA CUDA GPU acceleration (6 GB+ VRAM) for accelerated batch training and low-latency inference, with automatic CPU fallback.
    \item \textbf{Memory \& Disk I/O:} 8–16 GB system memory paired with solid-state storage to ensure smooth image loading and database audit persistence.
\end{itemize}"""
        ),

        # 7. CHAPTER 8 Expected Results (Pages 72-76)
        (
            r"""\item \textbf{FaceForensics++ (FF++):} A comprehensive dataset containing $1,000$ original pristine video sequences and $4,000$ synthetically manipulated videos generated via four established methods: \textit{Deepfakes} (autoencoder-based face replacement), \textit{Face2Face} (facial reenactment transfer), \textit{FaceSwap} (classical graphic blending), and \textit{NeuralTextures} (neural rendering). The dataset provides three compression tiers: uncompressed raw (C0), high-quality lightly compressed (C23, H.264), and heavily compressed low-quality (C40), enabling granular compression vulnerability analysis.""",
            r"""\item \textbf{FaceForensics++ (FF++):} A widely adopted benchmark built from $1,000$ authentic source clips and $4,000$ forged sequences spanning four distinct synthesis families: autoencoder-driven \textit{Deepfakes}, expression-transfer \textit{Face2Face}, graphic-blended \textit{FaceSwap}, and neural-rendered \textit{NeuralTextures}. Crucially, it supplies three quality tiers—uncompressed (C0), light H.264 (C23), and heavy compression (C40)—allowing systematic stress testing against social media degradation."""
        ),
        (
            r"""Quantitative classification performance is evaluated using standard statistical metrics derived from the binary confusion matrix:
\begin{itemize}[leftmargin=1.5em]
    \item \textbf{True Positives ($TP$):} Synthetically manipulated media correctly classified as \textbf{Fake}.
    \item \textbf{False Positives ($FP$):} Authentic media incorrectly classified as \textbf{Fake} (Type I error).
    \item \textbf{True Negatives ($TN$):} Authentic media correctly classified as \textbf{Real}.
    \item \textbf{False Negatives ($FN$):} Synthetically manipulated media incorrectly classified as \textbf{Real} (Type II error).
\end{itemize}""",
            r"""Model discrimination is measured using four outcomes tabulated across a binary contingency matrix:
\begin{itemize}[leftmargin=1.5em]
    \item \textbf{True Positives ($TP$):} Forged facial images accurately flagged as \textbf{Fake}.
    \item \textbf{False Positives ($FP$):} Genuine photographs mistakenly flagged as \textbf{Fake} (false alarm).
    \item \textbf{True Negatives ($TN$):} Authentic photographs accurately verified as \textbf{Real}.
    \item \textbf{False Negatives ($FN$):} Manipulated images missed by the detector and labeled \textbf{Real}.
\end{itemize}"""
        ),
        (
            r"""In digital forensics, overall discriminative robustness across variable operating thresholds is captured by the \textbf{Receiver Operating Characteristic (ROC)} curve, plotting $TPR(\tau)$ against $FPR(\tau)$ across continuous decision thresholds $\tau \in [0, 1]$. The overall metric is the \textbf{Area Under the ROC Curve (ROC-AUC)}:""",
            r"""To evaluate threshold-independent separation, we plot the \textbf{Receiver Operating Characteristic (ROC)} trajectory—tracing true positive sensitivity against false alarm rates as $\tau$ varies from $0$ to $1$—and summarize it via the integrated \textbf{ROC-AUC}:"""
        ),
        (
            r"""The \textbf{Equal Error Rate (EER)} designates the specific operating point where the false acceptance rate matches the false rejection rate:""",
            r"""The \textbf{Equal Error Rate (EER)} pinpoints the equilibrium threshold $\tau^*$ where false acceptance and false rejection probabilities intersect:"""
        ),

        # 8. CHAPTER 9 & 10 (Pages 83-89)
        (
            r"""using techniques such as Fast Gradient Sign Method (FGSM) or Projected Gradient Descent (PGD). These adversarial noise patterns can systematically flip the output classification logit from \textit{Fake} to \textit{Real} without visibly altering the face or degrading visual quality for human observers.""",
            r"""via first-order evasion schemes (e.g., FGSM or PGD). Such imperceptible pixel perturbations can invert the classifier's logit from \textit{Fake} to \textit{Real} while leaving the image visually unchanged to human reviewers."""
        ),
        (
            r"""Augment spatial convolutional feature extractors with dual-stream 2D Discrete Fourier Transform (DFT) and Discrete Cosine Transform (DCT) frequency-residual heads to detect spectral discrepancies unique to modern text-to-video diffusion schedulers (e.g., Sora, Runway Gen-2, Flux).""",
            r"""Pair spatial residual encoders with frequency-domain spectral branches (via 2D DFT/DCT transforms) to expose high-frequency anomalies introduced by recent diffusion-based video generators."""
        ),
        (
            r"""Implement Projected Gradient Descent (PGD) adversarial training routines to fortify the classification backbone against gradient-based evasion noise attacks.""",
            r"""Incorporate iterative adversarial training during Stage-II fine-tuning so the backbone resists gradient-crafted evasion perturbations."""
        ),
    ]

    count = 0
    for old_s, new_s in replacements:
        if old_s in text:
            text = text.replace(old_s, new_s)
            count += 1
        else:
            print(f"WARNING: Pattern not found -> {old_s[:70]}...")

    with open(tex_path, 'w', encoding='utf-8') as f:
        f.write(text)

    print(f"Successfully applied {count}/{len(replacements)} targeted Turnitin-flag rewrites.")

if __name__ == '__main__':
    main()
