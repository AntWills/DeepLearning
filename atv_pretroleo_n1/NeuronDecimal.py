import pandas as pd
import decimal
import random

class NeuronDecimal:
    def __init__(self, errorLimit: int, N: float, data: pd.DataFrame, epocsLimit: int = None):
        self.N = decimal.Decimal(str(N))
        self.errorLimit = errorLimit
        self.epocsLimit = epocsLimit
        self.data = data
        self.weights: list[decimal.Decimal] = []
        # self.bias = random.uniform(0, 1)
        self.bias = decimal.Decimal("0.3")

        sizeFeats = len(self.data.columns) - 1
        i = 0
        while i < sizeFeats:
            # self.weights.append(random.uniform(0, 1))
            self.weights.append(decimal.Decimal("0.3"))
            i += 1
            pass

        # feats = self.data.iloc[:,]
        pass

    def run(self):
        print(f'Pesos iniciais: {self.weights} - bias: {self.bias}')
        epocs = 1
        while True:
            print(f"============ EPIOC {epocs} ============")
            acerto = self._runEpoc()

            if 100 - acerto <= self.errorLimit:
                break

            if epocs != None:
                if epocs == self.epocsLimit:
                    break

            epocs += 1
        
        print("== FIM ==")
        self._printWightsAndBias()
        print(f'acerto final: {acerto}%')
        pass

    def _runEpoc(self) -> int:
        acertos: int = 0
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

        print(f'acertos total: {acertos} - {(acertos / i)*100}%')

        return int((acertos / i)*100)
    
    def _printWightsAndBias(self):
        print(f'Pesos: {self.weights} - bias: {self.bias}')
        pass
    
    def _activetionFunction(self, line: int) -> int:
        def addMultFeatsAndWeights() -> decimal.Decimal:
            sun = decimal.Decimal("0.0")
            i = 0
            while i < len(self.weights):
                sun += decimal.Decimal(str(self.weights[i])) * decimal.Decimal(str(feats[i]))
                i += 1

            return sun

        feats = self.data.iloc[line, :-1].values
        # print(f'line: {line} - Feats:')
        # print(feats)

        threshold = addMultFeatsAndWeights() + self.bias
        
        return 1 if threshold >= decimal.Decimal("0.0") else -1

    def _updateWeight(self, line: int, error: int):
        feats = self.data.iloc[line, :-1].values

        i = 0
        while i < len(self.weights):
            # print(f'Taxa de aprendizado: {self.N}')
            # print(f'Error: {decimal.Decimal(str(error))}')
            # print(f'X{i + 1}: {decimal.Decimal(str(feats[i]))}')
            aux1 = self.N * decimal.Decimal(str(error)) * decimal.Decimal(str(feats[i]))
            # print(f'Aux1: {self.N * decimal.Decimal(str(error)) * decimal.Decimal(str(feats[i]))}')
            # print(f'Aux1a: {aux1}')
            # print(f'Aux2: {self.N * decimal.Decimal(str(error))}')
            # print(f'Aux3: {decimal.Decimal(str(error)) * decimal.Decimal(str(feats[i]))}')
            # print(f'Aux4: {decimal.Decimal(str(self.weights[i])) + aux1}')
            self.weights[i] = self.weights[i] + aux1
            i += 1
            pass
        pass

    def _updateBias(self, error: int):
        self.bias += self.N * decimal.Decimal(str(error))
        
    pass