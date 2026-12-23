import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import CategoricalNB
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder, OrdinalEncoder

# # --- Step 1: Create the medical dataset from the image ---
# # The table data used for training (all rows with known Disease)
# data = pd.DataFrame({
#     'Symptom 1': ['Diarrhea', 'Diarrhea', 'Paralysis', 'Paralysis', 'Paralysis'],
#     'Symptom 2': ['Fever', 'Vomiting', 'Headache', 'Vomiting', 'Vomiting'],
#     'Disease': ['Mesiopathy', 'Mesiopathy', 'Mesiopathy', 'Ritengitis', 'Ritengitis']
# })

# # --- Step 2: Preprocess the data ---
# encoder = OrdinalEncoder()
# label_encoder = LabelEncoder()

# # Prepare feature data (X)
# features = ['Symptom 1', 'Symptom 2']
# X = data[features]

# # Fit and transform the features
# X_encoded = encoder.fit_transform(X)

# # Prepare target data (y)
# target = 'Disease'
# y = data[target]
# y_encoded = label_encoder.fit_transform(y)

# # --- Step 3: Train the Categorical Naive Bayes model ---
# model = CategoricalNB()
# model.fit(X_encoded, y_encoded)


# # --- Step 4: Get User Input for Prediction (The missing row) ---
# print("\n--- Input for the Missing Row Prediction ---")

# # Print available symptom options for user reference
# print(f"Available 'Symptom 1' options: {data['Symptom 1'].unique()}")
# print(f"Available 'Symptom 2' options: {data['Symptom 2'].unique()}")

# try:
#     symptom1_input = input("Enter Symptom 1 (e.g., Paralysis): ").strip()
#     symptom2_input = input("Enter Symptom 2 (e.g., Fever): ").strip()

#     # Create the new patient data using the input
#     new_patient_data = pd.DataFrame({
#         'Symptom 1': [symptom1_input],
#         'Symptom 2': [symptom2_input]
#     })

#     # Ensure the input symptoms are known to the encoder before transforming
#     # This will raise an error if an unknown symptom is entered, as intended.
#     X_new_encoded = encoder.transform(new_patient_data[features])

#     # --- Step 5: Predict for the new patient ---
#     predicted_result_encoded = model.predict(X_new_encoded)[0]
#     predicted_disease = label_encoder.inverse_transform([predicted_result_encoded])[0]

#     print("\n--- Naive Bayes Prediction Results ---")
#     print(f"Symptoms Entered: Symptom 1: {symptom1_input}, Symptom 2: {symptom2_input}")
#     print(f"The predicted disease for the entered symptoms is: **{predicted_disease}**")


# except ValueError as e:
#     print(f"\nError: One or both symptoms entered are not known by the model's training data.")
#     print("Please ensure your input matches one of the available options listed above.")
#     print(f"Details: {e}")



weekend_df = pd.DataFrame({
    'Weekend': ['W1', 'W2', 'W3', 'W4', 'W5',
                'W6', 'W7', 'W8', 'W9', 'W10'],
    'Weather': ['Sunny', 'Sunny', 'Windy', 'Rainy', 'Rainy',
                'Rainy', 'Windy', 'Windy', 'Sunny', 'Sunny'],
    'Parents Visiting': ['Yes', 'No', 'Yes', 'Yes', 'No',
                         'Yes', 'No', 'No', 'Yes', 'No'],
    'Money': ['Rich', 'Rich', 'Rich', 'Poor', 'Rich',
              'Poor', 'Poor', 'Poor', 'Rich', 'Rich'],
    'Decision': ['Cinema', 'Tennis', 'Cinema', 'Cinema', 'Stay in',
                 'Cinema', 'Cinema', 'Shopping', 'Cinema', 'Tennis']
})


student_df = pd.DataFrame({
    'Student': ['Anwar', 'Ameer', 'Lilian', 'Raveen', 'Fatimah', 'Eddy'],
    "Dean's List in previous semester?": ['Yes', 'Yes', 'No', 'No', 'Yes', 'Yes'],
    'Male?': ['Yes', 'Yes', 'No', 'Yes', 'No', 'Yes'],
    'Work hard?': ['No', 'Yes', 'Yes', 'No', 'Yes', 'Yes'],
    'Play a lot?': ['Yes', 'No', 'No', 'Yes', 'Yes', 'No'],
    "Dean's List in current semester?": ['Yes', 'Yes', 'Yes', 'No', 'Yes', 'No']
})


weekend_features = ['Weather', 'Parents Visiting', 'Money']
weekend_target = 'Decision'

encoder_weekend = OrdinalEncoder()
label_encoder_weekend = LabelEncoder()

X_weekend_encoded = encoder_weekend.fit_transform(weekend_df[weekend_features])
y_weekend_encoded = label_encoder_weekend.fit_transform(weekend_df[weekend_target])

# alpha=1e-9 matches the unsmoothed Naive Bayes calculation
model_weekend = CategoricalNB(alpha=1e-9)
model_weekend.fit(X_weekend_encoded, y_weekend_encoded)

print("\n--- Input for W11 Weekend Prediction ---")
print(f"Available 'Weather' options: {weekend_df['Weather'].unique()}")
print(f"Available 'Parents Visiting' options: {weekend_df['Parents Visiting'].unique()}")
print(f"Available 'Money' options: {weekend_df['Money'].unique()}")

try:
    weather_input = input("Enter Weather for W11 (e.g., Rainy): ").strip()
    parents_input = input("Enter Parents Visiting for W11 (e.g., Yes): ").strip()
    money_input = input("Enter Money for W11 (e.g., Rich): ").strip()

    weekend_test = pd.DataFrame({
        'Weekend': ['W11'],
        'Weather': [weather_input],
        'Parents Visiting': [parents_input],
        'Money': [money_input]
    })

    # Ensure the weekend input values are known to the encoder before transforming
    # This will raise an error if an unknown value is entered, as intended.
    X_weekend_new_encoded = encoder_weekend.transform(weekend_test[weekend_features])

    # --- Predict for the new weekend ---
    predicted_decision_encoded = model_weekend.predict(X_weekend_new_encoded)[0]
    predicted_decision = label_encoder_weekend.inverse_transform([predicted_decision_encoded])[0]

    print("\n--- Naive Bayes Prediction Results (Weekend W11) ---")
    print(f"Weekend Entered: Weather: {weather_input}, Parents Visiting: {parents_input}, Money: {money_input}")
    print(f"The predicted decision for the entered weekend is: **{predicted_decision}**")

except ValueError as e:
    print(f"\nError: One or more weekend values entered are not known by the model's training data.")
    print("Please ensure your input matches one of the available options listed above.")
    print(f"Details: {e}")


student_features = [
    "Dean's List in previous semester?",
    'Male?',
    'Work hard?',
    'Play a lot?'
]
student_target = "Dean's List in current semester?"

encoder_student = OrdinalEncoder()
label_encoder_student = LabelEncoder()

X_student_encoded = encoder_student.fit_transform(student_df[student_features])
y_student_encoded = label_encoder_student.fit_transform(student_df[student_target])

# alpha=1e-9 avoids Laplace smoothing flipping the small-dataset result
model_student = CategoricalNB(alpha=1e-9)
model_student.fit(X_student_encoded, y_student_encoded)

print("\n--- Input for John's Dean's List Prediction ---")
print(f"Available \"Dean's List in previous semester?\" options: {student_df[student_features[0]].unique()}")
print(f"Available 'Male?' options: {student_df['Male?'].unique()}")
print(f"Available 'Work hard?' options: {student_df['Work hard?'].unique()}")
print(f"Available 'Play a lot?' options: {student_df['Play a lot?'].unique()}")

try:
    prev_deans_input = input("Enter Dean's List in previous semester? for John (e.g., Yes): ").strip()
    male_input = input("Enter Male? for John (e.g., Yes): ").strip()
    work_hard_input = input("Enter Work hard? for John (e.g., No): ").strip()
    play_lot_input = input("Enter Play a lot? for John (e.g., No): ").strip()

    student_test = pd.DataFrame({
        'Student': ['John'],
        "Dean's List in previous semester?": [prev_deans_input],
        'Male?': [male_input],
        'Work hard?': [work_hard_input],
        'Play a lot?': [play_lot_input]
    })

    # Ensure the student input values are known to the encoder before transforming
    # This will raise an error if an unknown value is entered, as intended.
    X_student_new_encoded = encoder_student.transform(student_test[student_features])
    
    predicted_deans_list_encoded = model_student.predict(X_student_new_encoded)[0]
    predicted_deans_list = label_encoder_student.inverse_transform([predicted_deans_list_encoded])[0]
    probabilities = model_student.predict_proba(X_student_new_encoded)[0]

    print("\n--- Naive Bayes Prediction Results (John) ---")
    print(f"Student Entered: Prev Dean's List: {prev_deans_input}, Male?: {male_input}, "
          f"Work hard?: {work_hard_input}, Play a lot?: {play_lot_input}")
    print("Class Probabilities:")
    for label, prob in zip(label_encoder_student.classes_, probabilities):
        print(f"  {label}: {prob:.4f}")
    print(f"The predicted current semester Dean's List is: **{predicted_deans_list}**")

except ValueError as e:
    print(f"\nError: One or more student values entered are not known by the model's training data.")
    print("Please ensure your input matches one of the available options listed above.")
    print(f"Details: {e}")