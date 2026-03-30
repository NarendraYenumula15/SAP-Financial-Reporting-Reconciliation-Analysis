import pandas as pd

gl = pd.read_csv("gl.csv")
txn = pd.read_csv("transactions.csv")

txn_sum = txn.groupby("GL_ID")["Amount"].sum().reset_index()

df = pd.merge(gl, txn_sum, on="GL_ID", how="left")

df["Variance"] = df["GL_Balance"] - df["Amount"]

df["Status"] = df["Variance"].apply(lambda x: "Mismatch" if x != 0 else "Matched")

print(df)