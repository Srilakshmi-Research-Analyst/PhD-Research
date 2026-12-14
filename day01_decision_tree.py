# Day 1: First Machine Learning Program
# Algorithm: Decision Tree Classifier

import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 1. Prepare a small sample dataset 
data = {'Study_Hours': [1,2,3,4,5,6,7,8,2,5],
        'Practice_Hours': [1,1,2,2,3,4,5,6,2,4],
        'Result' : ['Fail', 'Fail','Fail','Pass','Pass','Pass','Pass','Pass','Fail','Pass']
        }
# 2. Covert data into DataFrame
df = pd.DataFrame(data)

print("Student Dataset:")
print(df)

# 3. Seperate input and output

X = df[['Study_Hours', 
        'Practice_Hours']]
        
Y = df['Result']


# 4. Split dataset

X_train, X_test, Y_train, Y_test = train_test_split(X,Y,test_size=0.2, random_state=42)

# 5. Create Decision Tree model

model = DecisionTreeClassifier(random_state=42)

# 6. Train the model

model.fit(X_train, Y_train)

# 7. Predict the test results

Y_pred = model.predict(X_test)

# 8. Calculate accuracy

accuracy = accuracy_score(Y_test, Y_pred)

print("\nActual Results:")
print(Y_pred)

print("\nModel Accuracy:", accuracy * 100, "%")

# Step 9 : Test with new student Data

new_student = pd.DataFrame({'Study_Hours': [6],
                            'Practice_Hours': [3]
})

prediction = model.predict(new_student)

print("\nNew Student Prediction:")
print("Study Hours : 6")
print("Practice Hours: 3")
print("Predicted Result : ", prediction[0])
