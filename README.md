# Brain Tumor Classification

A machine learning project that classifies uploaded brain MRI images into two categories: **No Tumor** and **Tumor Detected**. The project includes a Jupyter Notebook for image preprocessing and model training, a saved Random Forest model, and a Streamlit interface for running predictions on uploaded images.

> **Important medical disclaimer:** This project is an educational machine learning demonstration, not a medical device. Its predictions are not a diagnosis and must not be used to make clinical decisions. MRI images should be reviewed by a qualified radiologist or other medical professional.

## Overview

The application accepts an MRI image in JPG, JPEG, or PNG format, applies the same image preparation steps used by the notebook, and passes the resulting pixel array to a saved scikit-learn model.

### Current model workflow

1. Read training images from the class folders.
2. Convert images to grayscale.
3. Resize each image to **128 × 128** pixels.
4. Normalize pixel values to the **0–1** range.
5. Flatten each image into a one-dimensional feature vector.
6. Split the data into training and test sets.
7. Train a **RandomForestClassifier**.
8. Evaluate predictions using accuracy, a confusion matrix, precision, recall, and a classification report.
9. Save the trained model with Joblib.
10. Load the saved model in Streamlit to classify an uploaded image.

## Repository structure

```text
Brain_tumor_Prediction/
├── Training/
│   ├── no_tumor/
│   ├── Yes/
│   └── pituitary_tumor/
├── brain_tumor.ipynb
├── brain_tumor.joblib
├── brain_tumor_ui.py
└── README.md
```

**Files and directories**

| Path | Description |
|---|---|
| `Training/` | Image dataset used in the notebook. |
| `Training/no_tumor/` | Images labelled as no tumor. |
| `Training/Yes/` | Images labelled as tumor. |
| `Training/pituitary_tumor/` | Additional dataset folder present in the repository. |
| `brain_tumor.ipynb` | Notebook for loading images, preprocessing, training, and evaluating the model. |
| `brain_tumor.joblib` | Serialized Random Forest model used by the Streamlit app. |
| `brain_tumor_ui.py` | Streamlit user interface for image upload and prediction. |

> **Dataset note:** The notebook's current class mapping uses only `no_tumor` and `Yes`. Although `pituitary_tumor` is present in the repository, it is not included in that mapping or the current binary training loop. The app therefore reports a binary result; it does not identify tumor type.

## Tech stack

- Python
- Jupyter Notebook
- OpenCV
- NumPy
- Pandas
- Matplotlib
- Seaborn
- scikit-learn
- imbalanced-learn (SMOTE)
- Streamlit
- Pillow
- Joblib

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/SahilKumar-003/Brain_tumor_Prediction.git
cd Brain_tumor_Prediction
```

### 2. Create and activate a virtual environment (recommended)

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install streamlit joblib numpy pillow scikit-learn opencv-python pandas matplotlib seaborn imbalanced-learn jupyter
```

The repository currently does not include a dependency lockfile or `requirements.txt`. The command above installs the libraries used by the notebook and application. For reproducible setup, consider adding a tested `requirements.txt`.

## Run the Streamlit application

Make sure `brain_tumor.joblib` and `brain_tumor_ui.py` are in the project root, then run:

```bash
streamlit run brain_tumor_ui.py
```

Streamlit will display a local URL in the terminal (typically `http://localhost:8501`).

### Using the application

1. Open the Streamlit URL in your browser.
2. Upload an MRI image in JPG, JPEG, or PNG format.
3. Review the uploaded image preview.
4. Select **Check Report** to run the model.
5. Read the model's binary output.

The current interface displays either **No Tumor** or **Positive Tumor** according to the model's predicted class. It does not produce a tumor location, segmentation, tumor subtype, or probability score.

## Run the notebook

Launch Jupyter from the repository root:

```bash
jupyter notebook
```

Open `brain_tumor.ipynb` and run the cells in order.

**Important before retraining:** The notebook currently contains a machine-specific Windows path for the training images. Update that path to point to this repository's `Training` directory (preferably using a relative path) before running the data-loading cells on another computer.

## Preprocessing compatibility

The notebook and the Streamlit application both prepare input images by converting them to grayscale, resizing them to 128 × 128, scaling pixel values by 255, and flattening the result into a 16,384-element feature vector.

The model expects this exact feature preparation. Changes to image dimensions, color handling, normalization, or feature order require retraining and re-saving the model, then validating the app against that model.

## Evaluation

The notebook calculates:

- **Accuracy** – overall proportion of correct predictions.
- **Confusion matrix** – counts of true and false predictions for each class.
- **Precision** – proportion of positive predictions that are correct.
- **Recall** – proportion of actual positive examples identified by the model.
- **Classification report** – per-class precision, recall, and F1-score.

No verified final metric values are stated here because the committed notebook does not provide a consolidated, reproducible evaluation summary. Run the notebook to generate results for the current data and environment.

## Current limitations and recommended improvements

- **Binary classification:** The current notebook maps only `no_tumor` and `Yes`; the `pituitary_tumor` directory is not used in training. Confirm the intended labels and either include all intended classes correctly or document the binary scope.
- **SMOTE workflow:** The notebook applies SMOTE after the initial train/test split, while the saved model was fitted before the resampled arrays are created. For a reliable evaluation, split first and apply resampling only to the training set (ideally through an imbalanced-learn pipeline); leave the test set untouched.
- **Portable dataset paths:** Replace absolute local Windows paths with paths built relative to the project directory.
- **Input validation:** The Streamlit app should check that a file has been uploaded before attempting to open it when the button is clicked.
- **Model evaluation:** Add class-wise metrics, a clearly labelled confusion matrix, and validation on a held-out test set that reflects the intended class distribution.
- **Reproducibility:** Set and document random seeds and record dependency versions.
- **Model and data provenance:** Document dataset source, licensing/permissions, and training procedure.
- **Clinical validation:** Before any real-world use, the system would require rigorous independent clinical validation, bias assessment, privacy safeguards, and appropriate regulatory review.

## Responsible use

This software is provided for learning and experimentation only. It has not been established as safe, accurate, or clinically validated for screening, diagnosis, treatment selection, or patient management. Do not upload identifiable patient images to an untrusted deployment. Always consult a qualified healthcare professional about medical imaging and health concerns.

## Contributing

Suggestions and improvements are welcome. For substantial changes, consider opening an issue first to discuss the proposed update. Please include enough information to reproduce bugs, including Python version, dependency versions, and relevant error messages. Do not share private or identifiable medical data in issues or pull requests.

## License

No license file is currently present in this repository. Unless a license is added, reuse, modification, and redistribution are not automatically granted. Add a license that matches the project's intended usage and the dataset's terms before distributing the project.

---

**Repository:** [SahilKumar-003/Brain_tumor_Prediction](https://github.com/SahilKumar-003/Brain_tumor_Prediction)
