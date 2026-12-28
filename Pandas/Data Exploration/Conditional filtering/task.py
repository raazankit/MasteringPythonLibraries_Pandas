import pandas as pd

df = pd.DataFrame({'name': ['Adam', 'Brian', 'Christos', 'Dolly', 'Elena', 'Demetra', 'Brian'],
                   'surname': ['Brown', 'Smith', 'Andreou', 'Kuang', 'Blake', 'Andreou', 'Smith'],
                   'age': [23, 45, 12, 22, 73, 34, 45],
                   'favourite_colour': pd.Categorical(['blue', 'red', 'green', 'yellow', 'pink', 'yellow', 'red'])})


def filter(df):  # return filtered df
   df = df[(df['age'] <= 60) & (df['name'].str.startswith(('A','D')) & ~(df['surname'] == 'Brown'))]
   return df

if __name__ == '__main__':
    print(filter(df))
