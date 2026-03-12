import pandas as pd
import random

class Neuron:
    def __init__(self, errorLimit: float, N: float, data: pd.DataFrame, epocsLimit: int = None):
        self.N = N
        self.errorLimit = errorLimit
        self.epocsLimit = epocsLimit
        self.data = data
        self.weights: list[float] = []
        self.bias = random.uniform(0, 1)
        # self.bias = 0.3print(f"=============== Treino - {i + 1} ===============")

        sizeFeats = len(self.data.columns) - 1
        i = 0
        while i < sizeFeats:
            self.weights.append(random.uniform(0, 1))
            # self.weights.append(0.3)
            i += 1
            pass

        # feats = self.data.iloc[:,]


        pass

    def run(self):
        print("Dados Iniciais: ")
        self._printWightsAndBias()
        epocs = 1
        while True:
            # print(f"============ EPIOC {epocs} ============")
            
            acerto= self._runEpoc()

            if 100 - acerto <= self.errorLimit:
                break

            if epocs != None:
                if epocs == self.epocsLimit:
                    break

            epocs += 1
        
        print("Dados finais: ")
        self._printWightsAndBias()
        print(f'acerto final: {acerto}% // Total de epocs: {epocs}')
        pass

    def _runEpoc(self) -> float:
        acertos = 0
        countingHits: int = 0
        classes = self.data.iloc[:, -1].values
        
        
        # print(f'Valor sugerido: {self._activetionFunction(0)}')

        i = 0
        while i < len(self.data):
            expectation = self._activetionFunction(i)

            error = classes[i] - expectation

            if error == 0:
                acertos += 1
            else:
                # print(f'\nErro em line[{i+1} e dados: {str(self.data.iloc[i, :-1].values)}] // Real: {classes[i]} | Expectativa: {expectation}')
                # print(f'== Antigo dados ==')
                # self._printWightsAndBias()
                self._updateBias(error)
                self._updateWeight(i, error)
                # print(f'== Novos dados ==')
                # self._printWightsAndBias()

            i += 1
            pass

        # print(f'acertos total: {acertos} - {(acertos / i)*100}%')

        return int((acertos / i)*100)
    
    def _printWightsAndBias(self):
        print(f'Pesos: {self.weights} - bias: {self.bias}')
        pass
    
    def _activetionFunction(self, line: int) -> int:
        def addMultFeatsAndWeights() -> float:
            sun = 0.0
            i = 0
            while i < len(self.weights):
                sun += self.weights[i] * feats[i]
                i += 1

            return sun

        feats = self.data.iloc[line, :-1].values
        # print(f'line: {line} - Feats:')
        # print(feats)

        threshold = addMultFeatsAndWeights() + self.bias
        
        return 1 if threshold >= 0.0 else -1

    def _updateWeight(self, line: int, error: int):
        feats = self.data.iloc[line, :-1].values

        i = 0
        while i < len(self.weights):
            self.weights[i] = self.weights[i] + self.N * error * feats[i]
            i += 1
            pass
        pass

    def _updateBias(self, error: int):
        self.bias = self.bias + self.N*error
        
    pass