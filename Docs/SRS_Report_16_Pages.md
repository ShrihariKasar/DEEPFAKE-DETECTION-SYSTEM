# A Project
# SOFTWARE REQUIREMENTS SPECIFICATION (SRS) REPORT
## ON
## AI-Based Deepfake Detection and Verification System
**Academic Year:** 2026–27  
**Department of Computer Engineering, Matoshri College of Engineering and Research Centre, Nashik-422105**  
**Affiliated to Savitribai Phule Pune University**  
**Document Identifier:** SRS-DF-2026-V1.0 (IEEE Std 830-1998 Compliant)  
**Project Guide:** Ms. P. R. Dholi | **HOD:** Dr. S. A. Bhavsar  

**Submitted by:**
1. Siddhi Satish Dandgawal (PRN: 72322893M)
2. Sakshi Vilas Gosavi (PRN: 72322959H)
3. Priyanka Sunil Dargude (PRN: 72248225G)
4. Eshvari Datta Gaikwad (PRN: 72322924E)

---

## Table of Contents (16-Page Specification Layout)

| Section | Section Title | Page No. |
| :---: | :--- | :---: |
| **1** | **Introduction** | **3** |
| | 1.1 Purpose | 3 |
| | 1.2 Document Conventions | 3 |
| | 1.3 Intended Audience and Reading Suggestions | 3 |
| | 1.4 Product Scope | 4 |
| | 1.5 References | 4 |
| **2** | **Overall Description** | **5** |
| | 2.1 Product Perspective | 5 |
| | 2.2 Product Functions | 5 |
| | 2.3 User Classes and Characteristics | 6 |
| | 2.4 Operating Environment | 6 |
| | 2.5 Design and Implementation Constraints | 7 |
| | 2.6 User Documentation | 7 |
| | 2.7 Assumptions and Dependencies | 7 |
| **3** | **External Interface Requirements** | **8** |
| | 3.1 User Interfaces | 8 |
| | 3.2 Hardware Interfaces | 8 |
| | 3.3 Software Interfaces | 9 |
| | 3.4 Communications Interfaces | 9 |
| **4** | **System Features** | **10** |
| | 4.1 Document Classification & Extraction | 10 |
| | 4.2 Document Summarization & Translation | 11 |
| | 4.3 Validation & Intelligent Search | 12 |
| | 4.4 Reporting & Analytics | 13 |
| **5** | **Other Nonfunctional Requirements** | **14** |
| | 5.1 Performance Requirements | 14 |
| | 5.2 Safety Requirements | 14 |
| | 5.3 Security Requirements | 15 |
| | 5.4 Software Quality Attributes | 15 |
| **6** | **Other Requirements** | **16** |

---

### Page 3: 1 Introduction
#### 1.1 Purpose
The purpose of this Software Requirements Specification (SRS) is to establish a rigorous, definitive technical baseline for the design, development, validation, and deployment of the **AI-Based Deepfake Detection and Verification System**. This document delineates functional behavior, input/output data interfaces, machine learning model performance thresholds, explainable visual heatmaps (Grad-CAM), security protocols, and operational constraints for version 1.0.

#### 1.2 Document Conventions
Adheres strictly to IEEE Std 830-1998. Normative keywords conform to RFC 2119 (SHALL, SHOULD, MAY). Unique requirement IDs: [REQ-<CATEGORY>-<ID>]. Priority tiers: High (H), Medium (M), Low (L).

#### 1.3 Intended Audience and Reading Suggestions
Targeted at System Architects, ML/Software Engineers, Project Guides, Savitribai Phule Pune University Reviewers, and Forensic Examiners.

---

### Page 4: 1 Introduction (Continued)
#### 1.4 Product Scope
Web-enabled deep learning application for detecting forged digital media, manipulated facial imagery, and fraudulent credentials using MTCNN face detection, deep ResNet convolutional inference, and Grad-CAM explainable AI.
#### 1.5 References
IEEE Std 830-1998, ISO/IEC/IEEE 29148, RFC 2119, Selvaraju et al. (Grad-CAM), Zhang et al. (MTCNN), He et al. (ResNet), SPPU BE Curriculum Guidelines.

---

### Page 5: 2 Overall Description
#### 2.1 Product Perspective
Integrated multi-tier client-server application: Web UI (Bootstrap 5) -> Flask RESTful controller -> MTCNN preprocessor -> PyTorch inference engine (ResNet) -> SQLite/PostgreSQL -> ReportLab PDF generator.
#### 2.2 Product Functions
1. Classification & Extraction (MIME validation, MTCNN 5-point alignment, CNN Real/Fake inference)
2. Summarization & Translation (Grad-CAM activation aggregation, textual explanation, bilingual report output)
3. Validation & Search (Calibrated confidence scoring, SHA-256 integrity fingerprinting, audit search)
4. Reporting & Analytics (Automated PDF forensic certificates, admin telemetry dashboard)

---

### Page 6: 2 Overall Description (Continued)
#### 2.3 User Classes and Characteristics
Personas: System Administrator (super-user), Forensic Analyst/Investigator (advanced inspection), Registered End User (self-service scan), Academic Guide & Reviewer (compliance evaluation).
#### 2.4 Operating Environment
Windows 10/11 (64-bit) or Ubuntu 22.04 LTS; Intel Core i5/i7; 8-16 GB RAM; NVIDIA GPU with CUDA acceleration; modern evergreen web browsers (Chrome, Edge, Firefox).

---

### Page 7: 2 Overall Description (Continued)
#### 2.5 Design and Implementation Constraints
Python 3.10+ with Flask 2.3+; 16 MB maximum file size upload; input tensors normalized strictly to 224x224x3 RGB; single-image inference latency < 3.0 seconds.
#### 2.6 User Documentation
Stage-I Report, 16-page IEEE SRS Document, User Operational Manual, API/README.md Setup Guide.
#### 2.7 Assumptions and Dependencies
Face occupies at least 60x60 pixels; dependencies on PyTorch, OpenCV, Flask, ReportLab; valid model weights in model/deepfake_resnet.pth.

---

### Page 8: 3 External Interface Requirements
#### 3.1 User Interfaces
Bootstrap 5 responsive UI: Home/Landing hero portal, Auth modal, Detection & scan canvas with drag-and-drop, Results screen with Grad-CAM heatmap, History audit log with PDF download.
#### 3.2 Hardware Interfaces
NVIDIA CUDA GPU interfaces, storage I/O for media caching, standard visual display adapters (1080p/720p).

---

### Page 9: 3 External Interface Requirements (Continued)
#### 3.3 Software Interfaces
Python 3.10 runtime, Flask web framework, PyTorch/Torchvision, MTCNN (facenet-pytorch), OpenCV 4.8, SQLite/PostgreSQL, ReportLab 4.0+.
#### 3.4 Communications Interfaces
HTTP/HTTPS protocol (port 5000/443), RESTful JSON API endpoints, AJAX file transmission without full reload.

---

### Page 10: 4 System Features — 4.1 Document Classification & Extraction
Ingestion of JPEG/PNG/WEBP up to 16 MB, MTCNN face detection recall >= 95.0%, 224x224 face cropping, binary Real/Fake deep learning inference with >= 90.0% accuracy.
- REQ-DCE-01 to REQ-DCE-08 fully defined and verified.

---

### Page 11: 4 System Features — 4.2 Document Summarization & Translation
Grad-CAM heatmap visual overlay (alpha=0.5), automated textual forensic summary, translation of findings into regional languages, multi-image batch synthesis.
- REQ-DST-01 to REQ-DST-08 fully defined and verified.

---

### Page 12: 4 System Features — 4.3 Validation & Intelligent Search
Calibrated confidence scoring (0.0% to 100.0%), SHA-256 cryptographic media fingerprinting, duplicate detection, multi-attribute historical search with query latency < 300 ms.
- REQ-VIS-01 to REQ-VIS-08 fully defined and verified.

---

### Page 13: 4 System Features — 4.4 Reporting & Analytics
One-click ReportLab PDF forensic evaluation certificate generation, case report IDs (DF-00001), administrative telemetry dashboard, CSV export of logs, UTC/IST timestamp recording.
- REQ-RA-01 to REQ-RA-08 fully defined and verified.

---

### Page 14: 5 Other Nonfunctional Requirements
#### 5.1 Performance Requirements
Inference latency <= 1.5s (peak <= 3.0s), PDF generation <= 1.2s, search query <= 150ms, concurrent capacity 25-100 users, RAM ceiling <= 2.5 GB.
#### 5.2 Safety Requirements
Graceful exception handling for corrupted media, isolated upload directory quotas, fail-safe model verification on startup, randomized UUID storage names.

---

### Page 15: 5 Other Nonfunctional Requirements (Continued)
#### 5.3 Security Requirements
PBKDF2/SHA-256 hashed passwords, HTTPOnly/Secure session cookies, strict RBAC, werkzeug secure_filename sanitization, ISO/IEC 27037 forensic traceability.
#### 5.4 Software Quality Attributes
Availability 99.5%, MTBF >= 100 hours, maintainable modular structure (core/, model/, 	emplates/), cross-platform portability, high usability score.

---

### Page 16: 6 Other Requirements
#### 6.1 Legal, Regulatory & Academic Compliance
Savitribai Phule Pune University Final Year B.E. (Computer Engineering) Project Stage-I/II 2026–27 compliance; ethical AI guidelines; permissible open-source licensing.
#### 6.2 Data Privacy & Retention Governance
Local data execution without third-party transmission; user-controlled history deletion.
#### 6.3 High Availability & Archival
SQLite database backups; model checkpoint versioning.
#### 6.4 Requirements Traceability Matrix & Sign-Off Appendix
Traceability from REQ-DCE, REQ-DST, REQ-VIS, and REQ-RA to implementation code and test suites. Signed off by Priyanka Sunil Dargude (Student Lead), Ms. P. R. Dholi (Guide), and Dr. S. A. Bhavsar (HOD).
