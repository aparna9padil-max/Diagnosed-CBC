Diagnosed_CBC

CBC Disease Diagnosis Using Machine Learning

Diagnosed_CBC is a machine learning-based web application that predicts possible blood-related conditions using Complete Blood Count (CBC) test parameters.

The project uses a Random Forest Classifier to learn patterns from a CBC dataset and predict the diagnosis based on the values entered by the user.

Features

- 🏠 Home page
- 🔍 CBC prediction page
- ℹ️ About page
- Machine learning-based prediction
- User-friendly web interface
- Flask backend
- Random Forest classification

CBC Parameters Used

The model uses 14 CBC parameters as input:

- WBC
- LYMp
- NEUTp
- LYMn
- NEUTn
- RBC
- HGB
- HCT
- MCV
- MCH
- MCHC
- PLT
- PDW
- PCT

The Diagnosis column is used as the output.

Technologies Used

- Python
- Flask
- HTML
- CSS
- Bootstrap
- Pandas
- NumPy
- Scikit-learn
- Pickle

Machine Learning Algorithm

The project uses the Random Forest Classifier.

The model is trained using the CBC dataset. After training, the model is saved as "cbc_model.pkl" and the label encoder is saved as "label_encoder.pkl".

How the Project Works

CBC Dataset
     ↓
Data Preprocessing
     ↓
Train Random Forest Model
     ↓
Save Trained Model
     ↓
User Enters CBC Values
     ↓
Model Predicts Diagnosis
     ↓
Result Displayed

Project Structure

Diagnosed_CBC/
│
├── app.py
├── train_model.py
├── cbc_dataset.xlsx
├── cbc_model.pkl
├── label_encoder.pkl
│
├── templates/
│   ├── home.html
│   ├── about.html
│   └── predict.html
│
└── static/
    └── style.css

Installation

Clone the repository and open the project folder.

Install the required Python libraries:

pip install flask pandas numpy scikit-learn openpyxl

Train the Model

Run:

python train_model.py

This creates:

cbc_model.pkl
label_encoder.pkl

Run the Application

Run:

python app.py

Then open the application in your browser:

http://127.0.0.1:5000

Output

The user enters CBC values on the prediction page, and the system displays the predicted diagnosis.

Example results may include:

- Healthy
- Iron deficiency anemia
- Normocytic hypochromic anemia

Future Scope

- Improve model accuracy using larger datasets.
- Add more blood-related conditions.
- Add prediction probability.
- Improve the user interface.
- Deploy the application online.

Disclaimer

This project is developed for educational and academic purposes. The prediction should not be considered a medical diagnosis. Actual medical decisions should be made by qualified healthcare professionals.

Author

Aparna 

Final Year CSE Student
