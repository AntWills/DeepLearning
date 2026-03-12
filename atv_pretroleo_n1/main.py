import pandas as pd
from Neuron import Neuron

def loadData() -> pd.DataFrame:
    data = pd.read_csv('base.csv')
    
    return data

def main():
    df = loadData()

    df = df.drop(columns=["Instância"])
    
    i = 0
    while i < 5:
        print(f"=============== Treino - {i + 1} ===============")
        neuron = Neuron(epocsLimit=100, errorLimit=1, N=0.01, data=df)
        neuron.run()

        print(f"=============== Fim do Treino {i + 1} ===============\n")
        i += 1
        pass 

    # X = df.iloc[:, :-1].values
    # y = df.iloc[:, -1].values

    # for i in range(len(X)):
    #     print(X[i], y[i])

    # print(f'Total de colunas: {len(df.columns)}')
    # loadData()
    pass

if __name__ == "__main__":
    main()