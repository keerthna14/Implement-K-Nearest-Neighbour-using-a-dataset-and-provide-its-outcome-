# ================= IMPORTS =================
import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt

from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# ================= GLOBAL VARIABLES =================
data = []
labels = []
model = None

# ================= FUNCTIONS =================

def add_data():
    try:
        age = int(entry_age.get())
        income = int(entry_income.get())
        buy = int(entry_buy.get())

        data.append([age, income])
        labels.append(buy)

        listbox.insert(tk.END, f"Age: {age}, Income: {income}, Buy: {buy}")

        entry_age.delete(0, tk.END)
        entry_income.delete(0, tk.END)
        entry_buy.delete(0, tk.END)

    except:
        messagebox.showerror("Error", "Enter valid values!")

def train_model():
    global model

    if len(data) == 0:
        messagebox.showerror("Error", "No data available!")
        return

    try:
        k = int(entry_k.get())

        if k > len(data):
            messagebox.showerror("Error", "K cannot be greater than data size!")
            return

        model = KNeighborsClassifier(n_neighbors=k)
        model.fit(data, labels)

        # Training accuracy
        preds = model.predict(data)
        acc = accuracy_score(labels, preds)

        result_text.set(f"Model trained!\nAccuracy: {acc:.2f}")

    except:
        messagebox.showerror("Error", "Invalid K value!")

def predict():
    if model is None:
        messagebox.showerror("Error", "Train model first!")
        return

    try:
        age = int(entry_new_age.get())
        income = int(entry_new_income.get())

        pred = model.predict([[age, income]])

        if pred[0] == 1:
            result_text.set("Prediction: Will Buy")
        else:
            result_text.set("Prediction: Will Not Buy")

    except:
        messagebox.showerror("Error", "Invalid input!")

def plot_data():
    if len(data) == 0:
        messagebox.showerror("Error", "No data to plot!")
        return

    X = np.array(data)
    y = np.array(labels)

    plt.figure()
    plt.scatter(X[:, 0], X[:, 1], c=y)
    plt.title("Customer Data (Age vs Income)")
    plt.xlabel("Age")
    plt.ylabel("Income")
    plt.show()

def clear_data():
    global data, labels, model
    data = []
    labels = []
    model = None
    listbox.delete(0, tk.END)
    result_text.set("Data cleared!")

# ================= GUI =================
root = tk.Tk()
root.title("KNN Customer Prediction Mini Project")
root.geometry("600x500")

title = tk.Label(root, text="KNN Customer Prediction", font=("Arial", 16))
title.pack(pady=10)

# Input fields
frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Age").grid(row=0, column=0)
tk.Label(frame, text="Income").grid(row=0, column=1)
tk.Label(frame, text="Buy (1/0)").grid(row=0, column=2)

entry_age = tk.Entry(frame)
entry_income = tk.Entry(frame)
entry_buy = tk.Entry(frame)

entry_age.grid(row=1, column=0)
entry_income.grid(row=1, column=1)
entry_buy.grid(row=1, column=2)

btn_add = tk.Button(root, text="Add Data", command=add_data)
btn_add.pack(pady=5)

# Listbox
listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

# K value
tk.Label(root, text="Enter K value").pack()
entry_k = tk.Entry(root)
entry_k.pack()

btn_train = tk.Button(root, text="Train Model", command=train_model)
btn_train.pack(pady=5)

# Prediction inputs
tk.Label(root, text="New Customer Age").pack()
entry_new_age = tk.Entry(root)
entry_new_age.pack()

tk.Label(root, text="New Customer Income").pack()
entry_new_income = tk.Entry(root)
entry_new_income.pack()

btn_predict = tk.Button(root, text="Predict", command=predict)
btn_predict.pack(pady=5)

# Graph
btn_plot = tk.Button(root, text="Show Graph", command=plot_data)
btn_plot.pack(pady=5)

# Clear
btn_clear = tk.Button(root, text="Clear Data", command=clear_data)
btn_clear.pack(pady=5)

# Result
result_text = tk.StringVar()
result_label = tk.Label(root, textvariable=result_text)
result_label.pack(pady=20)

# Run app
root.mainloop()
