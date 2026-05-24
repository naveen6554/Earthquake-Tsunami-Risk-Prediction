from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

import pandas as pd
import os
from django.conf import settings

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score


def tsunami(request):

    if request.method == "POST":

        # Load dataset
        file_path = os.path.join(
            settings.BASE_DIR,
            'Global Earthquake-Tsunami Risk Assessment Dataset',
            'earthquake_data_tsunami.csv'
        )
        data = pd.read_csv("C:\\Users\\nk568\\OneDrive\\Desktop\\Project02\\Global Earthquake-Tsunami Risk Assessment Dataset\\earthquake_data_tsunami.csv")

        X = data.drop('tsunami', axis=1)
        y = data['tsunami']

       
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        # Models
        lr = LogisticRegression(max_iter=1000)
        dt = DecisionTreeClassifier()
        rf = RandomForestClassifier()
        knn = KNeighborsClassifier()

        models = [lr, dt, rf, knn]
        names = ['Logistic Regression', 'Decision Tree', 'Random Forest', 'KNN']

        accuracies = []


        for model in models:
            model.fit(X_train, y_train)
            pred = model.predict(X_test)

            acc = round(accuracy_score(y_test, pred) * 100, 2)  # 🔥 FIX HERE
            accuracies.append(acc)

        # -----------------------
        # USER INPUT
        # -----------------------

        try:
            user_input = [[
                float(request.POST['magnitude']),
                int(request.POST['cdi']),
                int(request.POST['mmi']),
                int(request.POST['sig']),
                int(request.POST['nst']),
                float(request.POST['dmin']),
                float(request.POST['gap']),
                float(request.POST['depth']),
                float(request.POST['latitude']),
                float(request.POST['longitude']),
                int(request.POST['year']),
                int(request.POST['month'])
            ]]
        except:
            return render(request, 'tsunami.html', {
                'error': 'Invalid input values'
            })

        
        prediction = rf.predict(user_input)

        result = "🌊 Tsunami Risk HIGH" if prediction[0] == 1 else "✅ No Tsunami Risk"

        return render(request, 'tsunami.html', {
            'result': result,
            'labels': names,
            'values': accuracies,
            'lr_acc': accuracies[0],
            'dt_acc': accuracies[1],
            'rf_acc': accuracies[2],
            'knn_acc': accuracies[3],
        })

    return render(request, 'tsunami.html')


@login_required(login_url='login')
def dashboard(request):
    return render(request, 'dashboard.html') 

def login_view(request):
    if request.method == "POST":
        u = request.POST.get('username')
        p = request.POST.get('password')

        
        user = authenticate(username=u, password=p)

        if user is not None:
            login(request, user)
            
            return redirect('dashboard') 
        else:
           
            return render(request, 'login.html', {'error': 'Invalid Security Clearance.'})

    return render(request, 'login.html')




def register_view(request):
    if request.method == "POST":
        u = request.POST.get('username')
        e = request.POST.get('email')
        p1 = request.POST.get('password1')
        p2 = request.POST.get('password2')
        
        
        if p1 != p2:
            messages.error(request, "Security Keys do not match.")
            return redirect('signup')
        
       
        if User.objects.filter(username=u).exists():
            messages.error(request, "Identifier already registered.")
            return redirect('signup')

        
        if User.objects.filter(email=e).exists():
            messages.error(request, "Email already in use.")
            return redirect('signup')

        
        User.objects.create_user(username=u, email=e, password=p1)
        
        messages.success(request, "Enrollment Complete. Access granted.")
        return redirect('login')

    return render(request, 'signup.html')


def logout_view(request):
    logout(request)
    
    return redirect('login')

