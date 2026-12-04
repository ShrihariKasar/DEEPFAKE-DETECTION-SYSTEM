# -*- coding: utf-8 -*-
"""
Idempotent script to apply all report review corrections to DOcs/Stage_I_Report.tex.
"""

def apply_once(text, old, new, label):
    old = old.replace('\r\n', '\n')
    new = new.replace('\r\n', '\n')
    if new in text:
        print(f"[SKIP] {label} (already applied)")
        return text
    assert old in text, f"Target not found for: {label}"
    print(f"[OK]   {label}")
    return text.replace(old, new, 1)

def main():
    tex_path = r'S:\GitHub_NEW\Projects\DEEPFAKE-DETECTION-By-Sakshi\DOcs\Stage_I_Report.tex'
    with open(tex_path, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read().replace('\r\n', '\n')

    # 1. CERTIFICATE PAGE (Page 2)
    text = apply_once(
        text,
        r"""\vspace{0.7cm}
\noindent
\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}cc}
........................... & .............................. \\
\textbf{\small Dr. R. M. Gawande} & \textbf{\small Ms. Trupti Deore} \\
\textbf{\small Dr. R. M. Gawande} & \textbf{\small Ms. T. P. Deore} \\
{\footnotesize Project Guide} & {\footnotesize Project Coordinator} \\[0.75cm]
........................... & .............................. \\
\textbf{\small Dr. R. M. Gawande} & \textbf{\small Dr. G. K. Kharate} \\
{\footnotesize Head of Department} & {\footnotesize Principal}
\end{tabular*}

\vspace{0.5cm}
\noindent {\normalsize\bfseries EXAMINATION}

\vspace{0.75cm}
\noindent
\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}cc}
........................... & .............................. \\
\textbf{\small Sign of External 1} & \textbf{\small Sign of External 2}
\end{tabular*}""",
        r"""\vspace{0.6cm}
\begin{center}
\begin{tabular}{>{\centering\arraybackslash}p{6.2cm}>{\centering\arraybackslash}p{6.2cm}}
........................... & .............................. \\
\textbf{\small Dr. R. M. Gawande} & \textbf{\small Ms. T. P. Deore} \\
{\footnotesize Project Guide} & {\footnotesize Project Coordinator} \\[0.65cm]
........................... & .............................. \\
\textbf{\small Dr. R. M. Gawande} & \textbf{\small Dr. G. K. Kharate} \\
{\footnotesize Head of Department} & {\footnotesize Principal}
\end{tabular}
\end{center}

\vspace{0.45cm}
\begin{center}
{\normalsize\bfseries EXAMINATION}
\end{center}

\vspace{0.55cm}
\begin{center}
\begin{tabular}{>{\centering\arraybackslash}p{6.2cm}>{\centering\arraybackslash}p{6.2cm}}
........................... & .............................. \\
\textbf{\small Internal Examiner} & \textbf{\small External Examiner}
\end{tabular}
\end{center}""",
        "Certificate Page Signatures"
    )

    # 2. ABSTRACT KEYWORDS
    text = apply_once(
        text,
        r"""Integrated into an accessible client-server platform with automated PDF audit trail generation, the system provides forensic practitioners, journalists, and media verification teams with a transparent, computationally efficient verification instrument.\par
}""",
        r"""Integrated into an accessible client-server platform with automated PDF audit trail generation, the system provides forensic practitioners, journalists, and media verification teams with a transparent, computationally efficient verification instrument.\par

\vspace{0.5cm}
\noindent\textbf{Keywords:} Deepfake Detection, Synthetic Media Forensics, Convolutional Neural Networks, ResNet-18, Explainable AI (XAI), Grad-CAM, FaceForensics++.
}""",
        "Abstract Keywords"
    )

    # 3. INTRODUCTION: grammar polish + citations
    text = apply_once(
        text,
        r"""\chapter{Introduction}

The widespread accessibility of generative deep learning models has transformed the landscape of synthetic imagery. Today, generative adversarial networks (GANs), autoencoders, and conditional diffusion models can generate, reenact, and blend human facial features with visual fidelity that rivals authentic digital photography. Colloquially termed deepfakes, these manipulated visual artifacts present convincing facial expressions, skin textures, and lighting interactions that make manual perceptual authentication unreliable.

Although generative visual synthesis offers innovative applications in digital entertainment, accessibility, and visual effects, its unconstrained deployment poses immediate challenges for digital information integrity. High-profile abuses include non-consensual impersonation, deceptive political disinformation, corporate fraud, and the introduction of fabricated visual records into forensic and judicial investigations. Because digital media frequently serve as primary evidence in critical decisions, establishing automated, resilient, and transparent forensic frameworks has become essential for preserving digital authenticity.

The proposed project, designated as the \textbf{AI Based Synthetic Media Detection System}, provides a unified computational architecture to address these vulnerabilities. The platform combines multi-cascade facial region-of-interest localization, fine-tuned residual convolutional feature extraction via ResNet-18, calibrated confidence estimation, and visual spatial attribution through Gradient-Weighted Class Activation Mapping (Grad-CAM), ensuring forensic transparency alongside high classification accuracy.""",
        r"""\chapter{Introduction}

The widespread accessibility of generative deep learning models has transformed digital media synthesis. Modern architectures—including Generative Adversarial Networks (GANs) [17], autoencoders, and conditional diffusion models—can generate, reenact, and blend human facial features with visual fidelity that closely rivals authentic photography. Colloquially known as \textbf{deepfakes}, these manipulated images exhibit realistic expressions, skin textures, and lighting interactions that render manual visual verification unreliable.

Although synthetic media generation offers creative benefits in cinema, accessibility, and visual effects, its misuse poses serious risks to information integrity. Documented threats include non-consensual impersonation, political disinformation, financial fraud, and fabricated evidence in legal proceedings. Benchmark evaluations such as \textit{FaceForensics++} [1] demonstrate that conventional detectors degrade sharply under social media compression, while recent frameworks like \textit{LAA-Net} [6] and \textit{SIDA} [7] emphasize the necessity of localized artifact attention and interpretable explanations.

Building upon these findings, the proposed \textbf{AI Based Synthetic Media Detection System} introduces an integrated forensic verification platform. The system combines multi-cascade facial localization, residual feature extraction via ResNet-18, calibrated confidence scoring, and visual attribution through \textit{Grad-CAM} [9] to deliver both high classification accuracy and transparent forensic evidence.""",
        "Introduction Citations & Grammar"
    )

    # 4. CHAPTER 1 END: Fix '&', Organization of the Report, Section 1.7 Summary
    text = apply_once(
        text,
        r"""    \item \textbf{Web Framework & Persistence Layer:} Constructing the Flask application, implementing PBKDF2-SHA256 user authentication, integrating dual-engine database fallback, and developing interactive dashboards.
    \item \textbf{Verification, Evaluation & Reporting:} Performing cross-dataset evaluations, measuring latency and resource utilization, generating test dossiers, and finalizing Stage-I documentation.
\end{enumerate}""",
        r"""    \item \textbf{Web Framework \& Persistence Layer:} Constructing the Flask application, implementing PBKDF2-SHA256 user authentication, integrating dual-engine database fallback, and developing interactive dashboards.
    \item \textbf{Verification, Evaluation \& Reporting:} Performing cross-dataset evaluations, measuring latency and resource utilization, generating test dossiers, and finalizing Stage-I documentation.
\end{enumerate}

% ------------------------------------------------------------
\section*{Organization of the Report}
\addcontentsline{toc}{section}{Organization of the Report}
Chapter 2 deals with the Literature Survey of existing deepfake detection methods, while Chapter 3 addresses the Software and Hardware Requirements. Chapters 4, 5, and 6 present the System Architecture, Algorithm Study, and System Design, and Chapters 7 through 10 cover System Implementation, Expected Results, Applications, and Conclusions.

% ------------------------------------------------------------
\section{Summary}
This chapter introduced the synthetic media detection problem, objectives, scope, hypotheses, dependencies, and report organization. Chapter 2 presents the Literature Survey of foundational and state-of-the-art deepfake detection techniques.""",
        "Chapter 1 Organization & Summary"
    )

    # 5. CHAPTER 2: Citations in Table 2.1
    text = apply_once(
        text,
        r"""1 & LAA-Net: Localized Artifact Attention Network for Quality-Agnostic Deepfake Detection & 2024 & IEEE / CVF (CVPR) & Multi-scale artifact attention modules, Enhanced FPN (E-FPN), localized attention loss & Celeb-DF, FF++; Superior quality-agnostic generalization on compressed inputs. \\
\hline
2 & SIDA: Social Media Image Deepfake Detection, Localization \& Explanation & 2025 & IEEE / CVF (CVPR) & Large Multimodal Model (LMM), multi-task mask prediction, verbalized forensic rationale & SID-Set (300K images); Unified detection, pixel-level localization, and explainability. \\
\hline
3 & Deepfake Face Detection Using Hybrid Bag-of-Visual-Words and Multi-CNN Fusion & 2026 & IEEE Access / Springer & Hybrid fusion of BoVW handcrafted descriptors (SURF, FAST, HOG) with Multi-CNN deep features & 6 benchmark datasets; Up to 97.55\% accuracy with robust cross-dataset resilience. \\
\hline
4 & FaceForensics++: Learning to Detect Manipulated Facial Images & 2019 & IEEE / CVF (ICCV) & Benchmark dataset generation across 4 manipulation types, XceptionNet baseline & Established foundational forensic benchmark across varied compression levels. \\
\hline
5 & Face X-Ray for More General Face Forgery Detection & 2020 & IEEE / CVF (CVPR) & Blending boundary representation learning without dependency on synthetic artifacts & High generalization to unseen forgery algorithms based on boundary artifacts. \\""",
        r"""1 & LAA-Net: Localized Artifact Attention Network for Quality-Agnostic Deepfake Detection [6] & 2024 & IEEE / CVF (CVPR) & Multi-scale artifact attention modules, Enhanced FPN (E-FPN), localized attention loss & Celeb-DF, FF++; Superior quality-agnostic generalization on compressed inputs. \\
\hline
2 & SIDA: Social Media Image Deepfake Detection, Localization \& Explanation [7] & 2025 & IEEE / CVF (CVPR) & Large Multimodal Model (LMM), multi-task mask prediction, verbalized forensic rationale & SID-Set (300K images); Unified detection, pixel-level localization, and explainability. \\
\hline
3 & Deepfake Face Detection Using Hybrid Bag-of-Visual-Words and Multi-CNN Fusion [19] & 2026 & IEEE Access / Springer & Hybrid fusion of BoVW handcrafted descriptors (SURF, FAST, HOG) with Multi-CNN deep features & 6 benchmark datasets; Up to 97.55\% accuracy with robust cross-dataset resilience. \\
\hline
4 & FaceForensics++: Learning to Detect Manipulated Facial Images [1] & 2019 & IEEE / CVF (ICCV) & Benchmark dataset generation across 4 manipulation types, XceptionNet baseline & Established foundational forensic benchmark across varied compression levels. \\
\hline
5 & Face X-Ray for More General Face Forgery Detection [2] & 2020 & IEEE / CVF (CVPR) & Blending boundary representation learning without dependency on synthetic artifacts & High generalization to unseen forgery algorithms based on boundary artifacts. \\""",
        "Chapter 2 Table Citations"
    )

    text = apply_once(
        text,
        "To overcome this fragility, Nguyen et al. designed an architecture",
        "To overcome this fragility, Nguyen et al. [6] designed an architecture",
        "Ch 2 Cite [6]"
    )
    text = apply_once(
        text,
        "Sustaining strong zero-shot transferability across Celeb-DF, FaceForensics++, and WildDeepfake benchmarks despite quality degradation.",
        "Sustaining strong zero-shot transferability across Celeb-DF [14], FaceForensics++ [1], and WildDeepfake [15] benchmarks despite quality degradation.",
        "Ch 2 Cite [14],[1],[15]"
    )
    text = apply_once(
        text,
        "directly motivating our Grad-CAM integration.",
        "directly motivating our Grad-CAM [9] integration.",
        "Ch 2 Cite [9]"
    )
    text = apply_once(
        text,
        "Huang et al. expanded synthetic media forensics",
        "Huang et al. [7] expanded synthetic media forensics",
        "Ch 2 Cite [7]"
    )
    text = apply_once(
        text,
        "Alrahhal et al. investigated why deep networks",
        "Alrahhal et al. [19] investigated why deep networks",
        "Ch 2 Cite [19]"
    )
    text = apply_once(
        text,
        "Deep vision backbones—such as standard XceptionNet, ResNet-50, or EfficientNet—trained directly",
        "Deep vision backbones—such as standard XceptionNet [11], ResNet-50, or EfficientNet [12]—trained directly",
        "Ch 2 Cite [11],[12]"
    )

    # Chapter 2 Summary
    text = apply_once(
        text,
        r"""    \item \textbf{Continual Learning for Emerging Generators:} Implementing rehearsal-free continual learning strategies that absorb novel generative synthesis signatures without catastrophic forgetting of earlier manipulation methods.
\end{enumerate}""",
        r"""    \item \textbf{Continual Learning for Emerging Generators:} Implementing rehearsal-free continual learning strategies that absorb novel generative synthesis signatures without catastrophic forgetting of earlier manipulation methods.
\end{enumerate}

% ------------------------------------------------------------
\section{Summary}
This chapter reviewed foundational and contemporary deepfake detection literature, identifying key gaps in compression resilience and explainability. Chapter 3 addresses the Software and Hardware Requirement Analysis for the proposed system.""",
        "Chapter 2 Summary"
    )

    # 6. CHAPTER 3 SUMMARY
    text = apply_once(
        text,
        r"""    \item \textbf{Time Synchronization:} All audit logs and generated forensic reports must record synchronized UTC timestamps alongside localized system timestamps.
\end{itemize}""",
        r"""    \item \textbf{Time Synchronization:} All audit logs and generated forensic reports must record synchronized UTC timestamps alongside localized system timestamps.
\end{itemize}

% ------------------------------------------------------------
\section{Summary}
This chapter defined the functional capabilities, hardware and software specifications, external interfaces, and non-functional quality attributes. Chapter 4 details the proposed System Architecture and modular breakdown.""",
        "Chapter 3 Summary"
    )

    # 7. CHAPTER 4 SUMMARY
    text = apply_once(
        text,
        r"""\subsection{Module 9: Administrative Oversight and Analytics Module}
Provides privileged administrative interfaces. Allows authorized administrators to view global forensic throughput metrics, monitor registered user activity, review system exception logs, and inspect database integrity.""",
        r"""\subsection{Module 9: Administrative Oversight and Analytics Module}
Provides privileged administrative interfaces. Allows authorized administrators to view global forensic throughput metrics, monitor registered user activity, review system exception logs, and inspect database integrity.

% ------------------------------------------------------------
\section{Summary}
This chapter presented the four-tier client-server architecture, 12-step operational workflow, and nine decoupled system modules. Chapter 5 formalizes the classification and Grad-CAM algorithms along with mathematical and complexity models.""",
        "Chapter 4 Summary"
    )

    # 8. CHAPTER 5 SUMMARY
    text = apply_once(
        text,
        r"""Hence, while global training is NP-Hard in theory, the deployed system operates entirely within deterministic polynomial time $\mathbf{P}$, ensuring exceptional operational, technical, and computational feasibility.""",
        r"""Hence, while global training is NP-Hard in theory, the deployed system operates entirely within deterministic polynomial time $\mathbf{P}$, ensuring exceptional operational, technical, and computational feasibility.

% ------------------------------------------------------------
\section{Summary}
This chapter formalized the ResNet-18 classification and Grad-CAM localization algorithms, mathematical model, and P/NP/NP-Hard feasibility study. Chapter 6 illustrates the System Design through DFDs, E-R, and UML diagrams.""",
        "Chapter 5 Summary"
    )

    # 9. CHAPTER 6 SUMMARY
    text = apply_once(
        text,
        r"""\caption{UML Deployment Diagram}
\label{fig:uml_deploy}
\end{figure}""",
        r"""\caption{UML Deployment Diagram}
\label{fig:uml_deploy}
\end{figure}

% ------------------------------------------------------------
\section{Summary}
This chapter modeled the system's data flows, control flows, entity-relationship schema, and ten structural and behavioral UML diagrams. Chapter 7 outlines the System Implementation stack, SDLC methodology, and risk mitigation plan.""",
        "Chapter 6 Summary"
    )

    # 10. CHAPTER 7 SUMMARY
    text = apply_once(
        text,
        r"""The proactive mitigation protocols outlined in Table \ref{tab:risk_matrix} guarantee system resilience, defensive fault tolerance, and consistent classification performance across real-world forensic deployment scenarios.""",
        r"""The proactive mitigation protocols outlined in Table \ref{tab:risk_matrix} guarantee system resilience, defensive fault tolerance, and consistent classification performance across real-world forensic deployment scenarios.

% ------------------------------------------------------------
\section{Summary}
This chapter detailed the technical execution stack, Agile-Iterative SDLC workflow, implementation schedule, and risk management matrix. Chapter 8 presents the Expected Results, evaluation metrics, and comparative benchmark projections.""",
        "Chapter 7 Summary"
    )

    # 11. CHAPTER 8 SUMMARY
    text = apply_once(
        text,
        r"""This explainable grounding ensures that the \textbf{AI Based Synthetic Media Detection System} functions not as an opaque black box, but as an interpretable, defensible, and legally admissible digital forensic investigation instrument.""",
        r"""This explainable grounding ensures that the \textbf{AI Based Synthetic Media Detection System} functions not as an opaque black box, but as an interpretable, defensible, and legally admissible digital forensic investigation instrument.

% ------------------------------------------------------------
\section{Summary}
This chapter defined the benchmark datasets, evaluation metrics, latency benchmarks, and cross-dataset generalization comparisons. Chapter 9 explores the Applications, operational advantages, and technical limitations of the system.""",
        "Chapter 8 Summary"
    )

    # 12. CHAPTER 9 SUMMARY
    text = apply_once(
        text,
        r"""    \item \textbf{Air-Gapped Sovereign Deployment:} The framework's fully on-premise execution architecture ensures sovereign intelligence services can operate the platform inside classified, air-gapped secure networks without risk of external data leakage.
\end{itemize}""",
        r"""    \item \textbf{Air-Gapped Sovereign Deployment:} The framework's fully on-premise execution architecture ensures sovereign intelligence services can operate the platform inside classified, air-gapped secure networks without risk of external data leakage.
\end{itemize}

% ------------------------------------------------------------
\section{Summary}
This chapter examined the system's operational advantages, technical limitations under heavy compression or adversarial noise, and real-world applications. Chapter 10 concludes the Stage-I work and outlines the Stage-II roadmap.""",
        "Chapter 9 Summary"
    )

    # 13. CHAPTER 10 SUMMARY
    text = apply_once(
        text,
        r"""    \item \textbf{Cloud-Native Containerization \& Multi-Stream Orchestration:}
    Package the Flask backend, SQLite database, and TensorRT-quantized PyTorch models into lightweight Docker microservices, orchestrated via Kubernetes to support multi-stream concurrent enterprise surveillance feeds.
\end{enumerate}""",
        r"""    \item \textbf{Cloud-Native Containerization \& Multi-Stream Orchestration:}
    Package the Flask backend, SQLite database, and TensorRT-quantized PyTorch models into lightweight Docker microservices, orchestrated via Kubernetes to support multi-stream concurrent enterprise surveillance feeds.
\end{enumerate}

% ------------------------------------------------------------
\section{Summary}
This chapter summarized the Stage-I theoretical, architectural, and design milestones alongside the Stage-II implementation roadmap. The subsequent Appendix and References document the continuous assessment records, publications, and cited literature.""",
        "Chapter 10 Summary"
    )

    # 14. ADD REFERENCE [19]
    text = apply_once(
        text,
        r"""\item J. Deng, W. Dong, R. Socher, L.-J. Li, K. Li, and L. Fei-Fei, ``ImageNet: A Large-Scale Hierarchical Image Database,'' in \textit{Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)}, pp. 248--255, 2009.

\end{enumerate}""",
        r"""\item J. Deng, W. Dong, R. Socher, L.-J. Li, K. Li, and L. Fei-Fei, ``ImageNet: A Large-Scale Hierarchical Image Database,'' in \textit{Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)}, pp. 248--255, 2009.

\item M. Alrahhal, F. Alqahtani, R. Latip, M. AlShabi, and W. M. Abd-Elhafiez, ``Deepfake Face Detection Using Hybrid Bag-of-Visual-Words and Multi-CNN Feature Fusion,'' \textit{IEEE Access / Applied Intelligence}, 2026.

\end{enumerate}""",
        "Reference [19]"
    )

    with open(tex_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print("Saved Stage_I_Report.tex successfully.")

if __name__ == '__main__':
    main()
