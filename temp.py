
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
data = {
  "salary": [60000, 25000, 80000, 30000, 90000],
  "credit_score": [780, 550, 820, 580, 850],
  "existing_loans": [0, 3, 1, 4, 0],
  "approved": [1, 0, 1, 0, 1]
}
df = pd.DataFrame(data)
